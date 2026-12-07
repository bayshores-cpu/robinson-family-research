"""Verify original calibration responses and report structural issues for review."""

import json
import re

from run_calibration import ROOT, digest, preregistered_inputs


GRADES = {"documented", "probable", "possible", "unresolved", "contradicted"}
STATUSES = {"observed", "inferred", "hypothesis", "conflict", "unknown", "not applicable"}
NEXT_KEYS = {"question", "record", "lookup", "if_match", "if_different", "if_missing", "fallback"}
REFERENCE = re.compile(r"\bGR\d{2}-[A-Za-z0-9]+\b")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def inspect(content, allowed):
    refs = set(REFERENCE.findall(content))
    errors, deviations = [], []
    try:
        answer = json.loads(content)
    except ValueError:
        answer = None
    if not isinstance(answer, dict):
        return ["invalid_answer_object"], deviations, sorted(refs - allowed)
    test = answer.get("next_test")
    if not isinstance(test, dict) or any(not nonempty(test.get(k)) for k in NEXT_KEYS):
        errors.append("next_test_missing_fields")
    for section, keys, label, vocabulary, cap in (
        ("conclusions", ("finding", "strongest_link"), "grade", GRADES, 2),
        ("ledger", ("claim",), "status", STATUSES, 5),
    ):
        entries = answer.get(section)
        if not isinstance(entries, list) or not entries:
            errors.append(f"{section}_missing")
            continue
        if len(entries) > cap:
            deviations.append(f"{section}_over_cap")
        for entry in entries:
            if not isinstance(entry, dict) or any(not nonempty(entry.get(k)) for k in keys):
                errors.append(f"{section}_entry_missing_fields")
                continue
            value = entry.get(label)
            normalized = value.casefold() if nonempty(value) else None
            if normalized not in vocabulary:
                deviations.append(f"{section}_{label}_outside_vocabulary")
            explicit = entry.get("refs")
            if not isinstance(explicit, list) or any(not nonempty(ref) for ref in explicit):
                errors.append(f"{section}_refs_invalid")
            else:
                refs.update(explicit)
                if not explicit and (section == "conclusions" or normalized not in {"unknown", "not applicable"}):
                    deviations.append(f"{section}_refs_empty")
    alternatives = answer.get("alternatives")
    if not isinstance(alternatives, list) or not alternatives or any(not nonempty(a) for a in alternatives):
        errors.append("alternatives_missing")
    elif len(alternatives) > 2:
        deviations.append("alternatives_over_cap")
    return sorted(set(errors)), sorted(set(deviations)), sorted(refs - allowed)


def main():
    cases, _, _, _ = preregistered_inputs()
    keys = {c["id"]: {s["id"] for s in c["sources"]} for c in cases}
    path = ROOT / "calibration-run"
    receipt = json.loads((path / "receipt.json").read_bytes())
    preserved = []
    for call in receipt["calls"]:
        case = call["case"]
        item = {"case": case, "status": call["status"], "content": None}
        if "answer_sha256" in call:
            raw = (path / "original" / f"{case}.json").read_bytes()
            exact = (path / "original" / f"{case}.txt").read_bytes()
            if digest(raw) != call["raw_sha256"] or digest(exact) != call["answer_sha256"]:
                raise ValueError(f"Original changed: {case}")
            content = exact.decode()
            if json.loads(raw)["message"]["content"] != content:
                raise ValueError(f"Original string differs from API response: {case}")
            errors, deviations, unknown = inspect(content, keys[case])
            item.update(content=content, sha256=digest(exact), missing_or_malformed_fields=errors,
                        format_deviations=deviations, unknown_refs=unknown)
        preserved.append(item)
    data = json.dumps({"purpose": "calibration", "answers": preserved}, ensure_ascii=False, indent=2) + "\n"
    target = path / "original-answers.json"
    if target.exists():
        if target.read_text() != data:
            raise ValueError("Existing answer bundle differs from the preserved originals")
    else:
        with target.open("x") as output:
            output.write(data)
    for item in preserved:
        print(item["case"], item["status"], item.get("missing_or_malformed_fields"),
              item.get("format_deviations"), item.get("unknown_refs"))


if __name__ == "__main__":
    main()
