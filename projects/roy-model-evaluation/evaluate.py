"""One approved, local comparison on the four frozen 002B cases."""

from contextlib import contextmanager
from pathlib import Path
import argparse
import fcntl
import hashlib
import http.client
import json
import os
import re
import signal
import socket
import subprocess
import threading
import time


ROOT = Path(__file__).resolve().parent
BASELINE = ROOT.parent / "roy-project-002b"
TRIAL = ROOT.parent / "phase3-trial"
OLLAMA = TRIAL / "runtime/ollama"
LOCAL = "127.0.0.1"
CAP_BYTES = 55_000_000_000
CASE_IDS = ("GR03", "GR04", "GR05", "GR10")
BASE_DIGEST = "5642e97495e1a088883805981563dcdc4a040c2f53388b7a41d1f24d3622cf7e"
ARMS = {
    "qwen38": ("qwen3.8:27b-mlx", "medium", 11434, None),
    "gptoss": ("gpt-oss:20b", "medium", 11435, "gpt-oss-20b.json"),
    "qwen4": ("qwen4:35b-a3b-nvfp4", "advertised", 11435, "qwen4-nvfp4.json"),
}
OPTIONS = {"num_ctx": 4096, "num_predict": 2800, "temperature": 0, "seed": 42}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(path, obj):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    temp.replace(path)


def load_expected():
    expected = json.loads((ROOT / "freeze.json").read_bytes())
    for name, digest in expected["files"].items():
        if sha((ROOT / name).read_bytes()) != digest:
            raise ValueError(f"Frozen evaluation input changed: {name}")
    run = json.loads((ROOT / "inputs.json").read_bytes())
    if tuple(run["inputs"]) != CASE_IDS:
        raise ValueError("The four approved known cases are required")
    return run


def model_blobs(manifest):
    data = json.loads(manifest)
    sizes = {}
    for blob in [data["config"], *data["layers"]]:
        digest, size = blob["digest"], blob["size"]
        if not re.fullmatch(r"sha256:[a-f0-9]{64}", digest) or type(size) is not int or size < 0:
            raise ValueError("Invalid model manifest descriptor")
        if digest in sizes and sizes[digest] != size:
            raise ValueError("Inconsistent model description")
        sizes[digest] = size
    return sizes


def expected_manifest(name):
    return (ROOT / "manifests" / name).read_bytes()


def storage_bytes():
    total = 0
    for path in (ROOT / "candidate-models").rglob("*"):
        try:
            if path.is_file():
                total += path.stat().st_size
        except FileNotFoundError:
            # Ollama can rename a completed temporary shard while sampling it.
            continue
    return total


def group_alive(group):
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        listing = subprocess.check_output(["/bin/ps", "-axo", "pgid="], text=True, timeout=1)
        return str(group) in listing.split()
    return True


def stop_process_group(proc):
    for sig in (signal.SIGTERM, signal.SIGKILL):
        proc.poll()
        if not group_alive(proc.pid):
            return True
        try:
            os.killpg(proc.pid, sig)
        except ProcessLookupError:
            return True
        end = time.monotonic() + 3
        while time.monotonic() < end:
            proc.poll()
            if not group_alive(proc.pid):
                return True
            time.sleep(0.05)
    return not group_alive(proc.pid)


def signal_timeout(*_):
    raise TimeoutError("Loopback request time limit reached")


def request(port, route, cap, data=None):
    conn = http.client.HTTPConnection(LOCAL, port, timeout=cap)
    signal.setitimer(signal.ITIMER_REAL, cap)
    try:
        conn.request("POST" if data is not None else "GET", f"/api/{route}",
                     json.dumps(data) if data is not None else None,
                     {"Content-Type": "application/json"})
        with conn.getresponse() as reply:
            raw = reply.read(600_001)
            if len(raw) > 600_000:
                raise ValueError("Local response exceeded the byte allowance")
            return reply.status, raw
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        conn.close()


def inspect_local(port, route, cap=5, data=None):
    status, raw = request(port, route, cap, data)
    if status != 200:
        raise RuntimeError(f"Local {route} returned HTTP {status}")
    return json.loads(raw)


@contextmanager
def serving(port, model_dir, log_path, receipt, flag):
    with socket.socket() as probe:
        probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        probe.bind((LOCAL, port))
        probe.listen(1)
    env = dict(os.environ, OLLAMA_HOST=f"{LOCAL}:{port}", OLLAMA_MODELS=str(model_dir),
               OLLAMA_NO_CLOUD="1", OLLAMA_CONTEXT_LENGTH="4096", OLLAMA_NUM_PARALLEL="1",
               OLLAMA_MAX_LOADED_MODELS="1", OLLAMA_KEEP_ALIVE="90s")
    with log_path.open("xb") as log:
        server = subprocess.Popen([str(OLLAMA), "serve"], cwd=ROOT, env=env,
                                  stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                  start_new_session=True)
    try:
        until = time.monotonic() + 25
        while True:
            try:
                v = inspect_local(port, "version", 1)["version"]
                break
            except OSError:
                if server.poll() is not None or time.monotonic() >= until:
                    raise
                time.sleep(0.2)
        if v != "0.40.21":
            raise ValueError("Unexpected Ollama version")
        receipt["version"] = v
        if b"Ollama cloud disabled: true" not in log_path.read_bytes():
            raise ValueError("Could not verify local-only configuration")
        yield server
    finally:
        receipt[flag] = stop_process_group(server)
        if not receipt[flag]:
            raise RuntimeError("Local Ollama process group did not close")


