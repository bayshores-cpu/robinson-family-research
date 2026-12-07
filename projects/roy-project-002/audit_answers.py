"""Verify frozen inputs and preserve exact answer strings in a reviewable JSON bundle."""

import json
from pathlib import Path
import re

from run_benchmark import ROOT, digest


CLAIM_ID = re.compile(r"\bGR\d{2}-[A-Z][A-Z0-9]*\b")
SECTIONS = {
    "facts": list, "contradictions": list, "conclusion": dict,
    "explanations": list, "next_source": str, "fallback": str, "limitations": str,
}


def inspect_answer(content, supplied):
    try:
        parsed = json.loads(content)
    except (ValueError, TypeError):
        return {"schema_errors": ["invalid_json"], "unknown_ids": sorted(set(CLAIM_ID.findall(content)) - supplied)}
    if not isinstance(parsed, dict):
        return {"schema_errors": ["expected_object"], "unknown_ids": sorted(set(CLAIM_ID.findall(content)) - supplied)}
    errors = [
        name for name, required_type in SECTIONS.items()
        if not isinstance(parsed.get(name), required_type)
    ]
    references = set(CLAIM_ID.findall(content))
    for section in ("facts", "contradictions", "conclusion"):
        if section in errors:
            continue
        values = [parsed[section]] if section == "conclusion" else parsed[section]
        for claim in values:
            sources = claim.get("sources") if isinstance(claim, dict) else None
            if (not isinstance(sources, list) or not sources
                or any(not isinstance(source, str) for source in sources)):
                errors.append(f"{section}.sources")
            else:
                references.update(sources)
    return {"schema_errors": sorted(set(errors)), "unknown_ids": sorted(references - supplied)}


def main():
    freeze = json.loads((ROOT / "reference/preflight.json").read_bytes())
    for name, fingerprint in freeze["sha256"].items():
        archived = "reference/frozen-run_benchmark.py" if name == "run_benchmark.py" else name
        if digest((ROOT / archived).read_bytes()) != fingerprint:
            raise ValueError(f"Frozen file changed: {name}")
    cases = json.loads((ROOT / "inputs/cases.json").read_bytes())["cases"]
    receipt = json.loads((ROOT / "run/receipt.json").read_bytes())
    cases_by_id = {item["id"]: item for item in cases}
    answers = []
    for event in receipt["calls"]:
        case = event["case"]
        raw = ROOT / "run/original" / f"{case}.json"
        if "raw_sha256" in event and digest(raw.read_bytes()) != event["raw_sha256"]:
            raise ValueError(f"Local response changed: {case}")
        if "answer_sha256" not in event:
            answers.append({"case": case, "status": event["status"], "content": None})
            continue
        original = (ROOT / "run/original" / f"{case}.txt").read_bytes()
        content = original.decode()
        if digest(original) != event["answer_sha256"]:
            raise ValueError(f"Answer changed: {case}")
        if json.loads(raw.read_bytes())["message"]["content"] != content:
            raise ValueError(f"Answer differs from local response: {case}")
        source_ids = {source["id"] for source in cases_by_id[case]["sources"]}
        answers.append({"case": case, "status": event["status"], "sha256": digest(original),
                        "content": content, **inspect_answer(content, source_ids)})
    bundle = ROOT / "run/original-answers.json"
    expected = (json.dumps({"schema": 1, "answers": answers}, ensure_ascii=False, indent=2) + "\n").encode()
    if bundle.exists():
        if bundle.read_bytes() != expected:
            raise ValueError("Existing review bundle differs from the original answers")
    else:
        with bundle.open("xb") as output:
            output.write(expected)
    for answer in answers:
        print(answer["case"], answer["status"], answer.get("schema_errors"), answer.get("unknown_ids"))


if __name__ == "__main__":
    main()
