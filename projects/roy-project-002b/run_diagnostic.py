"""Run only the four frozen known cases, with no retries or qualification access."""

import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import threading
import time

from local_runtime import DIGEST, HOST, MODEL, PORT, VERSION, digest, request, sample_rss, stop_group, timeout
from validation import reason_payload, reasoning_audit, validate_rows


ROOT = Path(__file__).resolve().parent
CASE_IDS = ("GR03", "GR04", "GR05", "GR10")
EXTRACT_OPTIONS = {"num_ctx": 4096, "num_predict": 1900, "temperature": 0, "seed": 42}
REASON_OPTIONS = {"num_ctx": 4096, "num_predict": 1450, "temperature": 0, "seed": 42}
INPUT_FILES = ("inputs/cases.json", "inputs/verified-ledgers.json", "inputs/extract.txt",
               "inputs/reason.txt", "local_runtime.py", "validation.py", "run_diagnostic.py")


def frozen_inputs():
    freeze = json.loads((ROOT / "freeze.json").read_bytes())
    data = {name: (ROOT / name).read_bytes() for name in INPUT_FILES}
    for name, content in data.items():
        if digest(content) != freeze["sha256"][name]:
            raise ValueError(f"Frozen diagnostic input changed: {name}")
    cases = json.loads(data["inputs/cases.json"])["cases"]
    verified = json.loads(data["inputs/verified-ledgers.json"])
    if tuple(case["id"] for case in cases) != CASE_IDS or set(verified) != set(CASE_IDS):
        raise ValueError("Only the four authorized cases may be used")
    for case in cases:
        rows = verified[case["id"]]
        if validate_rows(rows, case) != (rows, []):
            raise ValueError(f"Verified ledger failed checks for {case['id']}")
    return cases, verified, data["inputs/extract.txt"].decode(), data["inputs/reason.txt"].decode()


def store(path, item):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(item, ensure_ascii=False, indent=2) + "\n")
    temp.replace(path)


