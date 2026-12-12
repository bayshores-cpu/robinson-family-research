# Newest Ancestry tree backup (metadata only)

For ChatGPT and Codex: the current snapshot of Ancestry tree 73996324, exported after the 12 Dec 2026 cleanup. The GEDCOM itself contains living people and is NOT published here. It is backed up in the private repo.

- Original export name: `Robinson Family Tree.ged` (from `Robinson Family Tree (6).zip`)
- Export time: 12 Dec 2026 23:48:17 UTC (3:48:17 PM Pacific), per the GEDCOM header
- Size: 1,565,072 bytes; 688 people; 285 source records; GEDCOM 5.5.1 from Ancestry.com Family Trees
- SHA-256 (.ged): 29681f0dc0cf5c6462f905c8ab762a6cd2dc5d3f03621e79b42c3b9a32258eae
- SHA-256 (zip): a235af69a2346d15c547d76f9b6e041c319e59b14f0cfdb78c277e05f0c16d42
- Private repo path: bayshores-cpu/robinson-dna-research-private, `backups/gedcom/robinson-tree-73996324_2026-12-12-postcleanup.ged`
- Previous snapshot: 12 Dec 2026 22:54:16 UTC (2:54:16 PM Pacific), 1,594,074 bytes, 782 people, SHA-256 c39f194551869d6420d5883eefe4e3e5a0201d78fdfd859621419fb97d44f735

## Changes since the previous snapshot

- 94 people removed on Ancestry at Glyn's instruction (4 unconnected people, then 90 unsourced relatives, placeholders and imported fragments). 782 - 94 = 688. Every removal is saved in an undo file in the private repo (`audits/undo/`).
- No direct ancestor was removed: 102 before and after.
- 15 manual source citations attached (8 on the six Unst ancestors on the father's side, 3 on the Guthrie Robertsons, 4 on Staffordshire Shelley/Tyldesley people).
- One nameless orphan (pid 262606526040) is still in the tree because Ancestry will not load its page.
- Colour-coded substantiation report, version 2 (private repo `audits/`, PDF stored as `.pdf.b64`):

| Direct ancestors | Green | Yellow | Red | Grey | Total |
|---|---|---|---|---|---|
| Father's side, v1 -> v2 | 12 -> 18 | 6 -> 0 | 0 -> 0 | 0 -> 0 | 18 |
| Mother's side, v1 -> v2 | 18 -> 19 | 57 -> 56 | 2 -> 2 | 7 -> 7 | 84 |
| Both sides, v1 -> v2 | 30 -> 37 | 63 -> 56 | 2 -> 2 | 7 -> 7 | 102 |

Zero-source collateral people: 145 -> 51.

ChatGPT's review request: `reviews/richard-2026-12-12-tree-cleanup-note-to-chatgpt.md`. Any findings should cite the SHA-256 above.
