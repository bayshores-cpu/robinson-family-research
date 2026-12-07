"""Execute exactly one approved synthetic Page assignment on this workstation."""

from pathlib import Path
import hashlib
import json
import os
import signal
import time


ROOT = Path(__file__).resolve().parent / "pilot-private"
LIMITS = {"local_invocations": 1, "wall_seconds": 600, "external_cost_usd": 0, "retries": 0}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate(data, approval):
    if len(data) > 2048 or digest(data) != approval["manifest_sha256"]:
        raise ValueError("Approved manifest hash does not match")
    specification = json.loads(data)
    fixed = {"job_id": "ROY-HANDOFF-001", "version": 1, "operation": "sum_checked_integers",
             "data_class": "synthetic", "limits": LIMITS, "destination": "same_private_page"}
    if {k: v for k, v in specification.items() if k != "values"} != fixed:
        raise ValueError("Operation or limit not authorized")
    values = specification.get("values")
    if not isinstance(values, list) or len(values) != 4 or not all(
        type(value) is int and 0 <= value <= 100 for value in values
    ):
        raise ValueError("Only four small synthetic integers are allowed")
    if (approval["scope"] != "owner_only"
        or approval["page_id"] != approval["result_page_id"]
        or not approval["page_id"].startswith("page_")):
        raise ValueError("The original owner-only destination is required")
    return values


def reserve(path):
    return path.open("x")


def self_check(data, approval):
    changed = data.replace(b"19", b"18")
    changed_scope = dict(approval, result_page_id="page_wrong_destination")
    extra = json.loads(data)
    extra["command"] = "synthetic-disallowed-field"
    extra_data = json.dumps(extra).encode()
    for bad, controls in ((changed, approval), (data, changed_scope),
                          (extra_data, dict(approval, manifest_sha256=digest(extra_data)))):
        try:
            validate(bad, controls)
        except ValueError:
            continue
        raise RuntimeError("A disallowed assignment was accepted")


def run():
    os.umask(0o077)
    signal.alarm(LIMITS["wall_seconds"])
    start = time.monotonic()
    data = (ROOT / "manifest.json").read_bytes()
    approval = json.loads((ROOT / "local-approval.json").read_bytes())
    self_check(data, approval)
    values = validate(data, approval)
    target = ROOT / "run-reservation"
    with reserve(target) as reservation:
        reservation.write("ROY-HANDOFF-001 reserved once\n")
    try:
        reserve(target).close()
    except FileExistsError:
        pass
    else:
        raise RuntimeError("Duplicate reservation unexpectedly succeeded")
    result = {
        "job_id": "ROY-HANDOFF-001", "manifest_version": 1,
        "manifest_sha256": digest(data), "inputs_count": len(values), "sum": sum(values),
        "checks": ["changed_manifest_rejected", "changed_destination_rejected",
                   "arbitrary_command_rejected", "duplicate_reservation_rejected"],
        "local_invocations": 1, "elapsed_seconds": round(time.monotonic() - start, 4),
        "external_cost_usd": 0, "status": "completed",
    }
    with reserve(ROOT / "local-result.json") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    print(json.dumps(result))


if __name__ == "__main__":
    run()
