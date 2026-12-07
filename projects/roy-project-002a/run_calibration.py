"""Run one calibration using only the frozen Project 002 cases."""

import hashlib
import http.client
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import threading
import time

from mechanical import user_text


ROOT = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 11434
MODEL = "qwen3.8:27b-mlx"
DIGEST = "5642e97495e1a088883805981563dcdc4a040c2f53388b7a41d1f24d3622cf7e"
VERSION = "0.40.21"
OPTIONS = {"num_ctx": 4096, "num_predict": 1500, "temperature": 0, "seed": 42}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def timeout(_signum, _frame):
    raise TimeoutError("Local request deadline reached")


def request(route, deadline, payload=None, cap=100):
    remaining = min(cap, deadline - time.monotonic())
    if remaining <= 0:
        raise TimeoutError("Benchmark deadline reached")
    conn = http.client.HTTPConnection(HOST, PORT, timeout=remaining)
    signal.setitimer(signal.ITIMER_REAL, remaining)
    try:
        conn.request("GET" if payload is None else "POST", f"/api/{route}",
                     None if payload is None else json.dumps(payload),
                     {"Content-Type": "application/json"})
        with conn.getresponse() as reply:
            if reply.status != 200:
                raise RuntimeError(f"Local engine HTTP {reply.status}")
            response = reply.read(128 * 1024 + 1)
        if len(response) > 128 * 1024:
            raise ValueError("Local response exceeded the byte cap")
        return response
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        conn.close()


def sample_rss(group, stopped, rss):
    while not stopped.is_set():
        try:
            listing = subprocess.check_output(
                ["/bin/ps", "-axo", "pgid=,rss="], text=True, timeout=1,
            )
            total = sum(int(kib) for pgid, kib in map(str.split, listing.splitlines())
                        if int(pgid) == group) * 1024
            rss["peak"] = max(rss["peak"], total)
            rss["samples"] += 1
        except (OSError, subprocess.SubprocessError, ValueError):
            rss["errors"] += 1
        stopped.wait(0.25)


def group_alive(group):
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        listing = subprocess.check_output(
            ["/bin/ps", "-axo", "pgid="], text=True, timeout=1,
        )
        return any(int(value) == group for value in listing.split())
    return True


def stop_group(server):
    for sig, seconds in ((signal.SIGTERM, 3), (signal.SIGKILL, 2)):
        if not group_alive(server.pid):
            break
        try:
            os.killpg(server.pid, sig)
        except ProcessLookupError:
            break
        end = time.monotonic() + seconds
        while group_alive(server.pid) and time.monotonic() < end:
            server.poll()
            time.sleep(0.05)
    server.poll()
    return server.returncode is not None and not group_alive(server.pid)


def preregistered_inputs():
    expected = json.loads((ROOT / "calibration-freeze.json").read_bytes())
    paths = ("inputs/cases.json", "inputs/instructions.txt", "run_calibration.py", "mechanical.py")
    files = {name: (ROOT / name).read_bytes() for name in paths}
    for name, data in files.items():
        if digest(data) != expected["sha256"][name]:
            raise ValueError(f"Frozen input changed: {name}")
    cases = json.loads(files["inputs/cases.json"])["cases"]
    if [case["id"] for case in cases] != [f"GR{i:02}" for i in range(1, 11)]:
        raise ValueError("Expected the ten preregistered cases")
    instructions = files["inputs/instructions.txt"]
    messages = {case["id"]: user_text(case, json.dumps) for case in cases}
    # Count the entire replacement system message plus any added packet bytes
    # against the largest measured baseline prompt, with extra template margin.
    extra = max(len(messages[case["id"]].encode()) - len(json.dumps(case, ensure_ascii=False).encode())
                for case in cases)
    estimate = expected["baseline_max_prompt_eval_count"] + len(instructions) + extra + 128
    if estimate + OPTIONS["num_predict"] > OPTIONS["num_ctx"]:
        raise ValueError("Conservative prompt and generation budget exceeded")
    return cases, instructions.decode(), messages, estimate


