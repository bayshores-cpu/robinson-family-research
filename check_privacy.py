#!/usr/bin/env python3
"""Fail (exit 1) if a built site contains anything that must not be published.
Usage: python3 check_privacy.py <site-dir>
       python3 check_privacy.py --files a.md b.md ..."""
import os, re, subprocess, sys

def load_private_name_patterns():
    """Word-boundary patterns for living relatives' given names.
    Loaded from an untracked local file so the names are not in the repository.
    If the file is missing (as in CI), return no name patterns; other checks still run.
    Override the path with PRIVACY_NAMES_FILE. Default files: private-names.txt
    next to this script, or in the current working directory. One name per line;
    blank lines and # comments are ignored.
    """
    env = os.environ.get("PRIVACY_NAMES_FILE", "").strip()
    candidates = [env] if env else []
    here = os.path.dirname(os.path.abspath(__file__))
    candidates += [
        os.path.join(here, "private-names.txt"),
        os.path.join(os.getcwd(), "private-names.txt"),
    ]
    path = next((c for c in candidates if c and os.path.isfile(c)), None)
    if not path:
        return []
    pats = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            name = line.strip()
            if not name or name.startswith("#"):
                continue
            pats.append(r"\b" + re.escape(name) + r"\b")
    return pats

texts = {}
if len(sys.argv) > 1 and sys.argv[1] == "--files":
    # Scan arbitrary markdown files (e.g. research-queue.md, collaboration-log.md, reviews).
    for f in sys.argv[2:]:
        if os.path.exists(f):
            texts[f] = open(f, encoding="utf-8").read()
else:
    d = sys.argv[1] if len(sys.argv) > 1 else "site"
    for f in ("family-research.md", "llms.txt", "robots.txt"):
        texts[f] = open(os.path.join(d, f), encoding="utf-8").read()
    h = open(os.path.join(d, "index.html"), encoding="utf-8").read()
    texts["index.html"] = re.sub(r"<style>.*?</style>", "", h, flags=re.S)  # CSS has @media/@page
    pdf = os.path.join(d, "family-research.pdf")
    if os.path.exists(pdf):
        texts["family-research.pdf"] = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
BAD = [r"@", r"(?i)password", r"(?i)passcode", r"COL77\d", r"\b8789\b", r"\b\d+(\.\d+)?\s?cM\b",
       r"(?i)glynr45", r"73996324",
       r"(?i)ratter", r"\$\s?\d", r"(?i)visa|mastercard|worldpay|subscription", r"(?i)\bvault\b", r"(?i)credit card", r"(?i)\btoken\b",
       r"\b3227457\b", r"(?i)coeur d"] + load_private_name_patterns()
bad = 0
# Certificate costs in GBP are published on purpose (Glyn, t562u); phone-number
# check runs on md/html only (PDF table layout puts numbers side by side).
PHONE = r"\+?\d[\d\s().-]{9,}\d"
ISO = r"\b\d{4}-\d{2}-\d{2}(?:[ T-]\d{2}:?\d{2})?\b"
for name, t in texts.items():
    for pat in BAD + ([PHONE] if not name.endswith(".pdf") else []):
        # ISO dates and date-stamped file names (2026-12-01, 2026-12-01-0502) are not phone numbers.
        tt = re.sub(ISO, lambda m: "D" * len(m.group()), t) if pat == PHONE else t
        for mt in re.finditer(pat, tt):
            s = t[max(0, mt.start()-40):mt.end()+40].replace("\n", " ")
            print(f"PRIVACY HIT {name}: /{pat}/ …{s}…"); bad += 1
print("privacy check:", "FAILED" if bad else "clean", f"({len(texts)} files)")
sys.exit(1 if bad else 0)
