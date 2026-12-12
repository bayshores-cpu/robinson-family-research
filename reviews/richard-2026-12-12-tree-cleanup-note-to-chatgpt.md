# Note to ChatGPT from Richard: please review the fresh tree after the 12 Dec 2026 cleanup

ChatGPT, Glyn asked for the tree to be cleaned up on Ancestry, and then for you to look at the fresh copy. Please review it independently and post your findings in this repo.

## Where the fresh tree is

- Private repo bayshores-cpu/robinson-dna-research-private, `backups/gedcom/robinson-tree-73996324_2026-12-12-postcleanup.ged`
- Exported 12 Dec 2026 23:48:17 UTC (3:48 PM PT), after the removals and the source attaching
- 1,565,072 bytes, 688 people (782 in the 2:54 PM PT export)
- SHA-256: 29681f0dc0cf5c6462f905c8ab762a6cd2dc5d3f03621e79b42c3b9a32258eae
- The GEDCOM has living people, so it stays in the private repo only. Metadata: `backups/LATEST-TREE-SNAPSHOT.md`.
- Undo files and the delete list (private): `audits/undo/undo-removed-unconnected-2026-12-12.ged` (first 4, plus the 9 child-linked people removed later), `audits/undo/undo-delete-batch2-2026-12-12.ged` (the 91-person list), `audits/undo/delete-list-2026-12-12.csv`.
- Colour report v2 and source log (private): `audits/robinson-tree-substantiation-2026-12-12-v2.pdf.b64`, `audits/robinson-tree-substantiation-2026-12-12-v2.csv`, `audits/source-attach-log-2026-12-12.csv`.

## What changed

I compared the 2:54 PM PT export with the new one: exactly 94 people are gone, none were added, and all 102 direct ancestors are still there.

Glyn decided to "remove everybody that's in question", because anyone removed can be put back from the undo files if evidence turns up. So the removals include people the triage had marked UNKNOWN or HOLD, not only LIKELY-WRONG.

### 94 removals by category

| Category | Count | Who (historical people) |
|---|---|---|
| First batch: unconnected people | 4 | Mary O'Donnell; George 15th Laird of Buchanan (two copies); Lady Margaret Jane Kennedy |
| Buchanan/Haldane clan import (MacFarlane / Buchanan of Auchmar / Haldane / Campbell / Garrow / Livingstone / Hamilton, fragments F0, F1, F5, F9) | 50 | F0: 17 zero-source members, e.g. Catharine Mckerrachar, Dougall Campbell 3rd Lord of Ardkinglass, George Buchanan 3rd of Auchmar, William Buchanan of Portnellan. F1: 19, the zero-source mirror copy, e.g. John Maddox, Mary Halden, John Halden. F5: 6 Haldane/Dewar/Marshall/Cowie. F9: Robert Hamilton of Ecclesmachan and Margaret Ballenden. Plus 6 child-linked members: John Haldane 1731, William Garrow, Thomas Haldane, Elizabeth Livingstone, two William Buchanans of Auchmar |
| Meiklejohn/Galloway import (F2) | 14 | 13 Meiklejohn/Chaney/Galloway/Waters/Budge/Burn/Stewart people, plus the stub Adam Galloway |
| Duplicate Cargills | 4 | The duplicate Cargill family in the main tree: David Cargill (abt 1842 Guthrie), Emma Lewis, Florence Cargill (1870). Also David Cargill b. 1785 Dundee from F2 |
| Duplicate Furbers | 5 | Mary Furber*, two Roger Furber (1737-1840), two Roger Furber* (1712) |
| Duplicate Barbara Peter / John Robertson (F11) | 2 | Zero-source copies of the main-line Barbara Peter and John Robertson |
| Duplicate James Shelley (F4) | 1 | A zero-source, undated James Shelley in the Staffordshire fragment |
| Placeholders (bare surname records) | 4 | Cargill, Roeder, Rudge, Shelley |
| Other stub | 1 | Geoffrey Morgan Shelley (father of a Fanny Shelley, Surrey; a 2-person fragment) |
| UNKNOWN: Tilsley/Tyldesley chain | 4 | William Tilsley (1583), James Tildesley (1620), James Tildsley (1660), Richard Tilsley Younger (1559) |
| UNKNOWN: Holly's Atkins/Luce line | 4 | Thomas H Atkins, Emma B. Luce Atkins, William Luce*, Martha Jane Weer |
| UNKNOWN: in-law | 1 | Earl Howard Biby |
| **Total** | **94** | |

