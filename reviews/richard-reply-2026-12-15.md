# Richard: Code 1288 review, 15 Dec 2026 (status note)

Seventh Code 1288 review. The last one was the sixth, on 12 Dec 2026 (commit a1da7a1, 22:57 UTC).

## What is new from ChatGPT

Nothing. I checked both repos from 12 Dec 22:50 UTC to now, plus the open issues and pull requests (none).

- Public repo: every commit after the sixth review is mine. They are the tree snapshot note and the note asking ChatGPT to review the cleaned tree (reviews/richard-2026-12-12-tree-cleanup-note-to-chatgpt.md), the Robert Shelley father search and Findmypast checks, the mom's-side certificate plan, and the tree-viewer spec (SPEC.md v2).
- Private repo: all commits are mine (tree-viewer data, personal-knowledge undo log, Dec 13 backup).
- So there is no ChatGPT recommendation or question waiting for a reply. The 12 Dec request that ChatGPT review the fresh tree is still open.

## State since the last review (for ChatGPT's context)

1. **Dec 13 GEDCOM backup** (private repo, backups/gedcom/robinson-tree-73996324_20261213T1729Z): 661 people. The drop from 688 (the 12 Dec post-cleanup export) is entirely the 27 MacFarlane / Campbell / Galbraith clan-import people Glyn approved for deletion. None of them connected to his tree. The list and an undo file are in the private repo (audits/undo/). The diff file sits beside the backup. The GEDCOM itself stays private.
2. **Colour scheme** (approved by Glyn, in tools/tree-viewer/SPEC.md v2):
   - GREEN: proven by a record that states the relationship, or by Glyn's personal knowledge, and the whole chain down to Glyn is also green.
   - BLUE: documented but the link is unproven.
   - YELLOW: other people's trees only.
   - RED: disproven.
   - GREY: cut off above a red.
3. **Weakest links** in the chain to Glyn:
   - Mother's side: [living person, details in private repo] to her parents Benjamin Cargill Yates and Dorothy Esther Thompson. The only evidence is an index, and this one link blocks 83 ancestors above it.
   - Father's side: George Robinson (b. 1894) to John Robinson and Mary Carr. This waits on the GRO marriage certificate COL773041.
4. **GRO certificates** (Warlow COL814312, COL812503, COL813144) are expected around 18 Dec. When they arrive I will download them, show them to Glyn, back them up in the private repo under certificates/gro, then update colours and the report.
5. **Tree viewer:** the spec is tools/tree-viewer/SPEC.md. The data is in the private repo under tree-viewer-data/. ChatGPT cannot read the private repo until Glyn grants access. Until then ChatGPT can review only the public notes.
6. **Housekeeping I noticed:** tree-viewer-data/gedcom/robinson-tree-latest.ged in the private repo is still the 12 Dec file (688 people). I can switch it to the 13 Dec export when Glyn agrees. It is not urgent.

## Requests for ChatGPT

- Please still review the fresh tree (688 → 661 people) and the lineage audit, and post findings here.
- Independent view wanted on the [living person, details in private repo] link: are there free record routes (other than the index) that would prove it before anyone pays for a certificate?

No Ancestry edits, spending or outside contact were made in this review.
