"""Complete unattempted cases after a supported model missed the output contract."""

import argparse
import fcntl
import json
import os
import signal

import evaluate as run
from validation import reasoning_audit


def main(arm):
    inputs = run.load_expected()
    model, _, port, manifest = run.ARMS[arm]
    first = run.ROOT / "runs" / arm
    original = json.loads((first / "receipt.json").read_bytes())
    calls = original["calls"]
    if not (len(calls) == 1 and calls[0]["case"] == run.CASE_IDS[0]
            and calls[0].get("thinking_bytes", 0) > 0
            and calls[0].get("http_status") == 200
            and calls[0].get("status") == "incomplete"
            and calls[0].get("stop_after_first_case")
            and original["inference_server_stopped"]
            and not original.get("stop")
            and original["options"] == run.OPTIONS
            and original["inference_seconds"] + 480 < original["max_inference_seconds"]):
        raise ValueError("Continuation is only for unattempted cases after an incomplete first response")
    think = original["think"]
    folder = run.ROOT / "runs" / f"{arm}-remaining"
    folder.mkdir(mode=0o700)
    inputs["inputs"] = {i: inputs["inputs"][i] for i in run.CASE_IDS[1:]}
    inputs["analysis_audit"] = reasoning_audit
    receipt = {"model": model, "think": think, "options": run.OPTIONS, "calls": [],
               "external_charges_usd": 0, "max_calls": 3, "prior_completed_inference_seconds": original["inference_seconds"],
               "continuation": "unattempted cases only; no retry of incomplete first case"}
    run.write(folder / "receipt.json", receipt)
    model_dir, expected = (
        (run.ROOT / "candidate-models" / arm, run.sha(run.expected_manifest(manifest)))
        if manifest else (run.TRIAL / "models", run.BASE_DIGEST)
    )
    try:
        run.infer(arm, model, think, port, model_dir, expected, folder, inputs, receipt)
    except BaseException as exc:
        receipt["stop"] = {"error_type": type(exc).__name__, "reason": str(exc)}
        raise
    finally:
        run.write(folder / "receipt.json", receipt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("arm", choices=tuple(run.ARMS))
    args = parser.parse_args()
    os.umask(0o077)
    signal.signal(signal.SIGALRM, run.signal_timeout)
    with (run.ROOT / "evaluation.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main(args.arm)