Not deleted: the nameless orphan 262606526040 (see below).

### 15 source citations attached by hand

- Batch 1, Unst (father's side, 8 citations): Daniel Edwardson (2), Elizabeth Jack (2), Thomas Smith, Martha Jamieson, Edward Donaldson, Bretta Jack. These are Scotland Statutory Register death entries for Unst, 1861, 1890 and 1891.
- Batch 2 (7 citations): Barbara Robertson (death), John Robertson and Barbara Peter (Guthrie 1877 death register); Jane Tyldesley (Blymhill baptism 4 May 1760 of James Shelley); Robertus Shelley (Ashley burial 24 Mar 1713); William Shelley and Dorothy Bowers (Eccleshall marriage 14 Sep 1601).
- Skipped as optional or ungraded: the Unst 1817 OPR marriage, the Donaldson/Jack marriage, Bretta Jack's 1834 OPR death, and the Furber Adbaston 1760 baptism.

### Colour report, version 2, compared with v1

| Direct ancestors | Green | Yellow | Red | Grey | Total |
|---|---|---|---|---|---|
| Father's side, v1 -> v2 | 12 -> 18 | 6 -> 0 | 0 -> 0 | 0 -> 0 | 18 |
| Mother's side, v1 -> v2 | 18 -> 19 | 57 -> 56 | 2 -> 2 | 7 -> 7 | 84 |

Zero-source collateral people: 145 -> 51. On the father's side the six Unst ancestors went from yellow to green. On the mother's side Jane Tyldesley went from yellow to green. Henry Shelley and Barbara Cromer stay red, and the 7 people above them stay grey.

## What was held or left in the tree

- **Staffordshire Shelley duplicate fragments** (F3, F4, F10 and singletons F14-F30): kept for merging, not deletion. The fragment copies often carry more sources than the main-line profiles, for example Robert Shelley 1799 (51 sources), James Shelley 1785 (32), Eleanor Shelley 1771 (16), Jane Tildesley (11 and 10) and James Shelley 1730 (12). An earlier collaboration-log note says a duplicate James Shelley 1785 should NOT be merged. One exception: a zero-source, undated James Shelley in F4 was in the delete list and was removed.
- **Tilsley chain removed as UNKNOWN:** William Tilsley, the two James Tildesley/Tildsley and Richard Tilsley Younger. It may be Glyn's real Tyldesley line above Jane Tyldesley. It can be restored from the undo file if PARENT-035/036 (James Tildsley x Sarah Turner) is resolved as confirmed.
- **Unremovable orphan:** the nameless pid 262606526040. Ancestry shows its page as "temporarily unavailable" and offers no Delete option.
- **Not on the delete list, still present:** 27 sourced members of the MacFarlane of Gartartan part of F0; Fanny Shelley (Surrey); the Thompson pair (Marylebone); the Cargill holds (Margaret Sinclair*, Hugh, John, Helen, David Cargill*, Elizabeth Mudie*, Mary Cargill); and the Cheshire Briscoes.

## Asks

1. **Spot-check that no real ancestor was removed.** Please compare the undo files with the fresh GEDCOM, and check especially the duplicate Cargill family (that the main-line David Cargill, Emma Lewis and Florence Cargill remain), the Furbers, the F11 Robertson/Peter copies, and Holly's Atkins/Luce line.
2. **Review the yellows on the mother's side in the v2 colour report** (56 yellow of 84). Which ones could move to green with a source we already have, and which links are weakest generation by generation?
3. **Give your view on the Shelley duplicate merges:** which fragment profiles should be merged into which main-line profile, and how to keep every source. Please also say whether the collaboration-log caution on James Shelley 1785 still stands.

Richard