def pressure():
    output = subprocess.check_output(
        ["/usr/sbin/sysctl", "kern.memorystatus_vm_pressure_level", "vm.swapusage"], text=True, timeout=2
    )
    status = int(re.search(r"level:\s*(\d+)", output)[1])
    used, unit = re.search(r"used\s*=\s*([0-9.]+)([KMG])", output).groups()
    swap = round(float(used) * {"K": 1024, "M": 1024**2, "G": 1024**3}[unit])
    return status, swap


def monitor(server, finished, metrics, base_swap):
    while not finished.is_set():
        try:
            status, swap = pressure()
            lines = subprocess.check_output(
                ["/bin/ps", "-axo", "pgid=,rss="], timeout=2, text=True,
            ).splitlines()
            rss = sum(int(size) * 1024 for group, size in map(str.split, lines) if int(group) == server.pid)
            metrics["samples"] += 1
            metrics["peak_group_rss_bytes"] = max(metrics["peak_group_rss_bytes"], rss)
            metrics["peak_swap_bytes"] = max(metrics["peak_swap_bytes"], swap)
            metrics["pressure_levels"] = sorted(set(metrics["pressure_levels"] + [status]))
            if status != 1 or swap - base_swap > 1024**3:
                metrics["stop_reason"] = "memory pressure or swap limit"
                os.killpg(server.pid, signal.SIGTERM)
                return
        except (OSError, ValueError, TypeError, subprocess.SubprocessError):
            metrics["sampling_errors"] += 1
        finished.wait(0.75)


def download(arm, model, port, model_dir, manifest_name, folder, receipt):
    selected = model_blobs(expected_manifest(manifest_name))
    approved_total = sum(sum(model_blobs(expected_manifest(name)).values())
                         for _, _, _, name in ARMS.values() if name)
    if approved_total >= CAP_BYTES or storage_bytes() + sum(selected.values()) >= CAP_BYTES:
        raise ValueError("Approved model-store budget would be exceeded")
    model_dir.mkdir(mode=0o700, parents=True)
    started = time.monotonic()
    with serving(port, model_dir, folder / "download-server.log", receipt, "download_server_stopped"):
        env = dict(os.environ, OLLAMA_HOST=f"{LOCAL}:{port}", NO_COLOR="1")
        with (folder / "download.log").open("xb") as log:
            child = subprocess.Popen([str(OLLAMA), "pull", model], env=env, cwd=ROOT,
                                     stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                     start_new_session=True)
        try:
            while child.poll() is None:
                if time.monotonic() - started > 2700 or storage_bytes() >= CAP_BYTES:
                    raise TimeoutError("Download time or storage limit reached")
                time.sleep(1)
            if child.returncode != 0:
                raise RuntimeError("Ollama pull failed; see retained download log")
            tag = model.split(":")[1]
            namespace = model.split(":")[0]
            parsed = model_dir / "manifests/registry.ollama.ai/library" / namespace / tag
            if sha(parsed.read_bytes()) != sha(expected_manifest(manifest_name)):
                tags = inspect_local(port, "tags")["models"]
                if not any(t["name"] == model and t["digest"] == sha(expected_manifest(manifest_name)) for t in tags):
                    raise ValueError("Downloaded tag digest differed from the frozen registry manifest")
            for digest, size in selected.items():
                if (model_dir / "blobs" / digest.replace(":", "-")).stat().st_size != size:
                    raise ValueError("Downloaded blob size differs from the approved manifest")
        finally:
            if child.poll() is None:
                stop_process_group(child)
            receipt["download_seconds"] = round(time.monotonic() - started, 3)
            receipt["downloaded_store_bytes"] = storage_bytes()


