#!/usr/bin/env python3
"""Build the static, JavaScript-free family research site.

Source of truth: src/family-research.md
Outputs (in ./site/ by default, or the directory given as argv[1]):
  index.html, family-research.md, family-research.pdf (if WeasyPrint is
  available), robots.txt, llms.txt, .nojekyll
Run:  python3 build.py [outdir]
"""
import datetime, html, os, re, sys
from zoneinfo import ZoneInfo
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src", "family-research.md")
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "site"))
SITE_URL = os.environ.get("SITE_URL", "https://bayshores-cpu.github.io/robinson-family-research/").rstrip("/") + "/"
REPO_URL = "https://github.com/bayshores-cpu/robinson-family-research"
LABELS = {"DOCUMENTED": "success", "PROBABLE": "warning", "POSSIBLE": "warning",
          "PENDING": "warning", "WRONG": "danger", "Bayanne only": "neutral"}

raw = open(SRC, encoding="utf-8").read()
meta = {}
m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
if m:
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip().strip('"')
    raw = raw[m.end():]
title = meta.get("title", "Family research")
summary = meta.get("summary", "")

now = datetime.datetime.now(ZoneInfo("Europe/London"))
stamp = os.environ.get("BUILD_STAMP") or now.strftime("%-d %B %Y, %H:%M %Z (Europe/London)")
os.makedirs(OUT, exist_ok=True)

# ---------- Markdown export ----------
export_body = re.sub(r"\s*\{#[\w-]+\}", "", raw)
export_body = re.sub(r"^## Contents\n.*?(?=^## )", "", export_body, flags=re.S | re.M)
export = (f"<!-- Consolidated research export. Generated from src/family-research.md; do not edit by hand. -->\n\n"
          + export_body.strip().replace(
              "\n", f"\n\n_Last updated: {stamp}. Web version: {SITE_URL} · PDF: {SITE_URL}family-research.pdf_\n", 1)
          + "\n")
open(os.path.join(OUT, "family-research.md"), "w", encoding="utf-8").write(export)

# ---------- HTML ----------
body_md = re.sub(r"^# .*\n+(_.*_\n+)?", "", raw.lstrip(), count=1)  # title/summary rendered in header
md = markdown.Markdown(extensions=["tables", "attr_list", "sane_lists"])
body = md.convert(body_md)

TONES = {"NOTE": "info", "WARNING": "warning"}
body = re.sub(r"<blockquote>\s*<p>\[!(NOTE|WARNING)\]\s*(.*?)</blockquote>",
              lambda mt: f'<aside class="callout {TONES[mt.group(1)]}" role="note"><p>{mt.group(2).strip()}</aside>',
              body, flags=re.S)
for lab, tone in LABELS.items():
    body = body.replace(f"<strong>{lab}</strong>", f'<span class="status {tone}">{html.escape(lab)}</span>')
# contents list -> nav
body = re.sub(r'<h2 id="contents">Contents</h2>\s*(<ul>.*?</ul>)\s*(?=<h2)',
              r'<nav class="toc" aria-label="Contents"><p class="toc-h">Contents</p>\1</nav>', body, count=1, flags=re.S)
body = re.sub(r"<table>", '<div class="table-wrap"><table>', body).replace("</table>", "</table></div>")

