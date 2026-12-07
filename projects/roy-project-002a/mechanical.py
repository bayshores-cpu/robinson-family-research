"""Compute arithmetic from the frozen calibration packets without judging claims."""

import re


def checks(case):
    sources = {entry["id"]: entry["excerpt"] for entry in case["sources"]}
    if case["id"] == "GR02":
        birth = int(re.search(r"born 8 June (\d{4})", sources["GR02-B"])[1])
        return f"1851 minus the birth year is {1851 - birth}; completed age could be 1 or 2 without the census date."
    if case["id"] == "GR04":
        earlier = int(re.search(r"26 January (\d{4})", sources["GR04-A"])[1])
        later = int(re.search(r"year (\d{4})", sources["GR04-D"])[1])
        return f"1921 minus {earlier} is {1921 - earlier}; 1921 minus {later} is {1921 - later}. These are year differences."
    if case["id"] == "GR07":
        residents = re.search(r"(\w+, \w+ and \w+) are listed", sources["GR07-A"])[1]
        named = len(re.split(", | and ", residents))
        return f"The supplied 1911 excerpt lists {named} named children in the household sentence."
    return ""


def user_text(packet, dumps):
    check = checks(packet)
    block = dumps(packet, ensure_ascii=False)
    return block + ("\nPython check: " + check if check else "")
