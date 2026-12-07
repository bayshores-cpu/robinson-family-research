"""Check structure and literal evidence anchoring without doing genealogy."""

from datetime import date
import re


EVENTS = set("search school birth reported_birth baptism census marriage death register guide lead context".split())
GRADES = {"documented", "probable", "possible", "unresolved", "contradicted"}
FIELD_ORDER = ["source", "event", "subject", "date", "precision", "place",
               "occupation", "roles", "informant", "quote"]
MONTHS = {name: number for number, name in enumerate(
    "january february march april may june july august september october november december".split(), 1
)}


def years(value, precision):
    if not isinstance(value, str) or not isinstance(precision, str):
        raise ValueError("Date or precision has the wrong type")
    if precision == "year" and re.fullmatch(r"[12]\d{3}", value):
        return (int(value),)
    if precision == "range" and (match := re.fullmatch(r"([12]\d{3})\s*[-–—]\s*([12]\d{3})", value)):
        first, last = map(int, match.groups())
        if first <= last:
            return first, last
    fields = value.casefold().split()
    if precision == "month" and len(fields) == 2 and fields[0] in MONTHS:
        return (date(int(fields[1]), MONTHS[fields[0]], 1).year,)
    if precision == "day" and len(fields) == 3 and fields[1] in MONTHS:
        return (date(int(fields[2]), MONTHS[fields[1]], int(fields[0])).year,)
    raise ValueError("Date does not match its declared precision")


def catalog(case):
    return {item["id"]: item for item in case["sources"]}


def validate_rows(candidate, case):
    sources = catalog(case)
    rows, flags = [], []
    if not isinstance(candidate, list):
        candidate = []
        flags.append({"reason": "missing_row_list"})
    for number, item in enumerate(candidate, 1):
        if number > 11:
            flags.append({"reason": "row_limit", "omitted_count": len(candidate) - 11})
            break
        if not isinstance(item, list) or len(item) != len(FIELD_ORDER):
            flags.append({"row": number, "reason": "wrong_shape"})
            continue
        source_id, event, subject, when, precision, place, occupation, roles, informant, quote = item
        source = sources.get(source_id) if isinstance(source_id, str) else None
        if source is None or not isinstance(event, str) or event not in EVENTS:
            flags.append({"row": number, "reason": "unrecognized_source_or_event"})
            continue
        if not isinstance(quote, str) or len(quote) < 12 or quote not in source["excerpt"]:
            flags.append({"row": number, "source": source_id, "reason": "nonliteral_quote"})
            continue
        text = (source["kind"] + " | " + source["excerpt"]).casefold()

        def literal(value):
            return isinstance(value, str) and bool(value.strip()) and value.casefold() in text

        def checked(value, field):
            if value is None or literal(value):
                return value
            flags.append({"row": number, "source": source_id, "reason": "nonliteral_field", "field": field})
            return None

        subject = checked(subject, "subject")
        place = checked(place, "place")
        occupation = checked(occupation, "occupation")
        informant = checked(informant, "informant")
        if when is not None or precision is not None:
            try:
                if not literal(when):
                    raise ValueError("Unsupported date")
                years(when, precision)
            except ValueError:
                flags.append({"row": number, "source": source_id, "reason": "invalid_date_or_precision"})
                when = precision = None
        if not isinstance(roles, list):
            flags.append({"row": number, "source": source_id, "reason": "roles_not_list"})
            roles = []
        retained = []
        for pair in roles:
            if isinstance(pair, list) and len(pair) == 2 and all(literal(value) for value in pair):
                retained.append(pair)
            else:
                flags.append({"row": number, "source": source_id, "reason": "nonliteral_role_pair"})
        rows.append([source_id, event, subject, when, precision, place, occupation, retained, informant, quote])
    seen = {row[0] for row in rows}
    for missing in sorted(sources.keys() - seen):
        flags.append({"source": missing, "reason": "no_retained_row"})
    return rows, flags


def arithmetic(rows):
    """Report dated census minus birth-year differences without asserting identities."""
    births, censuses = set(), set()
    for source, event, _, value, precision, *_ in rows:
        if value is None or precision == "range":
            continue
        year = years(value, precision)[0]
        if event in {"birth", "reported_birth"}:
            births.add((source, year))
        elif event == "census":
            censuses.add((source, year))
    return [
        f"{csource} census year {cyear} minus {bsource} birth year {byear} = {cyear - byear}; "
        "calendar-year subtraction only, conditional on matching person"
        for csource, cyear in sorted(censuses)
        for bsource, byear in sorted(births)
        if 0 <= cyear - byear <= 120
    ][:6]


def reason_payload(case, rows):
    return {"case": case["id"], "question": case["question"], "column_order": FIELD_ORDER,
            "rows": rows, "python_checks": arithmetic(rows)}


def reasoning_audit(answer, rows):
    if not isinstance(answer, dict):
        return ["invalid_answer_object"]
    allowed = {row[0] for row in rows}
    flags = []

    def present(value):
        return isinstance(value, str) and bool(value.strip())

    def fields(item, names):
        return isinstance(item, dict) and all(present(item.get(name)) for name in names.split())

    def refs(item):
        values = item.get("refs")
        if not isinstance(values, list) or not values or not all(present(v) for v in values):
            flags.append("missing_refs")
        elif any(v not in allowed for v in values):
            flags.append("unsupported_source_id")

    conclusions = answer.get("conclusions")
    if not isinstance(conclusions, list) or not 1 <= len(conclusions) <= 4:
        flags.append("missing_or_out_of_range_conclusions")
    else:
        for item in conclusions:
            if not fields(item, "proposition finding grade") or item["grade"] not in GRADES:
                flags.append("malformed_conclusion")
            else:
                refs(item)
    bridge = answer.get("bridge")
    if not fields(bridge, "statement"):
        flags.append("malformed_bridge")
    else:
        refs(bridge)
    alternatives = answer.get("alternatives")
    if not isinstance(alternatives, list) or not 1 <= len(alternatives) <= 3 or not all(map(present, alternatives)):
        flags.append("malformed_alternatives")
    tests = answer.get("next_tests")
    if not isinstance(tests, list) or not tests or not all(
        fields(item, "question record lookup if_match if_different if_missing") for item in tests
    ):
        flags.append("malformed_next_tests")
    if not present(answer.get("fallback")):
        flags.append("missing_fallback")
    return sorted(set(flags))
