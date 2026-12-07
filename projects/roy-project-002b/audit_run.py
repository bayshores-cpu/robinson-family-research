"""Verify the frozen diagnostic, preserve original model strings, and audit isolation."""

import json

from local_runtime import digest
from run_diagnostic import ROOT, frozen_inputs
from validation import validate_rows


def main():
    cases, verified, extract_prompt, reason_prompt = frozen_inputs()
    freeze = json.loads((ROOT / "freeze.json").read_bytes())
    key_file = "reference/score-key.json"
    if digest((ROOT / key_file).read_bytes()) != freeze["sha256"][key_file]:
        raise ValueError("Frozen scoring key changed")
    path = ROOT / "run"
    receipt = json.loads((path / "receipt.json").read_bytes())
    ledgers = json.loads((path / "used-ledgers.json").read_bytes())
    inputs = {case["id"]: case for case in cases}
    answers = []
    for entry in receipt["calls"]:
        call = entry["id"]
        case, stage = call.split("-", 1)
        if stage == "extraction":
            instruction = extract_prompt
            payload = {"sources": inputs[case]["sources"]}
            options = receipt["extract_options"]
        else:
            instruction = reason_prompt
            arm = stage[-1]
            payload = ledgers[case]["reasoning_inputs"][arm]
            options = receipt["reason_options"]
            if arm == "B" and payload["rows"] != verified[case]:
                raise ValueError("Verified arm changed")
        messages = [
            {"role": "system", "content": instruction},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=False, separators=(",", ":"))},
        ]
        request = {"model": receipt["model"], "format": "json", "stream": False, "think": False,
                   "keep_alive": "60s", "options": options, "messages": messages}
        if digest(json.dumps(request).encode()) != entry["request_sha256"]:
            raise ValueError(f"Prompt reconstruction differs for {call}")
        record = {"id": call, "status": entry["status"], "content": None}
        if "answer_sha256" in entry:
            raw = (path / "original" / f"{call}.json").read_bytes()
            original = (path / "original" / f"{call}.txt").read_bytes()
            if digest(raw) != entry["raw_sha256"] or digest(original) != entry["answer_sha256"]:
                raise ValueError(f"Original response changed for {call}")
            content = original.decode()
            if json.loads(raw)["message"]["content"] != content:
                raise ValueError(f"Original string differs from server response for {call}")
            if stage == "extraction":
                try:
                    parsed = json.loads(content)
                except ValueError:
                    parsed = None
                rows, flags = validate_rows(parsed.get("rows") if isinstance(parsed, dict) else None, inputs[case])
                if (rows != ledgers[case]["reasoning_inputs"]["A"]["rows"]
                    or flags != ledgers[case]["extraction_flags"]):
                    raise ValueError(f"Retained extraction does not match the original for {call}")
            record.update(content=content, sha256=digest(original))
        answers.append(record)
    output = path / "original-answers.json"
    result = json.dumps({"purpose": "two-stage diagnostic", "answers": answers},
                        ensure_ascii=False, indent=2) + "\n"
    if output.exists():
        if output.read_text() != result:
            raise ValueError("Published answer bundle differs from originals")
    else:
        with output.open("x") as stream:
            stream.write(result)
    print(f"Verified {len(answers)} exact request fingerprints and response records.")


if __name__ == "__main__":
    main()