def run():
    started = time.monotonic()
    deadline = started + 1175
    cases, verified, extract_prompt, reason_prompt = frozen_inputs()
    with socket.socket() as probe:
        probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        probe.bind((HOST, PORT))
        probe.listen(1)
    results = ROOT / "run"
    results.mkdir(mode=0o700)
    originals = results / "original"
    originals.mkdir(mode=0o700)
    receipt_path, ledger_path = results / "receipt.json", results / "used-ledgers.json"
    receipt = {
        "model": MODEL, "endpoint": f"http://{HOST}:{PORT}", "calls": [],
        "limits": {"model_calls": 12, "wall_seconds": 1200},
        "extract_options": EXTRACT_OPTIONS, "reason_options": REASON_OPTIONS,
        "web_requests": 0, "external_cost_usd": 0, "cloud_disabled_by_existing_launcher": True,
    }
    ledgers = {}
    store(receipt_path, receipt)

    def ask(case_id, stage, instruction, evidence, options):
        if len(receipt["calls"]) >= 12 or time.monotonic() >= deadline:
            raise TimeoutError("Diagnostic limit reached")
        key = f"{case_id}-{stage}"
        call_started = time.monotonic()
        payload = {
            "model": MODEL, "format": "json", "stream": False, "think": False, "keep_alive": "60s",
            "options": options, "messages": [
                {"role": "system", "content": instruction},
                {"role": "user", "content": json.dumps(evidence, ensure_ascii=False, separators=(",", ":"))},
            ],
        }
        # Record the exact input fingerprint and charge before dispatch.
        event = {"id": key, "status": "attempted", "request_sha256": digest(json.dumps(payload).encode())}
        receipt["calls"].append(event)
        store(receipt_path, receipt)
        try:
            raw = request("chat", deadline, payload, cap=85)
            with (originals / f"{key}.json").open("xb") as output:
                output.write(raw)
            event["raw_sha256"] = digest(raw)
            response = json.loads(raw)
            content = response["message"]["content"].encode()
            with (originals / f"{key}.txt").open("xb") as output:
                output.write(content)
            event["answer_sha256"] = digest(content)
            for name in ("done_reason", "prompt_eval_count", "eval_count",
                         "load_duration", "eval_duration", "total_duration"):
                event[name] = response.get(name)
            event["status"] = "completed" if response.get("done_reason") == "stop" else "incomplete"
            try:
                return json.loads(content)
            except ValueError:
                event["parse_error"] = True
                return None
        except (OSError, RuntimeError, ValueError, KeyError) as error:
            event.update(status="failed", error_type=type(error).__name__)
            return None
        finally:
            event["elapsed_seconds"] = round(time.monotonic() - call_started, 3)
            store(receipt_path, receipt)
            print(key, event["status"], event["elapsed_seconds"], flush=True)

    server = sampler = None
    finished = threading.Event()
    rss = {"peak": 0, "samples": 0, "errors": 0}
    try:
        signal.signal(signal.SIGALRM, timeout)
        with (results / "ollama.log").open("xb") as output:
            server = subprocess.Popen(
                [str(ROOT.parent / "phase3-trial/start-ollama.sh")],
                cwd=ROOT, stdout=output, stderr=subprocess.STDOUT, start_new_session=True,
            )
        sampler = threading.Thread(target=sample_rss, args=(server.pid, finished, rss), daemon=True)
        sampler.start()
        readiness = min(deadline, time.monotonic() + 25)
        while True:
            try:
                version = json.loads(request("version", readiness, cap=2))["version"]
                tags = json.loads(request("tags", readiness, cap=2))["models"]
                break
            except OSError:
                if server.poll() is not None or time.monotonic() >= readiness:
                    raise
                time.sleep(0.2)
        if version != VERSION or not any((tag["name"], tag["digest"]) == (MODEL, DIGEST) for tag in tags):
            raise ValueError("Installed model version or digest did not match")
        receipt.update(version=version, verified_model_digest=DIGEST)
        store(receipt_path, receipt)
        for index, case in enumerate(cases):
            case_id = case["id"]
            extracted = ask(case_id, "extraction", extract_prompt, {"sources": case["sources"]}, EXTRACT_OPTIONS)
            rows, flags = validate_rows(extracted.get("rows") if isinstance(extracted, dict) else None, case)
            arm_rows = {"A": rows, "B": verified[case_id]}
            pair = {arm: reason_payload(case, data) for arm, data in arm_rows.items()}
            ledgers[case_id] = {"extraction_flags": flags, "reasoning_inputs": pair, "reasoning_flags": {}}
            store(ledger_path, ledgers)
            for arm in ("AB" if index % 2 == 0 else "BA"):
                if not arm_rows[arm]:
                    ledgers[case_id]["reasoning_flags"][arm] = ["skipped_empty_validated_ledger"]
                else:
                    answer = ask(case_id, f"reason-{arm}", reason_prompt, pair[arm], REASON_OPTIONS)
                    ledgers[case_id]["reasoning_flags"][arm] = reasoning_audit(answer, arm_rows[arm])
                store(ledger_path, ledgers)
    except BaseException as error:
        receipt["error_type"] = type(error).__name__
        raise
    finally:
        finished.set()
        if sampler is not None:
            sampler.join(timeout=1.1)
        receipt.update(rss=rss, elapsed_before_cleanup_s=round(time.monotonic() - started, 3))
        store(receipt_path, receipt)
        try:
            if server is not None:
                receipt["ollama_process_group_stopped"] = stop_group(server)
                if not receipt["ollama_process_group_stopped"]:
                    raise RuntimeError("Could not verify shutdown")
        except (OSError, subprocess.SubprocessError, RuntimeError) as error:
            receipt["cleanup_error_type"] = type(error).__name__
            raise
        finally:
            receipt["wall_seconds"] = round(time.monotonic() - started, 3)
            store(receipt_path, receipt)


if __name__ == "__main__":
    os.umask(0o077)
    run()
