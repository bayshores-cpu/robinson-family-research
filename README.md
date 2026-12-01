# Robinson family research dashboard

Plain, JavaScript-free edition of Glyn Robinson’s family research dashboard (paternal, maternal, his wife’s side, genetic genealogy and cultural-history tracks, certificate tracker and change log), readable by people, search engines and AI assistants.

- Web: https://bayshores-cpu.github.io/robinson-family-research/
- Markdown export: https://bayshores-cpu.github.io/robinson-family-research/family-research.md
- PDF export: https://bayshores-cpu.github.io/robinson-family-research/family-research.pdf

## How it works

`src/family-research.md` is the only file to edit. On every push, `.github/workflows/pages.yml` runs `build.py`, which regenerates `index.html`, `family-research.md` (the consolidated export, with a “Last updated” stamp), `family-research.pdf`, `robots.txt`, `llms.txt` and `sitemap.xml`, runs `check_privacy.py`, and commits the results to the root of `main` (and to `gh-pages`). The HTML and the exports always come from the same source in the same run.

Privacy: living people other than Glyn appear as “Living [surname]”; no DNA data, DNA-match names, account details, order references, contact details or payment details are published.