CSS = """
:root{--bg:#FCFCFC;--fg:#141414;--muted:#5c5c5c;--rule:#14141414;--stroke:#1414141F;--card:#F4F4F4;
--success:#009957;--success-bg:#00995714;--warning:#A15C00;--warning-bg:#E8A0001A;--danger:#C21D2E;--danger-bg:#C21D2E14;
--info:#1F5FBF;--info-bg:#1F5FBF12;--neutral-bg:#1414140D}
@media (prefers-color-scheme:dark){:root{--bg:#070707;--fg:#FCFCFC;--muted:#a8a8a8;--rule:#FCFCFC14;--stroke:#FCFCFC1F;--card:#111111;
--success:#00C972;--success-bg:#00C9721A;--warning:#F0B54A;--warning-bg:#F0B54A1A;--danger:#FF263C;--danger-bg:#FF263C1A;--info:#7FB0FF;--info-bg:#7FB0FF14;--neutral-bg:#FCFCFC12}}
*{box-sizing:border-box}
html{background:var(--bg);color:var(--fg)}
body{margin:0;font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
main{max-width:720px;margin:0 auto;padding:48px 20px 96px}
header.page h1{font-size:2rem;line-height:1.2;letter-spacing:-0.02em;margin:0 0 12px}
header.page .summary{font-size:1.125rem;color:var(--muted);margin:0 0 16px}
.exports{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 8px}
.exports a{display:inline-block;padding:6px 12px;border:1px solid var(--stroke);border-radius:999px;color:var(--fg);text-decoration:none;font-size:.9rem;background:var(--card)}
.exports a:hover{border-color:var(--fg)}
.stamp{font-size:.85rem;color:var(--muted);margin:4px 0 0}
.note{font-size:.95rem;color:var(--muted)}
h2{font-size:1.4rem;letter-spacing:-0.01em;margin:56px 0 12px;padding-top:16px;border-top:1px solid var(--rule)}
h3{font-size:1.15rem;margin:36px 0 10px}
p{margin:0 0 14px}
a{color:inherit;text-underline-offset:2px}
nav.toc{border:1px solid var(--stroke);border-radius:12px;padding:14px 20px;margin:28px 0;background:var(--card)}
nav.toc .toc-h{font-weight:600;margin:0 0 6px}
nav.toc ul{margin:0;padding-left:18px}nav.toc li{margin:2px 0}
ul,ol{padding-left:22px;margin:0 0 16px}li{margin:6px 0}
.callout{border-radius:12px;padding:14px 18px;margin:20px 0;border:1px solid var(--stroke)}
.callout p:last-child{margin-bottom:0}
.callout.info{background:var(--info-bg);border-color:color-mix(in srgb,var(--info) 30%,transparent)}
.callout.warning{background:var(--warning-bg);border-color:color-mix(in srgb,var(--warning) 35%,transparent)}
.table-wrap{overflow-x:auto;margin:16px 0 24px;border:1px solid var(--stroke);border-radius:12px}
table{border-collapse:collapse;width:100%;font-size:.93rem}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--rule)}
th{font-weight:600;background:var(--card)}
tr:last-child td{border-bottom:0}
td:first-child{font-weight:500;min-width:9em}
.status{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.04em;padding:2px 8px;border-radius:999px;white-space:nowrap}
.status.success{color:var(--success);background:var(--success-bg)}
.status.warning{color:var(--warning);background:var(--warning-bg)}
.status.danger{color:var(--danger);background:var(--danger-bg)}
.status.neutral{color:var(--muted);background:var(--neutral-bg)}
hr{border:0;border-top:1px solid var(--rule);margin:32px 0}
footer{font-size:.85rem;color:var(--muted);margin-top:48px;border-top:1px solid var(--rule);padding-top:16px}
.backtop{position:fixed;right:20px;bottom:20px;padding:8px 14px;border-radius:999px;background:var(--fg);color:var(--bg);text-decoration:none;font-size:.85rem}
@media print{.backtop,.exports{display:none}main{max-width:none;padding:0}h2{break-after:avoid}tr{break-inside:avoid}
 @page{size:A4;margin:16mm 14mm}body{font-size:10.5pt}}
"""

desc = html.escape(summary)
page = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{SITE_URL}">
<link rel="alternate" type="text/markdown" href="family-research.md" title="Markdown export">
<link rel="alternate" type="application/pdf" href="family-research.pdf" title="PDF export">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<style>{CSS}</style>
</head>
<body id="top">
<main>
<header class="page">
<h1>{html.escape(title)}</h1>
<p class="summary">{desc}</p>
<div class="exports">
<a href="family-research.md">Markdown export (family-research.md)</a>
<a href="family-research.pdf">PDF export (family-research.pdf)</a>
<a href="llms.txt">llms.txt</a>
</div>
<p class="stamp">Last updated: <time datetime="{now.isoformat(timespec='minutes')}">{html.escape(stamp)}</time></p>
</header>
<article>
{body}
</article>
<footer>
<p>Last updated: {html.escape(stamp)}. This page is plain HTML and needs no JavaScript or login. The Markdown and PDF exports are regenerated from the same source file on every update. Source: <a href="{REPO_URL}">{REPO_URL}</a>.</p>
</footer>
</main>
<a class="backtop" href="#top">Back to top</a>
</body>
</html>
"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

open(os.path.join(OUT, "robots.txt"), "w").write(
    "# All crawlers, including AI assistants, are welcome.\n"
    + "".join(f"User-agent: {ua}\nAllow: /\n\n" for ua in
              ["GPTBot", "ChatGPT-User", "OAI-SearchBot", "ClaudeBot", "Claude-User", "PerplexityBot", "Google-Extended", "*"])
    + f"Sitemap: {SITE_URL}sitemap.xml\n")
open(os.path.join(OUT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{now.date().isoformat()}</lastmod></url>\n"
              for p in ["", "family-research.md", "family-research.pdf"]) + "</urlset>\n")
open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(
    f"# {title}\n\n> {summary}\n\n"
    "Genealogy research on the Robinson family tree (Robinson, Smith of Unst, Yates, Cargill, Bowker, Thompson and Shelley lines). "
    "Every fact carries a confidence label: DOCUMENTED, PROBABLE, POSSIBLE, WRONG or PENDING. Living people other than Glyn Robinson are shown as 'Living [surname]'.\n\n"
    f"Last updated: {stamp}\n\n## Full text\n\n"
    f"- [Consolidated Markdown export]({SITE_URL}family-research.md): the complete research summary in one file\n"
    f"- [PDF export]({SITE_URL}family-research.pdf)\n"
    f"- [HTML version]({SITE_URL})\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")

try:
    from weasyprint import HTML
    HTML(string=page.replace('<a class="backtop" href="#top">Back to top</a>', ""), base_url=OUT).write_pdf(
        os.path.join(OUT, "family-research.pdf"))
except ImportError:
    print("WeasyPrint not installed; PDF skipped", file=sys.stderr)
print("built", OUT, stamp)