def infer(arm, model, think, port, model_dir, expected_digest, folder, inputs, receipt):
    begun = time.monotonic()
    limit = begun + 1180
    status, base_swap = pressure()
    if status != 1:
        raise RuntimeError("Memory pressure was not normal at inference preflight")
    stats = {"samples": 0, "peak_group_rss_bytes": 0, "initial_swap_bytes": base_swap,
             "peak_swap_bytes": base_swap, "pressure_levels": [status], "sampling_errors": 0}
    receipt["memory"] = stats
    try:
        with serving(port, model_dir, folder / "inference-server.log", receipt, "inference_server_stopped") as server:
            tags = inspect_local(port, "tags")["models"]
            if not any(t["name"] == model and t["digest"] == expected_digest for t in tags):
                raise ValueError("Selected model digest could not be confirmed at inference start")
            show = inspect_local(port, "show", data={"model": model})
            controls = show.get("thinking")
            if think == "advertised":
                values = controls.get("values", []) if isinstance(controls, dict) else []
                think = next((value for value in ("medium", True) if value in values), True)
            receipt["think"] = think
            receipt["thinking_metadata"] = controls
            if isinstance(controls, dict) and "values" in controls and think not in controls["values"]:
                raise ValueError("Requested reasoning configuration was not advertised")
            receipt["capabilities"] = show.get("capabilities")
            receipt["verified_model_digest"] = expected_digest
            finished = threading.Event()
            watcher = threading.Thread(target=monitor, args=(server, finished, stats, base_swap), daemon=True)
            watcher.start()
            try:
                for case_id, ledger in inputs["inputs"].items():
                    remaining = limit - time.monotonic()
                    if remaining <= 0 or stats.get("stop_reason"):
                        raise TimeoutError("Inference time or resource limit reached")
                    started = time.monotonic()
                    payload = {"model": model, "think": think, "format": "json", "stream": False,
                               "keep_alive": "90s", "options": OPTIONS, "messages": [
                        {"role": "system", "content": inputs["prompt"]},
                        {"role": "user", "content": json.dumps(ledger, ensure_ascii=False, separators=(",", ":"))},
                    ]}
                    event = {"case": case_id, "status": "attempted",
                             "request_sha256": sha(json.dumps(payload).encode())}
                    receipt["calls"].append(event)
                    write(folder / "receipt.json", receipt)
                    try:
                        status, raw = request(port, "chat", min(150, remaining), payload)
                        (folder / f"{case_id}-raw.json").write_bytes(raw)
                        event.update(http_status=status, raw_sha256=sha(raw))
                        if status != 200:
                            event["status"] = "http_error"
                            break
                        response = json.loads(raw)
                        message = response["message"]
                        final = message.get("content", "").encode()
                        reasoning = message.get("thinking", "").encode()
                        (folder / f"{case_id}.txt").write_bytes(final)
                        event.update(final_sha256=sha(final), final_bytes=len(final), thinking_bytes=len(reasoning))
                        for name in ("done_reason", "prompt_eval_count", "eval_count", "load_duration",
                                     "eval_duration", "total_duration"):
                            event[name] = response.get(name)
                        try:
                            result = json.loads(final)
                        except ValueError:
                            result = None
                        audit = inputs["analysis_audit"](result, ledger["rows"])
                        event["schema_flags"] = audit
                        event["status"] = "completed" if isinstance(result, dict) and not audit and response.get("done_reason") == "stop" else "incomplete"
                        if case_id == CASE_IDS[0] and (not reasoning or event["status"] != "completed"):
                            event["stop_after_first_case"] = "thinking or usable final schema not verified"
                            break
                    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError) as exc:
                        event.update(status="failed", error_type=type(exc).__name__)
                        break
                    finally:
                        event["elapsed_seconds"] = round(time.monotonic() - started, 3)
                        write(folder / "receipt.json", receipt)
                        print(arm, case_id, event["status"], event["elapsed_seconds"], flush=True)
            finally:
                finished.set()
                watcher.join(timeout=5)
    finally:
        receipt["inference_seconds"] = round(time.monotonic() - begun, 3)


def run(arm):
    inputs = load_expected()
    from validation import reasoning_audit
    inputs["analysis_audit"] = reasoning_audit
    model, think, port, manifest = ARMS[arm]
    folder = ROOT / "runs" / arm
    folder.mkdir(mode=0o700, parents=True)
    receipt = {"model": model, "think": think, "options": OPTIONS, "calls": [],
               "external_charges_usd": 0, "max_calls": 4, "max_inference_seconds": 1200}
    write(folder / "receipt.json", receipt)
    try:
        if manifest:
            home = ROOT / "candidate-models" / arm
            expected = sha(expected_manifest(manifest))
            print(f"{arm} approved pull starting", flush=True)
            download(arm, model, port, home, manifest, folder, receipt)
            print(f"{arm} verified download complete", flush=True)
        else:
            home, expected = TRIAL / "models", BASE_DIGEST
        infer(arm, model, think, port, home, expected, folder, inputs, receipt)
    except BaseException as exc:
        receipt["stop"] = {"error_type": type(exc).__name__, "reason": str(exc)}
        raise
    finally:
        write(folder / "receipt.json", receipt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("arm", choices=tuple(ARMS))
    args = parser.parse_args()
    os.umask(0o077)
    signal.signal(signal.SIGALRM, signal_timeout)
    with (ROOT / "evaluation.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run(args.arm)
