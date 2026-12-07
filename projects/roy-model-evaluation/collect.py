"""Verify and bundle final model answers without moving local reasoning traces."""

from pathlib import Path
import json

from evaluate import ARMS, CASE_IDS, OPTIONS, ROOT, load_expected, sha, write


def main():
    inputs = load_expected()
    final = {"answers": {}, "arms": {}}
    total = 0
    for arm in ARMS:
        folders = [ROOT / "runs" / arm, ROOT / "runs" / f"{arm}-remaining"]
        answers = {}
        metrics = []
        for folder in folders:
            source = folder / "receipt.json"
            if not source.exists():
                continue
            receipt = json.loads(source.read_bytes())
            for stage in ("download", "inference"):
                key = f"{stage}_server_stopped"
                if key in receipt and not receipt[key]:
                    raise ValueError("An engine process was not confirmed stopped")
            metrics.append(receipt)
            for call in receipt["calls"]:
                case = call["case"]
                if case not in CASE_IDS or case in answers:
                    raise ValueError("Unexpected or repeated case")
                payload = {"model": receipt["model"], "think": receipt["think"],
                           "format": "json", "stream": False, "keep_alive": "90s",
                           "options": OPTIONS, "messages": [
                               {"role": "system", "content": inputs["prompt"]},
                               {"role": "user", "content": json.dumps(
                                   inputs["inputs"][case], ensure_ascii=False, separators=(",", ":")
                               )},
                           ]}
                if sha(json.dumps(payload).encode()) != call["request_sha256"]:
                    raise ValueError(f"Exact inference request could not be reproduced: {arm} {case}")
                if "raw_sha256" in call and sha((folder / f"{case}-raw.json").read_bytes()) != call["raw_sha256"]:
                    raise ValueError("Original API response hash mismatch")
                text = None
                if "final_sha256" in call:
                    data = (folder / f"{case}.txt").read_bytes()
                    if sha(data) != call["final_sha256"]:
                        raise ValueError("Original final answer hash mismatch")
                    text = data.decode()
                    raw = json.loads((folder / f"{case}-raw.json").read_bytes())
                    if raw["message"].get("content", "") != text:
                        raise ValueError("Original final answer differs from API response")
                answers[case] = {"content": text, **call}
        final["answers"][arm] = answers
        final["arms"][arm] = metrics
        total += sum(r.get("inference_seconds", 0) for r in metrics)
    if total > 3600 or sum(len(a) for a in final["answers"].values()) > 12:
        raise ValueError("Evaluation cap exceeded")
    final["total_inference_seconds"] = round(total, 3)
    write(ROOT / "comparison-evidence.json", final)
    print({k: [(case, value["status"]) for case, value in v.items()] for k, v in final["answers"].items()})


if __name__ == "__main__":
    main()