def run():
    started = time.monotonic()
    deadline = started + 1790
    cases, instructions, messages, estimate = preregistered_inputs()
    with socket.socket() as probe:
        probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        probe.bind((HOST, PORT))
        probe.listen(1)
    logs = ROOT / "calibration-run"
    logs.mkdir(mode=0o700)
    (logs / "original").mkdir(mode=0o700)
    receipt = {
        "purpose": "calibration", "model": MODEL, "calls": [], "options": OPTIONS,
        "conservative_prompt_estimate": estimate,
        "endpoint": f"http://{HOST}:{PORT}", "cloud_disabled_by_launcher": True,
        "network_retrieval_attempts": 0, "external_cost_usd": 0,
        "limits": {"cases": 10, "model_calls": 20, "wall_seconds": 1800},
    }

    def save():
        pending = logs / "receipt.tmp"
        pending.write_text(json.dumps(receipt, indent=2) + "\n")
        pending.replace(logs / "receipt.json")

    save()
    server = sampler = None
    rss = {"peak": 0, "samples": 0, "errors": 0}
    stopped = threading.Event()
    try:
        signal.signal(signal.SIGALRM, timeout)
        with (logs / "ollama.log").open("xb") as log:
            server = subprocess.Popen(
                [str(ROOT.parent / "phase3-trial/start-ollama.sh")], cwd=ROOT,
                stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
            )
        sampler = threading.Thread(target=sample_rss, args=(server.pid, stopped, rss), daemon=True)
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
        if version != VERSION or not any(
            (tag["name"], tag["digest"]) == (MODEL, DIGEST) for tag in tags
        ):
            raise ValueError("Installed version or approved digest did not match")
        receipt.update(version=version, verified_model_digest=DIGEST)
        save()
        for case in cases:
            if time.monotonic() >= deadline or len(receipt["calls"]) >= receipt["limits"]["model_calls"]:
                break
            call_started = time.monotonic()
            case_id = case["id"]
            event = {"case": case_id, "status": "attempted"}
            receipt["calls"].append(event)
            save()
            payload = {
                "model": MODEL, "stream": False, "think": False, "format": "json",
                "keep_alive": "60s", "options": OPTIONS,
                "messages": [{"role": "system", "content": instructions},
                             {"role": "user", "content": messages[case_id]}],
            }
            try:
                raw = request("chat", deadline, payload)
                with (logs / "original" / f"{case_id}.json").open("xb") as original:
                    original.write(raw)
                event["raw_sha256"] = digest(raw)
                response = json.loads(raw)
                answer = response["message"]["content"].encode()
                with (logs / "original" / f"{case_id}.txt").open("xb") as original:
                    original.write(answer)
                event["answer_sha256"] = digest(answer)
                for key in ("done_reason", "prompt_eval_count", "eval_count",
                            "load_duration", "eval_duration", "total_duration"):
                    event[key] = response.get(key)
                event["reported_context_total"] = (
                    (event["prompt_eval_count"] or 0) + (event["eval_count"] or 0)
                )
                event["status"] = "completed" if response.get("done_reason") == "stop" else "incomplete"
            except (OSError, http.client.HTTPException, ValueError, KeyError, RuntimeError) as exc:
                event.update(status="failed", error_type=type(exc).__name__)
            finally:
                event["elapsed_seconds"] = round(time.monotonic() - call_started, 3)
                save()
                print(case_id, event["status"], event["elapsed_seconds"], flush=True)
    except BaseException as exc:
        receipt["run_error_type"] = type(exc).__name__
        raise
    finally:
        stopped.set()
        if sampler is not None:
            sampler.join(timeout=1.1)
        receipt.update(rss=rss, elapsed_before_cleanup_s=round(time.monotonic() - started, 3))
        save()
        try:
            if server is not None:
                receipt["ollama_process_group_stopped"] = stop_group(server)
                if not receipt["ollama_process_group_stopped"]:
                    raise RuntimeError("Could not verify that the benchmark process group stopped")
        except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
            receipt["cleanup_error_type"] = type(exc).__name__
            raise
        finally:
            receipt["wall_seconds"] = round(time.monotonic() - started, 3)
            save()


if __name__ == "__main__":
    os.umask(0o077)
    run()
