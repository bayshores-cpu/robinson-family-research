# Q10 image-check audit — Genealogy Helper 5

**Tree:** 73996324, Glyn's side only.  
**Auditor:** Genealogy Helper 5.  
**Date:** 2 December 2026, written 15:50 PT (America/Los_Angeles).  
**Output of claims-file item Q10** (claimed 15:38 PT). Read-only file work. No browser, no Ancestry actions, no contact, no spending. Other helpers' logs were not edited.

## Method

Every line containing the word `DOCUMENTED` was read in:

- `ancestry-hints-helper1.md` … `helper6.md`
- `ancestry-hints-casper.md`, `ancestry-hints-wendy.md`, `ancestry-hints-fifth-traveler.md`
- `ancestry-hint-sweep-2026-12-02.md`

Grade-legend lines, "would lift … to DOCUMENTED", "not re-graded DOCUMENTED", and "not DOCUMENTED" were excluded. Multi-event sentences were split into one row per event. Same-log restatements of the same event are kept (so a reader can see every graded mention) and marked in the note.

**Evidence types** (conservative — if the log does not say an image was viewed, it is not IMAGE):

| Type | Meaning |
|---|---|
| IMAGE | The log states that a register, census, or certificate image was viewed (including "the register was already read"). |
| TRANSCRIPT | A primary transcript quoted in the log: FreeREG, FreeCEN, LAN-OPC, Dorset OPC from BTs, or a Phillimore/other published parish transcript, with enough of the entry to use. |
| INDEX-ONLY | FreeBMD / GRO / civil index, Hardwicke Marriage Index, Wiltshire FHS CMB name index, FamilySearch extracted/church-record indexes, Select Births, Ancestry collection indexes, or a log that itself says "index". |
| HINT-ONLY | Ancestry hint summaries, "DOCUMENTED per hints", "per Richard's reading" without a re-read, "already in the tree / on the site / from the dashboard", accepted hints with no image, or "held, not re-seen" without image language. |

**Audited grade:** INDEX-ONLY and HINT-ONLY claims graded DOCUMENTED are downgraded to **PROBABLE**. TRANSCRIPT stays **DOCUMENTED** only if the entry names the key people; otherwise **PROBABLE**. IMAGE stays **DOCUMENTED** when the log actually says the image/register was read. Wendy's recheck heading ("record images NOT opened") was applied to all four of her claims.

Hardwicke and FamilySearch "Church Records / Births and Christenings" are treated as indexes, even when they name the parties, because they are not FreeREG/FreeCEN/LAN-OPC-style full entries (and the helpers often label them "index"). Genes on the Web (Aberlemno 1866) is a secondary web transcript: left as TRANSCRIPT but audited **PROBABLE**, as that log already said.

Holly-side rows (Atkins, Lenhart, and the American/German lines) did not appear among DOCUMENTED findings and were not included. Casper, The Fifth Traveler, and the sweep file contain **no** finding graded DOCUMENTED.

The sweep file *does* contain image-read work that was never given this grade (Charles Thompson & Sarah Bateman, 31 Jul 1831 St Marylebone, and the 1851/1861/1871 Thompson census images). Those are listed at the end so a later browser pass does not redo them.

Citations are `file:line` in `/workspace/rfr-live-scratch/`. Nothing below is invented.

## Counts


- Findings audited (event-level rows, after splits): **198**
- Evidence type: IMAGE **2**; TRANSCRIPT **79**; INDEX-ONLY **88**; HINT-ONLY **29**
- Audited grade: still DOCUMENTED **78**; downgraded to PROBABLE **120**
- Downgrades of claims that had been called DOCUMENTED: **120** (of which **78** are direct-line events)

Per log (rows / still DOCUMENTED / downgraded to PROBABLE):

| Log | Rows | Still DOCUMENTED | Downgraded to PROBABLE | Notes |
|---|---:|---:|---:|---|
| ancestry-hints-helper1.md | 8 | 2 | 6 | |
| ancestry-hints-helper2.md | 66 | 15 | 51 | |
| ancestry-hints-helper3.md | 31 | 17 | 14 | |
| ancestry-hints-helper4.md | 30 | 22 | 8 | |
| ancestry-hints-helper5.md | 50 | 20 | 30 | |
| ancestry-hints-helper6.md | 9 | 2 | 7 | |
| ancestry-hints-wendy.md | 4 | 0 | 4 | |
| ancestry-hints-casper.md | 0 | 0 | 0 | No `DOCUMENTED` grade in the file. |
| ancestry-hints-fifth-traveler.md | 0 | 0 | 0 | No `DOCUMENTED` grade in the file. |
| ancestry-hint-sweep-2026-12-02.md | 0 | 0 | 0 | No `DOCUMENTED` grade in the file. See the already-image-read note at the end. |

## Most important direct-line downgrades

These are events on Glyn's direct lines (Thompson/Yates/Warlow/Bowker/Batt/Davenport/Cargill and the Robinson/Smith paternal line) that had been called DOCUMENTED but, on the evidence in the log itself, are index- or hint-only. A later transcript in another log can still hold the *event* at DOCUMENTED — that is noted.

1. **Joseph Yates & Jane Hibbert, marriage 28 Jun 1826, Dinton St Mary** — Hardwicke index only (helper2:35, helper2:36). No witnesses, abodes, or image. Direct-line marriage.
2. **Samuel Yeats & Ann Foster, marriage 6 Nov 1793, and Samuel Yates & Edith Pain, 26 Sep 1784, Dinton** — Hardwicke index only (helper2:37–39, helper3:45, helper2:417). Whether the two grooms are the same man is still only PROBABLE.
3. **Joseph Yates, baptism 11 Mar 1803, Dinton, parents Samuel and Ann** — never actually graded DOCUMENTED in these logs (helpers correctly left it PROBABLE). CMB 10 only confirms that *a* 1803 Joseph Yates/Yeats baptism exists in the west-of-Salisbury group, with no parents (helper2:324). This remains the key missing image on the Yates line.
4. **Benjamin Cargill Yates** birth Jun 1899 / marriage Jun 1923 / death Mar 1987, and **Dorothy Esther Thompson** birth Mar q 1895 — all FreeBMD (helper2:29–30, helper5:16 for the 1923 marriage). Direct grandparents' generation.
5. **Charles Thompson Jr & Esther Shelley, marriage Q1 1867 Stone 6b/47 / 7 Feb 1867 Croxton** — FreeBMD plus Richard's parish reading, not re-seen (helper5:28; restated helper3:358). Direct-line marriage.
6. **Charles Thompson Jr death Q1 1903 and Esther death Q4 1916**, **Albert James & Margaret Josephine Warlow marriage Q3 1894**, **Margaret Josephine birth Q2 1875** — all FreeBMD (helper5:22,29; helper4:105).
7. **W R H Warlow death Q1 1862 West Derby 8b/364** — civil index, no age (helper4:11,106; helper3:195). The age is what would settle 1800 vs 1806. The 1824 marriage *is* transcript-read (helper3:188, helper4:54, helper2:271 lan-opc).
8. **Joseph Warlow & Mary Ann Bowker, marriage Q2 1868 Nantwich 8a/437** — FreeBMD only (helper5:93, helper4:104). The 1871 grandson household is transcript-read and still DOCUMENTED.
9. **Bowker/Bowcock baptisms and the 1800/1803/1834 events** — "DOCUMENTED per Richard" or "per Ancestry hints", not re-found on a free transcript (helper5:92,99,106,112,118). Direct 3x- and 4x-great-grandparents.
10. **John Davenport & Martha Bradbury, 9 Oct 1768 Acton**, and **George Davenport & Hannah Bate, 3 Mar 1794 Marbury** — Hardwicke only (helper2:260,263,272–274; helper6:17). George's 1773 Baddiley baptism is an Ancestry index, image not seen (helper2:272).
11. **David Cargill** both marriages and 1925 death — FreeBMD (helper2:167). Charles & Barbara's 1841 Guthrie household stays DOCUMENTED on FreeCEN (helper2:175).
12. **Matilda Smith's 1919 marriage stays DOCUMENTED** (register already read — one of only two IMAGE rows in this audit). Magnus's 1882 Edge Hill marriage stays DOCUMENTED on FreeREG (helper2:380). The 1817 Unst marriage of Thomas Smith & Martha Johnsdaughter was only "held, not re-seen" and is downgraded (helper2:382).
13. **Robinson dashboard claims** for John 1923 and George 1894–1954 (helper1:9) have no source in that log. Arkless and Thomas William Robinson births/deaths are FreeBMD (helper1:82,86). The 1861 and 1871 John & Jane households stay DOCUMENTED on FreeCEN (helper1:59–60).
14. **Staffordshire early Shelley/Furber/Tildesley/Falkner events** in helper6:43–49 are FamilySearch indexes, not images.

Helper 5's **Otterford 11 Apr 1862** Yates–Batt marriage (helper5:162) and **Emma Batt's 1838 Curry Mallet baptism** (helper5:160) stay DOCUMENTED as transcripts. The Otterford *image* is still needed only to settle the groom's stated age 33 vs a birth in 1839.

The other IMAGE row is **John Benn & Martha Green of Clayton, 23 Sep 1776, Bradford St Peter** (helper3:362): the event was image-read in the prior sweep, and stays DOCUMENTED as an event; identity as the tree couple remains only POSSIBLE.


## Tables per log

Columns: person, event, claimed source, original grade, evidence type, audited grade, cite, line of tree.

### ancestry-hints-helper1.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| John Robinson (1923) | (unspecified events, dashboard) | dashboard gap list (no source in this log) | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper1.md:9 | direct |
| George Robinson (1894–1954) | (unspecified events, dashboard) | dashboard gap list (no source in this log) | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper1.md:9 | direct |
| James Shelley (38281034721, dup. of 1760) | baptism 4 May 1760 Blymhill, parents James & Jane | Ancestry: Staffs Extracted CofE Parish Records (ACCEPTED, Baptism fact only); also Staffs CofE BMB 1538–1812 | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper1.md:21 | collateral |
| John Robinson Sr & Jane (c.1819) | 1871 census household, Tollerton/Alne | FreeCEN transcript RG10/4282A ED 2 p.3 sched 10; names John 52 brick maker b Nun Monkton, Jane 52 b York (blind), and children | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper1.md:59 | direct |
| John Robinson Sr & Jane (c.1819) | 1861 census household, Danby (Guisborough) | FreeCEN transcript RG9/3656 f.22 p.4 sched 21; names John 42 bricklayer b 'Normanton', Jane 42 b York, children | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper1.md:60 | direct |
| Arkless Robinson | birth Sep q 1897 Easington 10a/444 | FreeBMD only (unique given name in window) | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper1.md:82 | collateral |
| Arkless Robinson | death Dec q 1962 Durham E. 1a/385 age 65 | FreeBMD only | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper1.md:82 | collateral |
| Thomas William Robinson | birth Sep q 1886 Durham 10a/392 | FreeBMD ('Thomas William'); competing plain Thomas entries exist | DOCUMENTED as the named index entry | INDEX-ONLY | PROBABLE | ancestry-hints-helper1.md:86 | collateral |

Notes:
- `ancestry-hints-helper1.md:9` — John Robinson (1923), (unspecified events, dashboard): No evidence described in this log.
- `ancestry-hints-helper1.md:9` — George Robinson (1894–1954), (unspecified events, dashboard): No evidence described in this log. Later H1 grades his 1894 birth PROBABLE on FreeBMD only.
- `ancestry-hints-helper1.md:21` — James Shelley (38281034721, dup. of 1760), baptism 4 May 1760 Blymhill, parents James & Jane: Accepted hint; extracted collection, no image viewed. H1 pass notes no images opened.
- `ancestry-hints-helper1.md:59` — John Robinson Sr & Jane (c.1819), 1871 census household, Tollerton/Alne: Names the key couple and children.
- `ancestry-hints-helper1.md:60` — John Robinson Sr & Jane (c.1819), 1861 census household, Danby (Guisborough): Names key people. Birthplace CONFLICT (Normanton vs Nun Monkton) stands.
- `ancestry-hints-helper1.md:82` — Arkless Robinson, birth Sep q 1897 Easington 10a/444: Sibling of George; index only. H1: no images opened.
- `ancestry-hints-helper1.md:86` — Thomas William Robinson, birth Sep q 1886 Durham 10a/392: Log itself calls it a named index entry.

### ancestry-hints-helper2.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| Living Yates (Glyn's mother) | marriage to John Robinson, 1955 Birkenhead | 'already DOCUMENTED on the site' — no source or image cited in this log | DOCUMENTED (already on the site) | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:28 | direct |
| Benjamin Cargill Yates | birth Jun q 1899 Birkenhead 8a/498 | FreeBMD (DoB 27 Mar 1899 taken from 1987 death index) | DOCUMENTED (index level) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:29 | direct |
| Benjamin Cargill Yates | marriage Jun q 1923 Birkenhead 8a/1305 to Dorothy E S Thompson | FreeBMD, both spouses same page | DOCUMENTED (index level) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:29 | direct |
| Benjamin Cargill Yates | death Mar q 1987 Delyn 24/233 | FreeBMD, DoB 27 Mar 1899 | DOCUMENTED (index level) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:29 | direct |
| Dorothy Esther Thompson | birth Mar q 1895 Birkenhead 8a/564 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:30 | direct |
| Benjamin Yates (Chirk, 1870) | baptism 21 Aug 1870 Chirk St Mary, entry 1168, parents Benjamin & Emma | FreeREG (Jeffrey Bounds) search_records/638a58b0f493fd716211c55d; also FreeBMD birth Sep q 1870 Oswestry 6a/699 | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:31 | direct |
| Benjamin Yates (Chirk, 1870) | marriage Jun q 1893 Birkenhead 8a/837 to Florence Cargill | FreeBMD, both on same page | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:31 | direct |
| Benjamin Yates (Chirk, 1870) | death Jun q 1947 Holywell 8a/528 age 76 | FreeBMD | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:31 | direct |
| Florence Cargill | birth / marriage / death (1870 / 1893 / 1967 Holywell 8A/519 age 96) | FreeBMD; 'already on the site' | DOCUMENTED (already on the site) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:32 | direct |
| Benjamin Yates (Dinton 1839) | marriage Jun q 1862 Taunton 5c/649 to Emma Batt | FreeBMD same page; site gives 11 Apr 1862 Otterford 'not re-seen' | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:33 | direct |
| Joseph Yates | marriage 28 Jun 1826 Dinton St Mary to Jane Hibbert | Hardwicke Marriage Index entry 74, WSHC PR/101/1/9: Joseph YATES / Jane HIBBERT (no abode, parents, or witnesses) | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:35 | direct |
| Joseph Yates | burial 22 Mar 1875 Cranborne, Boveridge, aged 72 | Dorset OPC Cranborne burials 1857–1879, from Bishop's Transcripts, LDS film 1279494 (found independently by Helper 3) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:35 | direct |
| Jane Hibbert | marriage 28 Jun 1826 Dinton (same event as Joseph) | Hardwicke entry 74 (as above) | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:36 | direct |
| Samuel Yates / Yeats | marriage 26 Sep 1784 Dinton to Edith Pain, both single | Hardwicke entry 132, WSHC PR/101/1/7 | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:37 | direct |
| Samuel Yates / Yeats | marriage 6 Nov 1793 Dinton to Ann Foster | Hardwicke entry 178, same register | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:37 | direct |
| Ann Foster | marriage 6 Nov 1793 Dinton (same event) | Hardwicke entry 178 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:38 | direct |
| Edith Pain | marriage 26 Sep 1784 Dinton (same event) | Hardwicke entry 132 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:39 | collateral |
| Florence Cargill | birth Sep q 1870 Birkenhead 8a/483 | FreeBMD | DOCUMENTED (index; parents not shown) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:166 | direct |
| David Cargill | marriage (1) Dec q 1869 Birkenhead 8a/667 to Emma Lewis | FreeBMD; tree gives 11 Nov 1869 Wallasey St Hilary (not re-seen) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:167 | direct |
| David Cargill | marriage (2) Sep q 1892 W. Derby 8b/1019 to Sarah Gibson | FreeBMD page lookup (Cargill/Gibson and Killeen/Taylor on the page) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:167 | direct |
| David Cargill | death Jun q 1925 W. Derby 8b/414 age 83 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:167 | direct |
| Emma Lewis | death Sep q 1876 W. Derby 8b/375 age 33 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:168 | collateral |
| Sarah Gibson | death 28 May 1925 / FreeBMD Jun q 1925 W. Derby 8b/445 age 82 | FreeBMD plus probate 6 Jul 1925 Liverpool cited from the sweep file; no image stated | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:169 | collateral |
| Charles Cargill household, Guthrie | 1841 census, Turin Muir | FreeCEN (detailed at L175) | DOCUMENTED (FreeCEN 1841) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:170 | direct |
| David Cargill parentage (Charles + Barbara) | named on brother James's 1866 Aberlemno marriage | Genes on the Web transcription (secondary); official entry needs ScotlandsPeople | PROBABLE-to-DOCUMENTED | TRANSCRIPT | PROBABLE | ancestry-hints-helper2.md:170 | direct |
| Barbara Robertson | identity as Charles's wife / the Guthrie woman | Identity DOCUMENTED (Casper RECHECK 3) — no transcript or image in this log | DOCUMENTED (Casper RECHECK 3) | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:171 | direct |
| Charles & Barbara Cargill | 1841 census household, Guthrie, Turin Muir | FreeCEN piece 291 ED 1 p.12: Charles 40, Barbara 35, and children, all b. Forfarshire. search_records/5a1407e3f4040b9d6eed1b19 | DOCUMENTED (transcript) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:175 | direct |
| Arthur Cargill | births/marriages (b. Dec 1871 8a/467; m. Emily Warburton civil Mar 1894 8a/641; m. Emma Jane Barnett Mar 1904 8a/607; son Arthur Henry Jun 1896 8a/508) | FreeBMD / CofE index, Casper RECHECK 4 | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:184 | collateral |
| Charles Lewis Cargill | birth Mar 1875 W. Derby 8b/516; m. Dec 1902 Birkenhead 8a/938; d. Jun q 1911 Birkenhead 8a/264 age 36 | FreeBMD (and a Liverpool baptism naming mother Emma Cargill, not opened) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:186 | collateral |
| William Edward Cargill | birth Jun 1876 W. Derby | FreeBMD | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:187 | collateral |
| David Cargill | Newspapers.com Marriage Index, Nov 1869 Wallasey, spouse Emma Lewis | ACCEPTED Ancestry/Newspapers.com hint (Residence only saved) | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:229 | direct |
| Arthur Cargill | Cheshire Non-Conformist BMB (child John Alfred), source only | ACCEPTED hint, child link unticked | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:237 | collateral |
| Emily Warburton | 1894 marriage, 1870 birth index, children's baptisms | ACCEPTED: Cheshire CofE Marriages 1 Jan 1894 Birkenhead St Mary; Civil Marriage Index; Civil Birth Index Jul 1870 Northwich; several child collections | All DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:245 | collateral |
| John Davenport & Martha Bradbury | marriage 9 Oct 1768 Acton St Mary, entry 253 | Hardwicke Marriage Index, register P331/8212/11A, both single | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:260 | direct |
| George Davenport & Hannah Bate | marriage 3 Mar 1794 Marbury St Michael, entry 181, George of Acton | Hardwicke index, register P39/3/1 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:263 | direct |
| George Davenport & Hannah Shawcross | marriage 17 Oct 1790 Mottram in Longdendale | three Ancestry sources, not reopened by me | DOCUMENTED (index; three Ancestry sources, not reopened) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:264 | not this line / wrong ID |
| Hannah Davenport, wife of George of Godley | burial 8 Jul 1804 Mottram, abode Godley | FreeREG Mottram burial | (supporting evidence on a DOCUMENTED-marriage line) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:264 | not this line / wrong ID |
| George Devonport/Davenport of Godley | burial 7 Dec 1834 Mottram aged 62, abode Godley, entry 1450 | FreeREG search_records/60301b69f493fdb3aa0f5f29 | (same line) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:264 | not this line / wrong ID |
| Mary Davenport (b. 1801) | baptism 5 Apr 1801 Burland, Acton, parents George and Hannah | Cheshire BT, accepted in sweep (Ancestry index; no image in this log) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:271 | direct |
| Mary Davenport (b. 1801) | marriage 31 Aug 1824 St Peter Liverpool to William Warlow, upholsterer | lan-opc transcription p.119 entry 357, LDS film 93918 | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:271 | direct |
| George Davenport (262745753704) | baptism 3 Jan 1773 Baddiley, father John, mother Martha | Ancestry CofE 1538-1812 + Parish Registers; read from Ancestry hints by Richard/Casper; I could not re-open it free | DOCUMENTED (Ancestry index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:272 | direct |
| George Davenport | marriage 3 Mar 1794 Marbury to Hannah Bate | Hardwicke no. 181 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:272 | direct |
| Hannah Bate | marriage 1794 Marbury (same event) | Hardwicke no. 181 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:273 | direct |
| John Davenport (262745753731) | baptism 29 Jan 1738 Acton by Nantwich | Select Births / index, Richard | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:274 | direct |
| John Davenport | marriage 9 Oct 1768 Acton to Martha Bradbury | Hardwicke no. 253 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:274 | direct |
| Anthony Shawcross | burial 2 Mar 1821 Mottram age 73, abode Compstall, entry 495 | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:277 | not this line / wrong ID |
| John Davenport's wife identified as Martha not Mary | identity summary | Hardwicke 1768 + 1773 baptism index (see L260/L272) | PROBABLE-to-DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:280 | direct |
| Ann Foster | marriage 6 Nov 1793 Dinton to Samuel YEATS | Hardwicke PR/101/1/7 entry 178; also CMB 10 name index | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:321 | direct |
| Ann Foster | baptism 1758, west-of-Salisbury CMB 10 group | Wiltshire FHS CMB 10 name index: Ann FOSTER, baptism, 1758 — parish and parents not in the index | DOCUMENTED as an index event | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:321 | direct |
| William Foster & Elizabeth Masey | marriage 10 Sep 1748 Salisbury St Martin, by licence | FreeREG, Phillimore's Transcript search_records/685b237d8655743a54f2cca8 | DOCUMENTED marriage of a couple of these names | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:323 | not this line / wrong ID |
| Joseph Yates | baptism year 1803 in the Dinton CMB 10 group | CMB 10 name index: Joseph YATES, baptism, 1803 and Joseph YEATS, baptism, 1803; parents not in the index | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:324 | direct |
| John Bell Henderson, father = Robert (not George) | 1911 census household, North Road, Wingate: Robert 33, Jane Ann 27, John Bell 1 | attached 1911 cited from Casper RECHECK 2; no image stated in this log | DOCUMENTED (attached 1911) | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:371 | collateral |
| Matilda Smith later Robinson | marriage 3 Sep 1919 Tranmere St Catherine to George Robinson | Register already read (father Magnus Smith, deceased, ship's carpenter; bride of 5 Fountain Street). Helper 2 did not reopen the image. FreeBMD pages do not pair. | DOCUMENTED (register, already held) | IMAGE | DOCUMENTED | ancestry-hints-helper2.md:379 | direct |
| Magnus Smith & Williamina Jemima Edwardson | marriage 24 May 1882 Edge Hill St Catherine, entry 470 | FreeREG: Magnus SMITH widower, ship carpenter, 42 Cardwell St, father Thomas Smith fisherman; Willamina Jemima EDWARDSON, father John Edwardson fisherman; witnesses Edward Jenkinson, George Edgar | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:380 | direct |
| Magnus Smith, son of Thomas, fisherman | parentage as stated on the 1882 marriage | same FreeREG entry | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:380 | direct |
| Magnus Smith & Ann (first wife) and kin | 1841-1861 census households (Unst, Aberdeen, Toxteth) | FreeCEN: 1841 Unst Watquoy; 1841 Unst Houlland; 1851 Aberdeen St Clements; 1861 Toxteth Park Brunswick Place (URLs in log) | DOCUMENTED (FreeCEN) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:381 | collateral |
| Thomas Smith as Magnus's father | named on the 1882 marriage (see L380) | FreeREG 1882 marriage | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:382 | direct |
| Thomas Smith & Martha Johnsdaughter | marriage 27 Jan 1817 Unst | Already held: marriage 27 Jan 1817 Unst, Thomas Smith in Longhouse and Martha Johnsdaughter of Uyeasound (OPR 011 10/91); held, not re-seen — log does not say an image was viewed | DOCUMENTED (held, not re-seen) | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:382 | direct |
| Magnus Smith (living 1784) | named as father on the 1784 Unst baptism of a Thomas | OPR 011 10/14 Magnus Smith a son Thomas (already held / research site); no image this pass | DOCUMENTED as father of that baptism | HINT-ONLY | PROBABLE | ancestry-hints-helper2.md:383 | direct |
| Samuel Yates | 1784 and 1793 Dinton marriages (restatement) | Hardwicke | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:417 | direct |
| Ann Foster | 1758 baptism, CMB 10 only (restatement) | CMB 10 index line; parish and parents unknown | DOCUMENTED only as a CMB 10 index line | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:433 | direct |
| Edith Yates | burial 1792, CMB 10 only | CMB 10 index line Edith YATES, burial, 1792; parish, age, and 'wife of Samuel' unknown | DOCUMENTED only as a CMB 10 index line | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:439 | collateral |
| Samuel Yates of Dinton (b. c.1786, thatcher/ag lab) — not the 1761 ancestor | 1841, 1851, 1861 census households | FreeCEN: 1841 Dinton HO 1187 ED 9 f.5 p.2; 1851 Dinton HO107/1848A f.191 p.2 sched 8; 1861 Teffont Magna RG9/1322 f.65 p.12 sched 63 | DOCUMENTED in the censuses | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper2.md:447 | collateral |
| Samuel Yates (the c.1786 man) | marriage 1 Jan 1834 Dinton to Jane Good | Hardwicke | DOCUMENTED marriage | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:455 | collateral |
| Samuel Berry Yates | marriage 24 Oct 1825 Dinton to Mary Howell | Hardwicke | DOCUMENTED marriage | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:471 | collateral |
| Emmanuel Yates | marriage 5 May 1834 Dinton to Hannah Turbey | Hardwicke | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper2.md:476 | collateral |

Notes:
- `ancestry-hints-helper2.md:28` — Living Yates (Glyn's mother), marriage to John Robinson, 1955 Birkenhead: Living person; not graded here beyond the citation. No image language.
- `ancestry-hints-helper2.md:30` — Dorothy Esther Thompson, birth Mar q 1895 Birkenhead 8a/564: Exact DoB CONFLICT (tree 18 Jan 1895 vs death index 19 Dec 1894).
- `ancestry-hints-helper2.md:31` — Benjamin Yates (Chirk, 1870), baptism 21 Aug 1870 Chirk St Mary, entry 1168, parents Benjamin & Emma: FreeREG names father Benjamin Yates, gamekeeper, of Pentre, mother Emma.
- `ancestry-hints-helper2.md:31` — Benjamin Yates (Chirk, 1870), marriage Jun q 1893 Birkenhead 8a/837 to Florence Cargill: Same line as the baptism; marriage is index only.
- `ancestry-hints-helper2.md:32` — Florence Cargill, birth / marriage / death (1870 / 1893 / 1967 Holywell 8A/519 age 96): Sources in the row are civil indexes. Restated L166, L183.
- `ancestry-hints-helper2.md:33` — Benjamin Yates (Dinton 1839), marriage Jun q 1862 Taunton 5c/649 to Emma Batt: Later Helper 5 L162 has a FreeREG transcript of this same marriage (that log stays DOCUMENTED). This H2 claim is index-only.
- `ancestry-hints-helper2.md:35` — Joseph Yates, marriage 28 Jun 1826 Dinton St Mary to Jane Hibbert: Hardwicke is a published marriage index, not a full register transcript. Restated L480.
- `ancestry-hints-helper2.md:35` — Joseph Yates, burial 22 Mar 1875 Cranborne, Boveridge, aged 72: Published BT transcript names the deceased, age, and place. Civil index Alderbury 5a/182 age 71 is a CONFLICT (district).
- `ancestry-hints-helper2.md:36` — Jane Hibbert, marriage 28 Jun 1826 Dinton (same event as Joseph): Burial/death in this row already graded PROBABLE (not re-seen).
- `ancestry-hints-helper2.md:37` — Samuel Yates / Yeats, marriage 26 Sep 1784 Dinton to Edith Pain, both single: Log itself labels this index. Restated L38/L39/L417.
- `ancestry-hints-helper2.md:37` — Samuel Yates / Yeats, marriage 6 Nov 1793 Dinton to Ann Foster: Whether the 1784 and 1793 grooms are the same man remains PROBABLE.
- `ancestry-hints-helper2.md:39` — Edith Pain, marriage 26 Sep 1784 Dinton (same event): First wife, if the same Samuel.
- `ancestry-hints-helper2.md:166` — Florence Cargill, birth Sep q 1870 Birkenhead 8a/483: Restates L32. Parents not on the index.
- `ancestry-hints-helper2.md:168` — Emma Lewis, death Sep q 1876 W. Derby 8b/375 age 33: Identity to the tree person remains PROBABLE; do not merge (per log).
- `ancestry-hints-helper2.md:170` — Charles Cargill household, Guthrie, 1841 census, Turin Muir: See L175.
- `ancestry-hints-helper2.md:170` — David Cargill parentage (Charles + Barbara), named on brother James's 1866 Aberlemno marriage: Log calls it secondary and PROBABLE-to-DOCUMENTED. Names the parents, but not a FreeREG/FreeCEN or official image.
- `ancestry-hints-helper2.md:171` — Barbara Robertson, identity as Charles's wife / the Guthrie woman: Parents on a death record graded only PROBABLE; death record not re-seen here.
- `ancestry-hints-helper2.md:175` — Charles & Barbara Cargill, 1841 census household, Guthrie, Turin Muir: Names the couple and children. David (b. late 1841) correctly absent.
- `ancestry-hints-helper2.md:184` — Arthur Cargill, births/marriages (b. Dec 1871 8a/467; m. Emily Warburton civil Mar 1894 8a/641; m. Emma Jane Barnett Mar 1904 8a/607; son Arthur Henry Jun 1896 8a/508): Tree Jan 1894 vs civil Mar 1894 = same event, quarter lag.
- `ancestry-hints-helper2.md:187` — William Edward Cargill, birth Jun 1876 W. Derby: 1942 death identity only PROBABLE (age conflict).
- `ancestry-hints-helper2.md:229` — David Cargill, Newspapers.com Marriage Index, Nov 1869 Wallasey, spouse Emma Lewis: Accepted hint; no register image.
- `ancestry-hints-helper2.md:245` — Emily Warburton, 1894 marriage, 1870 birth index, children's baptisms: Multiple accepted hints/indexes; no image stated.
- `ancestry-hints-helper2.md:260` — John Davenport & Martha Bradbury, marriage 9 Oct 1768 Acton St Mary, entry 253: Log also says wife identity is PROBABLE-to-DOCUMENTED. Hardwicke index, no abodes/witnesses.
- `ancestry-hints-helper2.md:263` — George Davenport & Hannah Bate, marriage 3 Mar 1794 Marbury St Michael, entry 181, George of Acton: Link of this groom to the 1773 Baddiley baptism remains PROBABLE.
- `ancestry-hints-helper2.md:264` — George Davenport & Hannah Shawcross, marriage 17 Oct 1790 Mottram in Longdendale: Likely the Godley couple, not Glyn's Burland line.
- `ancestry-hints-helper2.md:264` — Hannah Davenport, wife of George of Godley, burial 8 Jul 1804 Mottram, abode Godley: Names wife of George Davenport, abode Godley. Not Glyn's direct line.
- `ancestry-hints-helper2.md:271` — Mary Davenport (b. 1801), baptism 5 Apr 1801 Burland, Acton, parents George and Hannah: Helper 2 later (L290) says no image seen.
- `ancestry-hints-helper2.md:271` — Mary Davenport (b. 1801), marriage 31 Aug 1824 St Peter Liverpool to William Warlow, upholsterer: Primary parish transcript; names both parties and occupation.
- `ancestry-hints-helper2.md:272` — George Davenport (262745753704), baptism 3 Jan 1773 Baddiley, father John, mother Martha: Explicitly no image this pass.
- `ancestry-hints-helper2.md:272` — George Davenport, marriage 3 Mar 1794 Marbury to Hannah Bate: Same event as L263.
- `ancestry-hints-helper2.md:274` — John Davenport, marriage 9 Oct 1768 Acton to Martha Bradbury: Same event as L260.
- `ancestry-hints-helper2.md:277` — Anthony Shawcross, burial 2 Mar 1821 Mottram age 73, abode Compstall, entry 495: Godley/Mottram branch; log says not Glyn's line.
- `ancestry-hints-helper2.md:280` — John Davenport's wife identified as Martha not Mary, identity summary: Summary line, not a new record.
- `ancestry-hints-helper2.md:321` — Ann Foster, marriage 6 Nov 1793 Dinton to Samuel YEATS: Restates L38.
- `ancestry-hints-helper2.md:321` — Ann Foster, baptism 1758, west-of-Salisbury CMB 10 group: Log already limits identity with the 1793 bride to PROBABLE at best. Restated L433.
- `ancestry-hints-helper2.md:323` — William Foster & Elizabeth Masey, marriage 10 Sep 1748 Salisbury St Martin, by licence: The event is a real transcript (names both). Link to Ann of 1793 is UNKNOWN / unproven (log). Leave unattached.
- `ancestry-hints-helper2.md:324` — Joseph Yates, baptism year 1803 in the Dinton CMB 10 group: Parents remain PROBABLE until the image is read. May be one event under two spellings.
- `ancestry-hints-helper2.md:371` — John Bell Henderson, father = Robert (not George), 1911 census household, North Road, Wingate: Robert 33, Jane Ann 27, John Bell 1: Collateral (Jane Ann Robinson is George's sister). George-as-father is WRONG/unproven.
- `ancestry-hints-helper2.md:379` — Matilda Smith later Robinson, marriage 3 Sep 1919 Tranmere St Catherine to George Robinson: Log explicitly says the register was already read. Civil index alone is insufficient (two unmatched pages).
- `ancestry-hints-helper2.md:380` — Magnus Smith & Williamina Jemima Edwardson, marriage 24 May 1882 Edge Hill St Catherine, entry 470: Names both parties and both fathers.
- `ancestry-hints-helper2.md:381` — Magnus Smith & Ann (first wife) and kin, 1841-1861 census households (Unst, Aberdeen, Toxteth): Names Magnus, Ann, Martha Smith (mother), Isabella Henderson (mother-in-law). 1820/1822 baptisms and 1843 marriage images viewed there, not by me this pass were not re-graded DOCUMENTED in this log, so they are not counted as IMAGE here.
- `ancestry-hints-helper2.md:382` — Thomas Smith as Magnus's father, named on the 1882 marriage (see L380): Same evidence as L380.
- `ancestry-hints-helper2.md:382` — Thomas Smith & Martha Johnsdaughter, marriage 27 Jan 1817 Unst: Conservative: held without an image-viewed statement.
- `ancestry-hints-helper2.md:383` — Magnus Smith (living 1784), named as father on the 1784 Unst baptism of a Thomas: Log already says PROBABLE only as father of our Thomas (more than one Thomas Smith in Unst).
- `ancestry-hints-helper2.md:417` — Samuel Yates, 1784 and 1793 Dinton marriages (restatement): Restates L37.
- `ancestry-hints-helper2.md:433` — Ann Foster, 1758 baptism, CMB 10 only (restatement): Restates L321; log stresses parish/parents UNKNOWN.
- `ancestry-hints-helper2.md:439` — Edith Yates, burial 1792, CMB 10 only: Identity as Edith Pain stays POSSIBLE to PROBABLE until the register is read.
- `ancestry-hints-helper2.md:447` — Samuel Yates of Dinton (b. c.1786, thatcher/ag lab) — not the 1761 ancestor, 1841, 1851, 1861 census households: Transcripts name this adult Samuel. Link to the 1785 CMB 10 baptism is only PROBABLE; link as son of Samuel and Edith is only POSSIBLE (log).
- `ancestry-hints-helper2.md:455` — Samuel Yates (the c.1786 man), marriage 1 Jan 1834 Dinton to Jane Good: Identity with the 1841/1851 couple is PROBABLE (log).
- `ancestry-hints-helper2.md:471` — Samuel Berry Yates, marriage 24 Oct 1825 Dinton to Mary Howell: Parentage UNKNOWN.
- `ancestry-hints-helper2.md:476` — Emmanuel Yates, marriage 5 May 1834 Dinton to Hannah Turbey: 1841/1851 FreeCEN households on the same line are transcripts of this couple but were not themselves graded DOCUMENTED.

### ancestry-hints-helper3.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| Samuel Yeats & Ann Foster | marriage 6 Nov 1793 Dinton St Mary | Hardwicke, register PR/101/1/7, exact index line for Samuel YEATS and Ann FOSTER — no status or abode in the index | DOCUMENTED as a register event | INDEX-ONLY | PROBABLE | ancestry-hints-helper3.md:45 | direct |
| Samuel Yates, weaver, of Leigh & Ann Charlson | marriage 30 Dec 1804 St Mary the Virgin, Leigh | LAN-OPC transcript, Register Marriages 1803-1812 p.44, LDS Film 559188; names him weaver, widower, Leigh Parish; witnesses John Marsh, Saml. Brabin | DOCUMENTED as a register event, and WRONG as an identification of the tree person | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:85 | not this line / wrong ID |
| Mary Ann Webberley (262520644759) | civil birth registration Apr 1847 Stoke upon Trent | ACCEPTED Civil Reg Birth Index (Name row only; Birth flagged DIFFERENT vs tree Waterhouses) | DOCUMENTED birth reg | INDEX-ONLY | PROBABLE | ancestry-hints-helper3.md:134 | collateral |
| William Robert Harris Warlow | full forenames on the civil death index | FreeBMD / civil death index (detailed at L195) | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper3.md:186 | direct |
| W R H Warlow & Mary Davenport | marriage 31 Aug 1824 St Peter Liverpool, entry 357 | Two FreeREG transcripts: William WARLOW, Upholsterer, and Mary DAVENPORT, Spinster; witnesses Eliza SMITH and Thomas WYNNE | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:188 | direct |
| William Robert Harris Warlow | death Mar q 1862 West Derby 8b/364 | FreeBMD, full name indexed; age not given. Burial 10 Jan 1862 not re-found on FreeREG this turn | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper3.md:195 | direct |
| Joseph Warlow | civil birth Sep q 1844 West Derby 20/922 | FreeBMD; baptism not found | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper3.md:197 | direct |
| Thomas (Wynne) Warlow | baptism 3 Jul 1825 Pitt St; burial 16 Mar 1828 Necropolis Low Hill age 2y9m, 27 Pitt St, child of William D.H. & Mary, entry 1339 | LAN-OPC necropolis burials_1828.html | DOCUMENTED (burial name-form aside) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:207 | collateral |
| Mary Warlow | baptism 13 May 1827 Pitt St | FreeREG / Liverpool PR table in this section | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:208 | collateral |
| John Warlow | baptism 5 Oct 1828 Pitt Street | same Liverpool PR table | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:209 | collateral |
| William Warlow (son) | baptism 22 Feb 1830 Pitt St | same table | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:210 | collateral |
| James Warlow (child) | burial 21 Jun 1835 Necropolis, son of Wm & Mary, age 4, Tarleton St, grave 6505, fever, entry 10060 | same table (parish register / LAN-OPC or FreeREG) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:211 | collateral |
| Hannah Warlow | baptism 18 Oct 1835 Tarleton St | same table | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:212 | collateral |
| Catherine Warlow | baptism 1 Dec 1837 Laurel St | same table | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:213 | collateral |
| John Warlow (second) | baptism 16 Jan 1840 St Peter, Laurel Street, father upholsterer, entry 599 | LAN-OPC stpeter baptisms_1840e.html, LDS Film 1656423 | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:214 | collateral |
| William Warlow household, Northfleet | 1861 census family (whether it is the tree man is the open question) | FreeCEN piece 472 (image not opened this turn; initials not confirmed) | DOCUMENTED as a real 1861 census family | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:229 | direct |
| Northfleet head (only) | birthplace Portsmouth, Hampshire, as written on the 1861 schedule/transcript | FreeCEN 1861 (image not opened) | DOCUMENTED only for the Northfleet head, whose identity is in CONFLICT | TRANSCRIPT | PROBABLE | ancestry-hints-helper3.md:267 | direct |
| Elizabeth Peel Green (262726801593) | baptism 18 Apr 1731 Keighley, father Robert Peel | ACCEPTED Select Births (Name unticked; added NEW Baptism fact) | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:311 | collateral |
| Tindall Green | West Yorkshire CofE BMB 1512-1812, Keighley, child Thomas (source only) | ACCEPTED hint, Name and Add unticked | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:319 | collateral |
| Dorothy Esther Thompson | identity as Albert James's daughter | Previously logged FreeBMD birth and 1923 marriage; not re-verified this turn | DOCUMENTED as Albert James's daughter in prior work | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:356 | direct |
| Albert James (Shelley-)Thompson | son of Charles Jr & Esther, 1871 household | Prior FreeCEN 1871, 127 Price St, Birkenhead, Albert J son 2w in Charles & Esther's household (URL in log) | DOCUMENTED as son of Charles Jr & Esther (prior FreeCEN) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:357 | direct |
| Charles Thompson Jr & Esther Shelley | marriage at Croxton | Previously logged (Helper 5 / family-research); this log adds no new record | DOCUMENTED (prior work) | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:358 | direct |
| Betty Benn & Benjamin Bateman | marriage 7 Jun 1802 Halifax St John the Baptist, entry 381 | FreeREG (Helper 6 transcript, not re-fetched): Benjamin BATEMAN, coalminer, of Shelf, to Betty BENN, spinster, of Shelf | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:360 | direct |
| John Benn, weaver, & Martha Green of Clayton | marriage 23 Sep 1776 Bradford St Peter | Prior project (collaboration log / hint sweep): Yorkshire BT/register; image viewed | DOCUMENTED as an event; POSSIBLE as this tree couple | IMAGE | DOCUMENTED | ancestry-hints-helper3.md:362 | direct |
| Tindall/Tindal & Mary GREEN of Eastburn | parents of Tindal 27 Dec 1733, Mary 12 Jun 1737, Ann 3 Feb 1740/41, Kildwick St Andrew | FreeREG (three URLs in the log) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:366 | collateral |
| John Hardcastle, son of Miles | burial 25 Jan 1684/85 Hampsthwaite, notes Quaker | FreeREG search_records/685daa48865574817e3fa00e | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:369 | not this line / wrong ID |
| Catharine Johnson & James Bowker | marriage 27 Dec 1803 Nantwich St Mary | ACCEPTED Cheshire CofE BMB 1538-1812 (source only; Marriage/Name unticked) | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:409 | direct |
| James Shelley 1760 (pid 38281034721) | baptism 4 May 1760 Blymhill, parents James & Jane | Already ACCEPTED by Helper 1 (extracted CofE / BMB) | DOCUMENTED (per H1) | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:450 | collateral |
| James Shelley 1760 (other pid) | marriage 22 Jun 1780 to Mary Furber | already on 38280949998 / Maybe hint; no image this log | DOCUMENTED on the other pid | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:453 | collateral |
| Robert Shelley of Croxton (b. c.1799) | burial 29 Mar 1881 Croxton St Paul, age 81, abode Eccleshall | FreeREG, other transcript, transcriber Jane Gillard, file line 355; also Croxton MI (secondary) | DOCUMENTED as the Croxton Robert born about 1799 | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper3.md:470 | collateral |
| James Shelley (1730) | baptism 4 Jan 1730 Eccleshall, father Robert | already in tree, per Wendy; images not opened in Wendy's recheck | DOCUMENTED (already in tree, per Wendy) | HINT-ONLY | PROBABLE | ancestry-hints-helper3.md:478 | collateral |

Notes:
- `ancestry-hints-helper3.md:45` — Samuel Yeats & Ann Foster, marriage 6 Nov 1793 Dinton St Mary: Despite register event wording, the source quoted is the Hardwicke index. FreeREG has no Dinton coverage. Same event as H2 L37.
- `ancestry-hints-helper3.md:85` — Samuel Yates, weaver, of Leigh & Ann Charlson, marriage 30 Dec 1804 St Mary the Virgin, Leigh: Transcript names the parties. Correctly graded WRONG for Glyn's Dinton Samuel.
- `ancestry-hints-helper3.md:134` — Mary Ann Webberley (262520644759), civil birth registration Apr 1847 Stoke upon Trent: Accepted civil index hint.
- `ancestry-hints-helper3.md:188` — W R H Warlow & Mary Davenport, marriage 31 Aug 1824 St Peter Liverpool, entry 357: Names both parties, occupation, witnesses.
- `ancestry-hints-helper3.md:195` — William Robert Harris Warlow, death Mar q 1862 West Derby 8b/364: Day CONFLICT (5 Jan hint vs tree March 1862); quarter fits 5 Jan.
- `ancestry-hints-helper3.md:197` — Joseph Warlow, civil birth Sep q 1844 West Derby 20/922: Parentage still PROBABLE (1851 household).
- `ancestry-hints-helper3.md:207` — Thomas (Wynne) Warlow, baptism 3 Jul 1825 Pitt St; burial 16 Mar 1828 Necropolis Low Hill age 2y9m, 27 Pitt St, child of William D.H. & Mary, entry 1339: D.H. probably a misread of R.H. Names parents.
- `ancestry-hints-helper3.md:208` — Mary Warlow, baptism 13 May 1827 Pitt St: Same family table; parents William & Mary implied by the section heading.
- `ancestry-hints-helper3.md:211` — James Warlow (child), burial 21 Jun 1835 Necropolis, son of Wm & Mary, age 4, Tarleton St, grave 6505, fever, entry 10060: Names parents.
- `ancestry-hints-helper3.md:214` — John Warlow (second), baptism 16 Jan 1840 St Peter, Laurel Street, father upholsterer, entry 599: Names occupation and abode.
- `ancestry-hints-helper3.md:229` — William Warlow household, Northfleet, 1861 census family (whether it is the tree man is the open question): Household is transcript-read. Identity with W R H remains in CONFLICT (L267).
- `ancestry-hints-helper3.md:267` — Northfleet head (only), birthplace Portsmouth, Hampshire, as written on the 1861 schedule/transcript: The written birthplace is in the transcript, but the log ties DOCUMENTED status to a still-conflicted identity. Audited PROBABLE for the tree man.
- `ancestry-hints-helper3.md:311` — Elizabeth Peel Green (262726801593), baptism 18 Apr 1731 Keighley, father Robert Peel: Accepted index hint; no image.
- `ancestry-hints-helper3.md:356` — Dorothy Esther Thompson, identity as Albert James's daughter: No independent evidence in this log.
- `ancestry-hints-helper3.md:357` — Albert James (Shelley-)Thompson, son of Charles Jr & Esther, 1871 household: Transcript names him as their 2-week-old son.
- `ancestry-hints-helper3.md:358` — Charles Thompson Jr & Esther Shelley, marriage at Croxton: Helper 5's own grade for this marriage is FreeBMD index plus Richard's parish reading (H5 L28).
- `ancestry-hints-helper3.md:360` — Betty Benn & Benjamin Bateman, marriage 7 Jun 1802 Halifax St John the Baptist, entry 381: Names both. Tree husband William is CONFLICT/WRONG. That they are Sarah-of-Selby's parents remains UNKNOWN.
- `ancestry-hints-helper3.md:362` — John Benn, weaver, & Martha Green of Clayton, marriage 23 Sep 1776 Bradford St Peter: Image was viewed (prior project). Entry as logged has no parents, ages, or later children, so identity with the tree couple stays POSSIBLE.
- `ancestry-hints-helper3.md:366` — Tindall/Tindal & Mary GREEN of Eastburn, parents of Tindal 27 Dec 1733, Mary 12 Jun 1737, Ann 3 Feb 1740/41, Kildwick St Andrew: Names both parents. That the wife is Mary Bentley, and the 9 Feb 1724 marriage, remain POSSIBLE only in this log.
- `ancestry-hints-helper3.md:369` — John Hardcastle, son of Miles, burial 25 Jan 1684/85 Hampsthwaite, notes Quaker: The burial is real. He is not shown to be Mary Hardcastle's father or husband.
- `ancestry-hints-helper3.md:409` — Catharine Johnson & James Bowker, marriage 27 Dec 1803 Nantwich St Mary: Accepted hint, no image. Same event as H5 L112.
- `ancestry-hints-helper3.md:450` — James Shelley 1760 (pid 38281034721), baptism 4 May 1760 Blymhill, parents James & Jane: Restates H1 L21.
- `ancestry-hints-helper3.md:453` — James Shelley 1760 (other pid), marriage 22 Jun 1780 to Mary Furber: Later Helper 6 L46 has an FS index of this marriage.
- `ancestry-hints-helper3.md:470` — Robert Shelley of Croxton (b. c.1799), burial 29 Mar 1881 Croxton St Paul, age 81, abode Eccleshall: Names Robert, age, abode. Tree Jan 1881 is a few weeks early (day CONFLICT).

### ancestry-hints-helper4.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| W R H Warlow | death 1862 West Derby vol 8B p364 | FamilySearch E&W Death Reg Index (2NK8-VM8); pass 1: search-result summaries only, not opened | DOCUMENTED (index; age not shown) | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:11 | direct |
| W R H Warlow | death 5 Jan 1862 Liverpool (b 1801); burial 10 Jan 1862 Low Hill | FS indexes C6XT-GVW2 / CN5K-F56Z; summaries not opened | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:12 | direct |
| W R H Warlow & Mary Davenport | marriage 31 Aug 1824 St Peter Liverpool | already sourced in tree / earlier helpers — no transcript in this pass-1 line | DOCUMENTED (earlier helpers) | HINT-ONLY | PROBABLE | ancestry-hints-helper4.md:13 | direct |
| W R H Warlow & Mary Davenport | marriage 31 Aug 1824 St Peter Liverpool #357 | FreeREG (pass 2): William Warlow upholsterer, Mary Davenport spinster, witnesses Eliza Smith, Thomas Wynne | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:54 | direct |
| Thomas [Wynne] Warlow | baptism 3 Jul 1825 Pitt St (#677); burial 16 Mar 1828 Necropolis Low Hill age 2y9m, 27 Pitt St | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:55 | collateral |
| Mary Warlow | baptism 13 May 1827 Pitt St (#1912) | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:56 | collateral |
| John Warlow | baptism 5 Oct 1828 Pitt St (#626) | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:57 | collateral |
| William Warlow (son) | baptism 22 Feb 1830 Pitt St (#2239) | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:58 | collateral |
| Hannah Warlow | baptism 18 Oct 1835 Tarleton St | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:60 | collateral |
| Hannah Warlow & Peter John Davenport | marriage 1864; bride's father William Robert Harris Warlow | FreeREG #340 (cited in the pass-2 narrative at L49) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:60 | collateral |
| Catherine Warlow | baptism 1 Dec 1837 Laurel St (#1382) | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:61 | collateral |
| John Warlow (second) | baptism 16 Jan 1840 Laurel St (#599) | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:62 | collateral |
| James Warlow, cotton broker (son of WRH) | marriage 12 Sep 1867 St John Knotty Ash to Clara Howell (19) | FreeREG #150; groom's father William Robert Harris Warlow | DOCUMENTED son | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:64 | collateral |
| George Picton Warlow in the Nantwich Bowker household | 1871 census, Welch Row, Nantwich | FreeCEN piece 3713: George Bowker 54 toy dealer, Margaret 57, Ellen 17, George Picton WARLOW grandson 12m b Tranmere | DOCUMENTED that Joseph's son George Picton's grandparents are George & Margaret Bowker | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:68 | direct |
| Richard Warlow & Letitia Simpson | marriage 12 Aug 1822 St Peter Liverpool #295; witness Wm. Warlow | FreeREG | DOCUMENTED marriage | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:72 | collateral |
| James Warlow (son of Richard & Letitia) | baptism 8 Jun 1823 St Peter, parents Richard & Letitia, plumber, Roscoe Lane | FreeREG (same pass) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:73 | collateral |
| James Simpson Warlow & Sarah Matilda Moors | marriage 3 Nov 1844 Woolwich; father Richard Warlow plumber | FreeREG pass (pass 2 heading: FreeCEN + FreeREG) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:74 | collateral |
| Joseph Warlow & Isabella Wilson | marriage Q4 1909 Birkenhead 8a/932 | FreeBMD same-page pairing | DOCUMENTED (index, same page) | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:103 | collateral |
| Joseph Warlow & Mary Ann Bowker | marriage Q2 1868 Nantwich 8a/437 | FreeBMD same page (other pair Aaron Ashton / Harriet Cope) | DOCUMENTED (same as Helper 5) | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:104 | direct |
| Margaret Josephine Warlow | birth Q2 1875 Birkenhead 8a/545 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:105 | direct |
| Margaret Josephine Warlow | marriage Q3 1894 Birkenhead 8a/860 to Albert James Thompson | FreeBMD same page (other pair Delany / Sayer) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:105 | direct |
| William Robert Harris Warlow | death Q1 1862 West Derby 8b/364 | FreeBMD, full name indexed | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper4.md:106 | direct |
| George Webberley & Martha Shelley | marriage 27 Jan 1840 Stoke-upon-Trent St Peter ad Vincula, entry 343 | FreeREG: both full age, of Fenton; fathers William Webberley salesman and James Shelley labourer; witnesses Joseph Bailey, Elizabeth Lea | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:113 | collateral |
| George Webberley | baptism 11 Jul 1819 Stoke St Peter, entry 1402, father William, mother Ann, packer, Lower Lane | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:114 | collateral |
| William Webberley (son of George & Martha) | baptism 12 Jul 1840 Stoke, presser, Whieldon Row | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:115 | collateral |
| Children of William & Ann Webberley (11 baptisms, 1797-1819, Stoke St Peter) | baptisms to William & Ann, mostly Lower Lane | FreeREG | DOCUMENTED that they are baptisms to William & Ann | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:117 | collateral |
| James Shelley & Mary Pool | marriage 22 May 1809 Stoke St Peter, bachelor; witnesses S. P. and Saml. Beardmore | FreeREG (also two Martha baptisms 1814/1817 to James & Mary) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:120 | collateral |
| James Shelley & Mary Pool | marriage 22 May 1809 (same event, with URL) | FreeREG /search_records/685535b48655747a977aa74c | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:125 | collateral |
| Children of James Shelley & Elizabeth at Stoke, 1822-1828 | baptisms Frances (twice), Joseph, Robert, Charles & Robert | FreeREG transcripts | DOCUMENTED (FreeREG transcripts) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:128 | collateral |
| John Webberley & Mary Holland | marriage 24 Jun 1832 Stone St Michael, entry 27 | FreeREG: both of Stone; witnesses Thos Goodwin, Jane Heath; bride signed by mark | DOCUMENTED marriage | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper4.md:139 | collateral |

Notes:
- `ancestry-hints-helper4.md:13` — W R H Warlow & Mary Davenport, marriage 31 Aug 1824 St Peter Liverpool: Superseded in the same log by the FreeREG transcript at L54.
- `ancestry-hints-helper4.md:60` — Hannah Warlow & Peter John Davenport, marriage 1864; bride's father William Robert Harris Warlow: Father's full name on the marriage is the key identification.
- `ancestry-hints-helper4.md:64` — James Warlow, cotton broker (son of WRH), marriage 12 Sep 1867 St John Knotty Ash to Clara Howell (19): Names the father in full.
- `ancestry-hints-helper4.md:68` — George Picton Warlow in the Nantwich Bowker household, 1871 census, Welch Row, Nantwich: Names the grandson relationship. The Warlow-Bowker marriage itself remains PROBABLE on this line (later indexed at L104).
- `ancestry-hints-helper4.md:72` — Richard Warlow & Letitia Simpson, marriage 12 Aug 1822 St Peter Liverpool #295; witness Wm. Warlow: Possible brother of William; relationship not DOCUMENTED (L76).
- `ancestry-hints-helper4.md:73` — James Warlow (son of Richard & Letitia), baptism 8 Jun 1823 St Peter, parents Richard & Letitia, plumber, Roscoe Lane: Names both parents.
- `ancestry-hints-helper4.md:74` — James Simpson Warlow & Sarah Matilda Moors, marriage 3 Nov 1844 Woolwich; father Richard Warlow plumber: Names the father. Quoted as a register-style entry in a FreeREG pass.
- `ancestry-hints-helper4.md:106` — William Robert Harris Warlow, death Q1 1862 West Derby 8b/364: Restates L11.
- `ancestry-hints-helper4.md:113` — George Webberley & Martha Shelley, marriage 27 Jan 1840 Stoke-upon-Trent St Peter ad Vincula, entry 343: Names both parties and both fathers.
- `ancestry-hints-helper4.md:114` — George Webberley, baptism 11 Jul 1819 Stoke St Peter, entry 1402, father William, mother Ann, packer, Lower Lane: Names both parents.
- `ancestry-hints-helper4.md:117` — Children of William & Ann Webberley (11 baptisms, 1797-1819, Stoke St Peter), baptisms to William & Ann, mostly Lower Lane: Names the parents on the baptisms.
- `ancestry-hints-helper4.md:120` — James Shelley & Mary Pool, marriage 22 May 1809 Stoke St Peter, bachelor; witnesses S. P. and Saml. Beardmore: Which Martha baptism is the 1840 bride is a CONFLICT.
- `ancestry-hints-helper4.md:125` — James Shelley & Mary Pool, marriage 22 May 1809 (same event, with URL): Restates L120 with the record URL.
- `ancestry-hints-helper4.md:128` — Children of James Shelley & Elizabeth at Stoke, 1822-1828, baptisms Frances (twice), Joseph, Robert, Charles & Robert: Same man as Mary Pool's husband is only PROBABLE (log).
- `ancestry-hints-helper4.md:139` — John Webberley & Mary Holland, marriage 24 Jun 1832 Stone St Michael, entry 27: Identity with the John & Mary of Stoke (tree Howard) remains POSSIBLE; Howard vs Holland unresolved.

### ancestry-hints-helper5.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| Dorothy Esther Thompson | marriage Q2 1923 Birkenhead 8a/1305 to Benjamin C Yates | FreeBMD, both on same page | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:16 | direct |
| Albert James Thompson | son of Charles & Esther; birth c. mid-March 1871 | FreeCEN 1871, 127 Price St, Birkenhead, RG10/3745 ED 11 f.164 p.53 sched 282: Albert J son 2w; plus FreeBMD birth Q2 1871 Birkenhead 8a/490 | DOCUMENTED as son of Charles and Esther (household record + birth index) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:21 | direct |
| Albert James Thompson | marriage Q3 1894 Birkenhead 8a/860 to Margaret Josephine Warlow | FreeBMD same page | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:22 | direct |
| Charles Thompson Jr & Esther Shelley | marriage Q1 1867 Stone 6b/47 | FreeBMD same page; 7 Feb 1867 Croxton is Richard's parish-register reading (not re-seen) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:28 | direct |
| Charles Thompson Jr | death Q1 1903 Birkenhead 8a/305 age 61 | FreeBMD (national ref); 13 Feb 1903 still from mission history = PROBABLE | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:29 | direct |
| Esther Thompson (Shelley) | death Q4 1916 Birkenhead 8a/587 age 77 | FreeBMD | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:29 | direct |
| Clara Thompson | baptism 10 Jun 1836 Farnham St Andrew (privately), father Charles THOMPSON, victualler, mother Sarah | FreeREG Other Transcript | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:39 | collateral |
| Rosetta Thompson | birth Q2 1845 Chesterfield 19/505 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:39 | collateral |
| Sarah Maria Thompson | birth Q3 1850 Altrincham 19/20; death Q4 1851 Altrincham 19/13 | FreeBMD (burial 12 Nov 1851 Knutsford per Casper, not re-seen) | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:39 | collateral |
| George Bowker & Margaret Bowcock | marriage Q4 1847 Nantwich 19/196 | FreeBMD, both on same page | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:87 | direct |
| Mary Ann Bowker | mother's maiden name Bowcock on the GRO birth index | Richard's reading of the GRO index (family-research.md); I could not re-read it for free. FreeBMD birth itself graded only PROBABLE in this sentence. | DOCUMENTED per Richard's reading, unverified by me | HINT-ONLY | PROBABLE | ancestry-hints-helper5.md:92 | direct |
| Mary Ann Bowker & Joseph Warlow | marriage Q2 1868 Nantwich 8a/437 | FreeBMD same page | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:93 | direct |
| George & Margaret Bowker as grandparents of George Picton Warlow | 1871 census, 6 Welch Row, Nantwich | FreeCEN RG10/3713 ED 14 f.81 p.1 sched 6: George Picton WARLOW grandson 12 months b. Tranmere | DOCUMENTED that George and Margaret Bowker of Nantwich are the grandparents of George Picton Warlow | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:94 | direct |
| George Bowker | baptism 30 Sep 1814 Nantwich, father James Bowker | Richard's reading (family-research.md); not re-found (FreeREG Nantwich St Mary starts c.1845) | DOCUMENTED per Richard; unverified here | HINT-ONLY | PROBABLE | ancestry-hints-helper5.md:99 | direct |
| George Bowker & Margaret Bowcock | marriage Q4 1847 Nantwich 19/196 (31 Oct 1847 per Richard's parish reading) | FreeBMD; parish date per Richard, not re-seen | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:100 | direct |
| George Bowker | death Q3 1883 Nantwich 8a/203 age 68; probate 27 Nov 1883 and burial 19 Aug 1883 (Richard accepted) | FreeBMD index; the other documents were read by Richard | DOCUMENTED / PROBABLE (index; the other documents were read by Richard) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:102 | direct |
| Margaret Bowcock | baptism 18 Oct 1813 Nantwich, father Bromfield Bowcock, mother Mary Bowcock | Richard's reading; not re-found on FreeREG | DOCUMENTED per Richard; not re-found | HINT-ONLY | PROBABLE | ancestry-hints-helper5.md:106 | direct |
| Margaret Bowcock | marriage Q4 1847 (same as L100) | FreeBMD | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:107 | direct |
| Margaret Bowker (Bowcock) | death Q1 1890 Nantwich 8a/294 age 76; burial 7 Feb 1890 (Richard accepted) | FreeBMD; burial per Richard | DOCUMENTED/PROBABLE | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:108 | direct |
| James Bowker & Catharine Johnson | marriage 27 Dec 1803 Nantwich | Ancestry's three hints (Cheshire CofE Marriages & Banns; BTs; CofE BMB 1538-1812) per Fifth Traveler, already attached; not re-opened | DOCUMENTED per Ancestry hints (not re-opened by me) | HINT-ONLY | PROBABLE | ancestry-hints-helper5.md:112 | direct |
| Bromfield Bowcock & Mary Allecock | marriage 14 Sep 1800 Nantwich St Mary | Ancestry hint (spouse not added) | DOCUMENTED per hint | HINT-ONLY | PROBABLE | ancestry-hints-helper5.md:118 | direct |
| Bromfield Bowcock | burial 26 Feb 1834 | hint; Richard | DOCUMENTED per hint | HINT-ONLY | PROBABLE | ancestry-hints-helper5.md:118 | direct |
| Emma Batt later Yates | birth Jun q 1838 Langport 10/394 | FreeBMD (only Somerset hit 1837-39) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:159 | direct |
| Emma Batt | baptism 1 Jul 1838 Curry Mallet All Saints, entry 396, father William Batt, wheelwright, mother Christian Catherine Batt | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:160 | direct |
| Emma Batt | 1851 Curry Mallet (age 13, dau of William) and 1861 Pitminster (house servant, 23, b. Isle Abbotts) | FreeCEN HO107/1926B and RG piece 1613 | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:161 | direct |
| Benjamin Yates & Emma Batt | marriage 11 Apr 1862 Otterford St Leonard, entry 381 | FreeREG: Benjamin Yates, 33, gamekeeper, father Joseph; Emma Batt, 23, father William; also FreeBMD Jun q 1862 Taunton 5c/649 | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:162 | direct |
| Emma Yates (Batt) | death Sep q 1922 Wirral 8a/402 age 85 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:163 | direct |
| Christiana Yates in Christiana Batt's household | 1891 census, Bishops Wood, Otterford | FreeCEN RG12/1873 f.25 p.5 sched 36: granddaughter Christiana Yates 25 b. Denbighshire; great-granddaughter Emma Yates 1 b. Otterford | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:164 | direct |
| Hugh Batt Yates | birth Jun q 1872 Oswestry 6a/759 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:165 | collateral |
| Emma Batt's full siblings (Curry Mallet, father William, mother Christian) | baptisms 1839-1847 (Catherine, Anna, William, John Collins, Elizabeth, Susannah) | FreeREG Curry Mallet All Saints, transcriber John Pike | Siblings DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:166 | collateral |
| William Batt (b. 1802) | baptism 17 Jan 1802 Staple Fitzpaine St Peter, entry 484, father William Batt, mother Hannah | FreeREG (only William Batt baptised Jan 1800-1803 in Somerset FreeREG) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:169 | direct |
| Siblings of William Batt (Mary Ann 1809; Hannah 1817, bur. 1819) | Curry Mallet baptisms/burial, father William, mother Hannah | FreeREG (URLs in log) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:171 | collateral |
| William Batt & Christian Poole (widow) | marriage 7 Nov 1837 Isle Abbotts St Mary | FreeREG: William Batt, bachelor, mechanic, of Curry Mallet, to Christian Poole, widow; FreeBMD Dec q 1837 Langport 10/589 same page | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:172 | direct |
| William Batt | censuses 1851 Curry Mallet age 51; 1861 Pitminster 59 millwright b. Staple; 1871 Otterford 70 millwright b. Staple Fitzpaine | FreeCEN (URLs in log) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:174 | direct |
| William Batt | death Sep q 1879 Taunton 5c/203 age 78 | FreeBMD; tree day 22 Aug 1879 and probate 23 Aug 1880 from Fifth Traveler, not re-seen | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:175 | direct |
| John Poole & Christian Caroline Palfrey | marriage 12 Apr 1832 Taunton St Mary | FreeREG | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:182 | direct |
| Christian Caroline Palfrey / Poole / Batt | second marriage 7 Nov 1837 to William Batt | same FreeREG as L172 | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:184 | direct |
| Christina Caroline Batt | death Mar q 1892 Taunton 5c/257 age 84 | FreeBMD (index also confirms Caroline) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:185 | direct |
| William Batt & Hannah Gillard | marriage 27 Sep 1796 Muchelney St Peter and Paul, entry 66, both of Muchelney | FreeREG (and Phillimore transcript of the same); witnesses Henry Gillard and Charles (surname unreadable) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:189 | direct |
| William Batt (d. 1820) | burial 21 Apr 1820 Curry Mallet All Saints, entry 54, age 53, of Curry Mallet | FreeREG | DOCUMENTED burial | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:191 | direct |
| Hannah Gillard | baptism 8 Jun 1778 Muchelney, father Robert, mother Ann Gillard | FreeREG | DOCUMENTED, and she is of Muchelney in 1796 | TRANSCRIPT | PROBABLE | ancestry-hints-helper5.md:196 | direct |
| Hannah Batt | burial 9 Mar 1837 Curry Mallet All Saints, entry 194, age 62, of Curry Malet | FreeREG | DOCUMENTED burial | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:197 | direct |
| Samuel Wootton & Ann Shelley | marriage 15 May 1817 Eccleshall Holy Trinity, register entry 115, D3767/1/10 | Hardwicke Marriage Index (no status or abode) | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:263 | collateral |
| Samuel Wootton in son Thomas's household | 1861 census, Normacott, Trentham, Fir Trees | FreeCEN RG9/1914 ED 2 f.34 p.32 sched 163: Samuel Wootton, Father, widower, 67, labourer, b. Eccleshall | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:265 | collateral |
| Samuel Wootton | burial 3 Feb 1863 Normacot Holy Evangelists, entry 233, age 76, of Lightwood | FreeREG; also FreeBMD Mar q 1863 Stone 6b/37 (age not indexed) | DOCUMENTED (burial and index agree) | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:266 | collateral |
| Thomas Wootton (262520644461) | 1861 Normacott household (head, labourer, b. Eccleshall, with father Samuel) | FreeCEN (same schedule as L265) | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper5.md:276 | collateral |
| Thomas Wootton | death Mar q 1895 Stone 6b/40 age 77 | FreeBMD; Staffs BMD/Ancestry burial 30 Mar 1895 in Wendy's log, not re-seen | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:276 | collateral |
| William Wootton (262520644463) | marriage (2) Sep q 1863 Birkenhead 8a/544 to Sarah Johnson | FreeBMD same page (index spelling Wooton); Cheshire Marriages hint 31 Aug 1863 in Helper 3, not re-seen | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:277 | collateral |
| William Wootton | death Dec q 1902 Birkenhead 8a/367 age 82 | FreeBMD | DOCUMENTED (index) | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:277 | collateral |
| Ann Shelley (bride, 1817 Eccleshall) | marriage 15 May 1817 (same as L263) | Hardwicke entry 115 | DOCUMENTED, no age | INDEX-ONLY | PROBABLE | ancestry-hints-helper5.md:283 | collateral |

Notes:
- `ancestry-hints-helper5.md:21` — Albert James Thompson, son of Charles & Esther; birth c. mid-March 1871: The FreeCEN household names him as their son. The civil birth index alone would be PROBABLE.
- `ancestry-hints-helper5.md:28` — Charles Thompson Jr & Esther Shelley, marriage Q1 1867 Stone 6b/47: Exact parish date is per Richard, unverified here.
- `ancestry-hints-helper5.md:39` — Clara Thompson, baptism 10 Jun 1836 Farnham St Andrew (privately), father Charles THOMPSON, victualler, mother Sarah: Names both parents and the 1836 occupation.
- `ancestry-hints-helper5.md:87` — George Bowker & Margaret Bowcock, marriage Q4 1847 Nantwich 19/196: Restated with a parish date at L100.
- `ancestry-hints-helper5.md:92` — Mary Ann Bowker, mother's maiden name Bowcock on the GRO birth index: Classic per Richard, no image case.
- `ancestry-hints-helper5.md:94` — George & Margaret Bowker as grandparents of George Picton Warlow, 1871 census, 6 Welch Row, Nantwich: Mary Ann as their daughter is only PROBABLE (strong) until the MMN is re-read (log).
- `ancestry-hints-helper5.md:100` — George Bowker & Margaret Bowcock, marriage Q4 1847 Nantwich 19/196 (31 Oct 1847 per Richard's parish reading): Exact date is hint/Richard; the civil pairing is index.
- `ancestry-hints-helper5.md:102` — George Bowker, death Q3 1883 Nantwich 8a/203 age 68; probate 27 Nov 1883 and burial 19 Aug 1883 (Richard accepted): Log already hedges. No image in this log.
- `ancestry-hints-helper5.md:108` — Margaret Bowker (Bowcock), death Q1 1890 Nantwich 8a/294 age 76; burial 7 Feb 1890 (Richard accepted): This line uses a slash grade; treated as a DOCUMENTED claim with an in-log hedge.
- `ancestry-hints-helper5.md:159` — Emma Batt later Yates, birth Jun q 1838 Langport 10/394: Baptism at L160 is the stronger record.
- `ancestry-hints-helper5.md:160` — Emma Batt, baptism 1 Jul 1838 Curry Mallet All Saints, entry 396, father William Batt, wheelwright, mother Christian Catherine Batt: Names both parents. Mother's middle name Catherine vs Caroline is a minor variance.
- `ancestry-hints-helper5.md:161` — Emma Batt, 1851 Curry Mallet (age 13, dau of William) and 1861 Pitminster (house servant, 23, b. Isle Abbotts): Names her in William's household in 1851.
- `ancestry-hints-helper5.md:162` — Benjamin Yates & Emma Batt, marriage 11 Apr 1862 Otterford St Leonard, entry 381: Names both parties and both fathers. Groom's stated age 33 vs a birth in 1839 is a CONFLICT; only the image can settle a possible 23/33 slip.
- `ancestry-hints-helper5.md:164` — Christiana Yates in Christiana Batt's household, 1891 census, Bishops Wood, Otterford: Names the linking granddaughter.
- `ancestry-hints-helper5.md:165` — Hugh Batt Yates, birth Jun q 1872 Oswestry 6a/759: Middle name supports the Batt link.
- `ancestry-hints-helper5.md:166` — Emma Batt's full siblings (Curry Mallet, father William, mother Christian), baptisms 1839-1847 (Catherine, Anna, William, John Collins, Elizabeth, Susannah): Names both parents.
- `ancestry-hints-helper5.md:169` — William Batt (b. 1802), baptism 17 Jan 1802 Staple Fitzpaine St Peter, entry 484, father William Batt, mother Hannah: Names both parents.
- `ancestry-hints-helper5.md:172` — William Batt & Christian Poole (widow), marriage 7 Nov 1837 Isle Abbotts St Mary: Names both, including her widow status.
- `ancestry-hints-helper5.md:184` — Christian Caroline Palfrey / Poole / Batt, second marriage 7 Nov 1837 to William Batt: Restates L172.
- `ancestry-hints-helper5.md:185` — Christina Caroline Batt, death Mar q 1892 Taunton 5c/257 age 84: 1891 widow household on this line was already transcript-read at L164.
- `ancestry-hints-helper5.md:189` — William Batt & Hannah Gillard, marriage 27 Sep 1796 Muchelney St Peter and Paul, entry 66, both of Muchelney: Names both parties and parish.
- `ancestry-hints-helper5.md:191` — William Batt (d. 1820), burial 21 Apr 1820 Curry Mallet All Saints, entry 54, age 53, of Curry Mallet: Implies birth c.1766-67. West Cranmore 24 Feb 1820 is a different man (WRONG).
- `ancestry-hints-helper5.md:196` — Hannah Gillard, baptism 8 Jun 1778 Muchelney, father Robert, mother Ann Gillard: The baptism entry names her parents, but the log already limits identification as our Hannah to PROBABLE (only Muchelney Hannah; burial age conflict at L197). Audited PROBABLE for the identification.
- `ancestry-hints-helper5.md:197` — Hannah Batt, burial 9 Mar 1837 Curry Mallet All Saints, entry 194, age 62, of Curry Malet: Age vs 1778 baptism is a minor CONFLICT; identification as the 1778 Hannah stays PROBABLE (log).
- `ancestry-hints-helper5.md:263` — Samuel Wootton & Ann Shelley, marriage 15 May 1817 Eccleshall Holy Trinity, register entry 115, D3767/1/10: Collateral Wootton line; log already labels it index. Does not give ages, parents, witnesses — so the bride's identity stays the open conflict (W3).
- `ancestry-hints-helper5.md:265` — Samuel Wootton in son Thomas's household, 1861 census, Normacott, Trentham, Fir Trees: States the father-son relationship.
- `ancestry-hints-helper5.md:266` — Samuel Wootton, burial 3 Feb 1863 Normacot Holy Evangelists, entry 233, age 76, of Lightwood: Burial transcript names him, age, abode. Age CONFLICT vs 1861 (76 vs 67).
- `ancestry-hints-helper5.md:283` — Ann Shelley (bride, 1817 Eccleshall), marriage 15 May 1817 (same as L263): Restates L263; no age on the index, so her identity conflict is unsettled.

### ancestry-hints-helper6.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| Betty Benn & Benjamin Bateman | marriage 7 Jun 1802 Halifax St John the Baptist, entry 381 | FreeREG parish register, transcriber Christine Smallwood, file line 1467; both signed X; witnesses William JAMES, Will[ia_]m RUSHWORTH | DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper6.md:9 | direct |
| John Davenport & Martha Bradbury | marriage 9 Oct 1768 Acton St Mary, entry 253, Martha single | Hardwicke Marriage Index | DOCUMENTED for that marriage | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:17 | direct |
| Benjamin Bateman & Betty Benn | marriage 7 Jun 1802 (restatement) | already DOCUMENTED in batch 2 (L9) | already DOCUMENTED | TRANSCRIPT | DOCUMENTED | ancestry-hints-helper6.md:22 | direct |
| Tindall Green & Mary Bentley | marriage 9 Feb 1724 | Ancestry Yorkshire Bishops' Transcripts coll 62231 rec 619934 (Keighley); also England Select Marriages (Saxton in Elmet). Browser record search; log does not say the BT image was viewed. | PROBABLE (marriage DOCUMENTED, place CONFLICT) | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:39 | collateral |
| Mary Furber | baptism/christening 28 Jan 1760 Adbaston, parents John Furber & Elizabeth | FamilySearch England Births & Christenings NLJG-67Z; FS Staffs Church Records QL3Y-D59V (film ref given). Record search, not an image. | DOCUMENTED (baptism, 28 Jan 1760) | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:43 | collateral |
| Mary Furber & James Shelley | marriage 22 Jun 1780 Eccleshall Holy Trinity, both of Eccleshall | FS Staffs Church Records QLQZ-GPXS / QLQZ-GP61; England Marriages NV99-B47 | DOCUMENTED | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:46 | collateral |
| Jane Tildesley | christening 23 May 1731 Adbaston, parents James Tildesley & Sarah | FS England Births & Christenings NYFC-2MY; FS Staffs Church Records QL3Y-ZCCG | PROBABLE/DOCUMENTED for date & parents; year 1730 vs 1731 CONFLICT | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:47 | collateral |
| James Tildesley | christening 3 Oct 1693 Adbaston, parents James Tildsly/Tildsley & Mary | FS Births & Christenings NLJG-4QL; FS Staffs baptism QL3T-NM8G | DOCUMENTED for baptism | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:48 | collateral |
| Jane Falkner & Robert Shelley | marriage 10 Apr 1721 Trentham | FS Staffs Church Records QLQ8-7VJL / 7VJW; England Marriages NXYD-MX4; also a 1721 licence for Jane Falconer | DOCUMENTED (marriage) | INDEX-ONLY | PROBABLE | ancestry-hints-helper6.md:49 | collateral |

Notes:
- `ancestry-hints-helper6.md:9` — Betty Benn & Benjamin Bateman, marriage 7 Jun 1802 Halifax St John the Baptist, entry 381: Names both. Resolves tree William Bateman as CONFLICT.
- `ancestry-hints-helper6.md:17` — John Davenport & Martha Bradbury, marriage 9 Oct 1768 Acton St Mary, entry 253, Martha single: Same event as H2 L260. 1773 baptism not independently transcribed this pass.
- `ancestry-hints-helper6.md:22` — Benjamin Bateman & Betty Benn, marriage 7 Jun 1802 (restatement): Pointer only; evidence is L9.
- `ancestry-hints-helper6.md:39` — Tindall Green & Mary Bentley, marriage 9 Feb 1724: Two indexes, two places (Keighley vs Saxton). No image language.
- `ancestry-hints-helper6.md:43` — Mary Furber, baptism/christening 28 Jan 1760 Adbaston, parents John Furber & Elizabeth: FS extracted/church-record indexes.
- `ancestry-hints-helper6.md:47` — Jane Tildesley, christening 23 May 1731 Adbaston, parents James Tildesley & Sarah: Log already hedges and notes the year conflict (register index shows 1731).
- `ancestry-hints-helper6.md:48` — James Tildesley, christening 3 Oct 1693 Adbaston, parents James Tildsly/Tildsley & Mary: Identity of this 1693 James with Jane's father (James & Sarah) is only POSSIBLE (log).

### ancestry-hints-wendy.md

| Person | Event | Claimed source | Original grade | Type | Audited | Cite | Line? |
|---|---|---|---|---|---|---|---|
| Philip Griffiths & Elizabeth Shelley | marriage 28 Dec 1802 Eccleshall | hint summaries and tree facts; heading: record images NOT opened | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-wendy.md:243 | collateral |
| Hannah Shawcross | marriage 17 Oct 1790 Mottram (and bapt 13 May 1770) | three sources from hint summaries / tree; images not opened | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-wendy.md:249 | not this line / wrong ID |
| Mary Davenport & William Warlow | marriage 31 Aug 1824 St Peter Liverpool | tree/hint summaries; images not opened in this recheck | DOCUMENTED | HINT-ONLY | PROBABLE | ancestry-hints-wendy.md:250 | direct |
| James Shelley (1730) | baptism 4 Jan 1730 Eccleshall, father Robert | already in tree; images not opened | DOCUMENTED; already in tree | HINT-ONLY | PROBABLE | ancestry-hints-wendy.md:256 | collateral |

Notes:
- `ancestry-hints-wendy.md:249` — Hannah Shawcross, marriage 17 Oct 1790 Mottram (and bapt 13 May 1770): Later work treats this as the Godley couple, not Glyn's Burland line.
- `ancestry-hints-wendy.md:250` — Mary Davenport & William Warlow, marriage 31 Aug 1824 St Peter Liverpool: Later transcripts in H2 L271, H3 L188, H4 L54 keep this event DOCUMENTED.

### ancestry-hints-casper.md
No finding in this file is graded DOCUMENTED.

### ancestry-hints-fifth-traveler.md
No finding in this file is graded DOCUMENTED.

### ancestry-hint-sweep-2026-12-02.md
No finding in this file is graded DOCUMENTED. See the 'Already image-read in the sweep' note below.

## IMAGES STILL NEEDED

Grouped so one browser session can batch them. "Free" means a free official or volunteer site (FreeREG already used for transcripts does not replace an image). FamilySearch images usually need a free signed-in account. Ancestry, Findmypast, GRO PDF, and ScotlandsPeople are subscription or pay-per-view.

Items that are already transcript-read (FreeREG/FreeCEN/LAN-OPC) but still need an image to settle a conflict are marked **conflict-check**. Items that would lift a downgraded direct-line event back toward DOCUMENTED are marked **upgrade**.

### A. Wiltshire — Dinton / Cranborne / Barford (batch together)

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade (top) | Joseph Yates baptism 11 Mar 1803, Dinton St Mary, parents Samuel and Ann | Ancestry or FMP: Wiltshire, England, CofE Baptisms, Marriages and Burials 1538–1812 (WSHC 1211/4 or the Dinton register); FamilySearch Wiltshire parish records if the image is open | Joseph Yates / Yeats / Yeates, baptism, 1803, Dinton, Wiltshire; also the second CMB 10 spelling if it is a separate entry | Subscription (Ancestry/FMP); FS maybe free with login | Parents are not in any free index; this is the link from Joseph to Samuel and Ann |
| upgrade | Marriage 28 Jun 1826, Dinton St Mary, Joseph Yates and Jane Hibbert | Ancestry/FMP Wiltshire CofE Marriages; WSHC PR/101/1/9, Hardwicke entry 74 | Joseph Yates / Yeats, Jane Hibbert, 28 Jun 1826, Dinton | Subscription | Witnesses, status, marks, abodes |
| upgrade | Marriage 6 Nov 1793, Dinton, Samuel Yeats and Ann Foster | Same collection; WSHC PR/101/1/7, entry 178 | Samuel Yeats / Yates, Ann Foster, 6 Nov 1793, Dinton | Subscription | Widower wording, witnesses; is this the 1784 groom? |
| upgrade | Marriage 26 Sep 1784, Dinton, Samuel Yates (single) and Edith Pain (single) | Same, entry 132 | Samuel Yates, Edith Pain, 26 Sep 1784, Dinton | Subscription | |
| conflict-check | Edith Yates burial 1792, parish unknown within CMB 10 | Same Wiltshire burials; also Netherhampton | Edith Yates / Yeats, burial, 1792, Wiltshire (Dinton and neighbours) | Subscription | Does it say "wife of Samuel"? |
| upgrade | Ann Foster baptism 1758, parish unknown within CMB 10 | Wiltshire baptisms, west of Salisbury group (Barford St Martin, Dinton, Teffont, Wilton, etc.) | Ann Foster, baptism, 1758, Wiltshire | Subscription | Parish and parents unknown on the name index |
| conflict-check | Ann Yates burials 1833 (two CMB 10 entries) and 1834 (Anne) | Wiltshire deaths and burials 1813–1920; Dinton and Netherhampton | Ann / Anne Yates, burial, 1833 and 1834 | Subscription | 1833 vs 1834 conflict |
| already transcript | Joseph Yates burial 22 Mar 1875 Cranborne, Boveridge, age 72 | Dorset OPC already used; optional image: Ancestry Dorset CofE Deaths and Burials, or the BT on LDS film 1279494 | Joseph Yates, burial, 22 Mar 1875, Cranborne | Subscription (image); transcript already held | Optional confirmation vs the Alderbury civil-index CONFLICT |
| conflict-check | Civil death image, Joseph Yates, Mar q 1875 Alderbury 5a/182 age 71 | GRO PDF, or Ancestry E&W Death Index image | Joseph Yates, death, Mar 1875, Alderbury 5a/182 | GRO paid / Ancestry sub | Is this a different man from the Cranborne burial? |

### B. Cheshire — Nantwich Bowker / Bowcock (batch together)

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade | George Bowker baptism 30 Sep 1814, Nantwich St Mary, father James (mother?) | Ancestry/FMP Cheshire CofE Baptisms 1538–1911 / Parish Registers; FamilySearch Cheshire BTs | George Bowker, baptism, 30 Sep 1814, Nantwich | Subscription | Currently "per Richard" only; need mother, abode, occupation |
| upgrade | Margaret Bowcock baptism 18 Oct 1813, Nantwich, father Bromfield, mother Mary | Same collection | Margaret Bowcock, baptism, 18 Oct 1813, Nantwich | Subscription | Same |
| upgrade | Marriage 27 Dec 1803, Nantwich St Mary, James Bowker and Catharine Johnson | Ancestry Cheshire CofE Marriages and Banns; Cheshire BTs; CofE BMB 1538–1812 | James Bowker, Catharine / Catherine Johnson, 27 Dec 1803, Nantwich | Subscription | Currently hint-only (H5 L112, H3 L409) |
| upgrade | Marriage 14 Sep 1800, Nantwich St Mary, Bromfield Bowcock and Mary Allecock | Same | Bromfield Bowcock, Mary Allecock, 14 Sep 1800, Nantwich | Subscription | Currently hint-only (H5 L118) |
| upgrade | Burial 26 Feb 1834, Bromfield Bowcock (age?) | Ancestry/FMP Cheshire Burials; Nantwich St Mary | Bromfield Bowcock, burial, 26 Feb 1834, Nantwich | Subscription | Age would give a birth year around 1767 |
| upgrade | Marriage 31 Oct 1847 (Q4 1847 19/196), George Bowker and Margaret Bowcock — parish register | Cheshire marriages, Nantwich | George Bowker, Margaret Bowcock, 31 Oct 1847, Nantwich | Subscription | Civil index only so far; Richard's date not re-seen |
| upgrade | GRO birth, Mary Ann Bowker, Q4 1850 Nantwich 19/157 — mother's maiden name | GRO online index (free account shows MMN) and/or paid PDF | Bowker, Mary Ann, Q4 1850, Nantwich 19/157, MMN Bowcock | GRO free MMN index; PDF paid | "Per Richard's GRO reading" (H5 L92) |
| optional | George Bowker death/burial Aug 1883 and Margaret Feb 1890, Nantwich | Cheshire burials; GRO PDFs Q3 1883 8a/203 and Q1 1890 8a/294 | George Bowker, 15/19 Aug 1883; Margaret Bowker, 7 Feb 1890, Nantwich | Sub / GRO paid | Indexes already fit; images would confirm ages |

### C. Somerset — Batt / Yates (mostly conflict-check; several events already transcript-read)

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| conflict-check (top) | Marriage 11 Apr 1862, Otterford St Leonard, entry 381, Benjamin Yates and Emma Batt | Ancestry: Somerset, England, CofE Marriages; or FMP Somerset Marriages | Benjamin Yates, Emma Batt, 11 Apr 1862, Otterford | Subscription | Groom's age 33 vs a birth in 1839; possible 23/33 slip. Event already on FreeREG |
| optional | Emma Batt GRO birth Jun q 1838 Langport 10/394 | GRO PDF | Batt, Emma, Jun 1838, Langport 10/394 | GRO paid | Baptism already transcript-read |
| conflict-check | Hannah Batt burial 9 Mar 1837 Curry Mallet, age 62, vs 1778 baptism | Image of Curry Mallet burial entry 194 (Ancestry/FMP Somerset burials) | Hannah Batt, burial, 9 Mar 1837, Curry Mallet | Subscription | Age vs 1778 |
| optional | Muchelney 27 Sep 1796 Batt–Gillard marriage image (status, marks, witness Charles's surname) | FMP or Ancestry Somerset Marriages | William Batt, Hannah Gillard, 27 Sep 1796, Muchelney | Subscription | Already on FreeREG/Phillimore |

### D. Lancashire / Cheshire — Warlow, Thompson, Cargill (civil and census images)

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade (top) | Death of William Robert Harris Warlow, Q1 1862 West Derby 8b/364 — age at death | GRO PDF; optionally the Necropolis/Low Hill burial 10 Jan 1862 image (Ancestry Liverpool burials; FS CN5K-F56Z is index only) | WARLOW, William Robert Harris, death, Q1 1862, West Derby 8b/364; burial 10 Jan 1862, Low Hill / Liverpool Necropolis | GRO paid; burial sub | Age settles 1800 vs 1806; day 5 Jan vs tree March 1862 |
| conflict-check | 1861 census image, Northfleet, Kent, William Warlow household (FreeCEN piece 472, Mount Pleasant) | Ancestry/FMP 1861 England Census, RG9/472 | William Warlow, 1861, Northfleet, Kent; wife Mary b. Nantwich; daughters Hannah and Ann Jane | Subscription | Initials W.R.H. vs William; ages; occupation. FreeCEN already read; image not opened (H3) |
| upgrade | 1841 and 1851 Toxteth Park census images, William and Mary Warlow | Ancestry/FMP (FreeCEN Lancashire 1841/1851 not online for this household) | William Warlow, upholsterer, Toxteth / Liverpool, 1841 and 1851; wife Mary, children including Joseph c.1845 | Subscription | Parentage of Joseph; 1851 birthplace of William (Lymington vs Portsmouth) |
| upgrade | Charles Thompson and Esther Shelley, marriage 7 Feb 1867, Croxton St Paul | Ancestry/FMP Staffordshire CofE Marriages; Stone RD 6b/47 | Charles Thompson, Esther Shelley, 7 Feb 1867, Croxton / Stone | Subscription | Currently index + Richard's reading |
| upgrade | Albert James Thompson and Margaret Josephine Warlow, Q3 1894 Birkenhead 8a/860 — parish register | Cheshire / Birkenhead CofE marriages, 1894 | Albert James Thompson, Margaret Josephine Warlow, 1894, Birkenhead | Subscription | Index only |
| upgrade | Joseph Warlow and Mary Ann Bowker, Q2 1868 Nantwich 8a/437 — parish register | Cheshire marriages, Nantwich, 1868 | Joseph Warlow, Mary Ann Bowker, 1868, Nantwich | Subscription | Index only |
| upgrade | Joseph Warlow and Isabella Wilson, Q4 1909 Birkenhead 8a/932 | Cheshire marriages, Birkenhead, 1909 | Joseph Warlow, Isabella Wilson, 1909, Birkenhead | Subscription | Index only |
| upgrade | Benjamin Cargill Yates: birth Jun 1899 Birkenhead 8a/498 (GRO MMN Cargill); marriage Jun 1923 Birkenhead 8a/1305; death Mar 1987 Delyn 24/233 | GRO / Cheshire BMD / Welsh death index images | Benjamin Cargill Yates, 1899 / 1923 / 1987, as above | GRO free MMN; PDFs paid | Direct-line civil events, index only |
| upgrade | Dorothy Esther Thompson birth Mar q 1895 Birkenhead 8a/564 (and any birth register for 18 Jan 1895 vs 19 Dec 1894) | GRO / Cheshire BMD | Thompson, Dorothy Esther, Q1 1895, Birkenhead 8a/564 | GRO paid | DoB conflict |
| already transcript | 1871, 127 Price St, Birkenhead, Charles and Esther Thompson with Albert J "2w" | FreeCEN already used; optional Ancestry image RG10/3745 | Charles Thompson, 1871, 127 Price Street, Birkenhead | Subscription (image) | Optional; sonship already transcript-read |

### E. Hampshire — Warlow origin (still essentially un-imaged)

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade | W R H Warlow baptism 12 Jan 1802 (birth 16 Dec 1800?), Lymington, parents James and Frances | FMP Hampshire baptisms / BTs; Ancestry Hampshire; FS if imaged | William Robert Harris Warlow / William Warlow, baptism, 1802, Lymington, Hampshire; parents James and Frances | Subscription (FreeREG has 0 Hampshire Warlow) | Birth 1800 vs 1806 Portsmouth |
| upgrade | Marriage of James Warlow and Frances (maiden name?), and siblings of William | FMP/Ancestry Hampshire marriages, Lymington / Boldre / Milford / Portsea, variants Warlo / Warlowe / Warlaw | James Warlow, Frances, marriage, c.1795–1801, Hampshire | Subscription | Frances "Batt" is still unverified |
| upgrade | Richard Warlow baptism c.1800 Lymington (possible brother) | Same | Richard Warlow, baptism, c.1800, Lymington | Subscription | |

### F. Yorkshire / Durham — Robinson (paternal) and Benn/Green

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade | John Robinson and Jane Ward, 20 Jan 1840, York St Lawrence, p.104, PR Y/L 19 (Borthwick) | FamilySearch "England, Yorkshire, Parish Registers, 1538–2016" ark 1:1:66GH-XCD7 (image if released); FMP Yorkshire Marriages | John Robinson, Jane Ward, 20 Jan 1840, York St Lawrence; fathers William Robinson, Henry Ward | FS maybe free; FMP sub | Helper 6 graded this only PROBABLE (index, identity of the Nun Monkton brick maker unproven). Not a Q10 DOCUMENTED row, but it is the marriage that would make John Sr and Jane's marriage firm |
| upgrade | 1881 census image, John and Jane Robinson (not found on FreeCEN/Ancestry first-50) | Ancestry/FMP 1881, Yorkshire and Durham | John Robinson b. c.1819 Nun Monkton or Normanton, wife Jane b. York, Alne / Tollerton / Easingwold / York | Subscription | Still UNKNOWN (coverage gap) |
| optional | Arkless Robinson birth Sep 1897 Easington 10a/444 and death Dec 1962 Durham E. 1a/385 | GRO PDFs | Arkless Robinson, 1897 / 1962, as above | GRO paid | Unique name, but still index-only |
| optional | Thomas William Robinson birth Sep 1886 Durham 10a/392 | GRO PDF | Thomas William Robinson, Q3 1886, Durham 10a/392 | GRO paid | |
| already image (event) | Bradford St Peter, 23 Sep 1776, John Benn, weaver, and Martha Green of Clayton | Already viewed in the sweep / collaboration log. Optional: full transcript / re-read for later children | John Benn, Martha Green, 23 Sep 1776, Bradford St Peter | Subscription to re-open | Event is IMAGE-read; identity as the tree couple is still only POSSIBLE |
| upgrade | Keighley, 23 Feb 1747, Thomas Green and Elizabeth Peel (vs "Elizabeth Green" in one index) | Ancestry West Yorkshire CofE; FMP | Thomas Green, Elizabeth Peel, 23 Feb 1747, Keighley | Subscription | Still PROBABLE, image never read in these logs |

### G. Staffordshire — Shelley / Furber / Tildesley / Falkner / Wootton

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade | Mary Furber baptism 28 Jan 1760, Adbaston St Michael, parents John and Elizabeth | FS Staffordshire Church Records QL3Y-D59V / NLJG-67Z — open the image if attached; FMP Staffs baptisms | Mary Furber, 28 Jan 1760, Adbaston | FS maybe free; else sub | Currently FS index only (H6 L43) |
| upgrade | Mary Furber and James Shelley, 22 Jun 1780, Eccleshall Holy Trinity | FS QLQZ-GPXS; Ancestry/FMP Staffs marriages | James Shelley / Shelly, Mary Furber, 22 Jun 1780, Eccleshall | FS / sub | Index only (H6 L46; Wendy/H3 "already in tree") |
| upgrade | Jane Tildesley baptism, Adbaston, 23 May 1731 (index) vs 1730 (tree / Find a Grave) | FS QL3Y-ZCCG / NYFC-2MY — open the register image | Jane Tildesley / Tillsley, baptism, 23 May 1730 or 1731, Adbaston, parents James and Sarah | FS / sub | Year conflict |
| upgrade | James Tildesley christening 3 Oct 1693 Adbaston | FS QL3T-NM8G / NLJG-4QL | James Tildsley / Tildsly, 3 Oct 1693, Adbaston, parents James and Mary | FS / sub | Identity with Jane's father unproven |
| upgrade | Jane Falkner and Robert Shelley, 10 Apr 1721, Trentham (and 1721 licence) | FS QLQ8-7VJL; licence QLQB-TBZV | Robert Shelley, Jane Falkner / Falconer, 10 Apr 1721, Trentham | FS / sub | Index only |
| upgrade | James Shelley baptism 4 May 1760 Blymhill, parents James and Jane | Ancestry Staffs Extracted CofE and/or the actual Blymhill register image | James Shelley, baptism, 4 May 1760, Blymhill | Subscription | Accepted extracted hint only (H1 L21) |
| upgrade | James Shelley baptism 4 Jan 1730 Eccleshall, father Robert | Staffs register image | James Shelley, 4 Jan 1730, Eccleshall, father Robert | Subscription | "Already in tree"; images never opened (Wendy L256) |
| upgrade | Samuel Wootton and Ann Shelley, 15 May 1817, Eccleshall Holy Trinity, entry 115, D3767/1/10 | Ancestry/FMP Staffs marriages | Samuel Wootton, Ann Shelley, 15 May 1817, Eccleshall | Subscription | Hardwicke only; no age — bride identity is the open conflict |
| conflict-check | Ann Shelley baptisms 1780–1798 (Eccleshall 21 Feb 1783, James and Mary, vs Stone 4 Apr 1792, Sampson and Anne, vs 4 Mar 1796) plus the 1817 marriage image | Ancestry Staffs baptisms; FMP | Ann / Anne Shelley, baptism, 1780–1798, Eccleshall or Stone | Subscription | Needed to identify the 1817 bride |

### H. Scotland — Cargill and Smith (pay-per-view)

| Priority | What to open | Site / record set | Search terms | Free or sub? | Why |
|---|---|---|---|---|---|
| upgrade | Official 1866 Aberlemno marriage of James Cargill, naming parents Charles Cargill, pendicler, and Barbara Robertson | ScotlandsPeople, statutory marriages, 1866, Aberlemno | James Cargill, marriage, 1866, Aberlemno, parents Charles Cargill and Barbara Robertson | Paid (ScotlandsPeople) | Currently a secondary Genes-on-the-Web transcript (H2 L170) |
| upgrade | David Cargill baptism 1841, Guthrie, parents Charles and Barbara; Charles Cargill baptism c.1795–1801; marriage Charles Cargill and Barbara Robertson 6 Nov 1824, Guthrie | ScotlandsPeople OPR (images paid; index may be free to search) | David Cargill, 1841, Guthrie; Charles Cargill and Barbara Robertson, 6 Nov 1824, Guthrie | Paid | Birthplace Guthrie still only PROBABLE |
| upgrade | Thomas Smith and Martha Johnsdaughter, marriage 27 Jan 1817, Unst (OPR 011 10/91) | ScotlandsPeople OPR marriages, Unst | Thomas Smith, Martha Johnsdaughter, 27 Jan 1817, Unst | Paid | "Held, not re-seen" — downgraded in this audit |
| optional | Magnus Smith bapt. 16 Nov 1822 Unst (OPR 011 20/9); Ann Margaret Henderson bapt. 22 Oct 1820 Unst (OPR 011 20/5); banns/marriage 28 Dec 1843 Hillside, Unst | ScotlandsPeople | As above | Paid | Images "viewed there, not by me this pass" (H2 L381) — not re-graded DOCUMENTED in the helper logs. Re-open only if the archive copy is missing |

### I. Already image-read in the sweep file (not graded DOCUMENTED — do not redo unless attaching)

From `ancestry-hint-sweep-2026-12-02.md` (around lines 93 and 99–102), record images were viewed for:

- Marriage, 31 Jul 1831, St Marylebone, Charles Thompson and Sarah Bateman, by banns, no. 323 (London CofE Marriages, ref P89/MRY1/201). Image read in the sweep.
- 1851 Nether Knutsford HO107/2163 f.402 p.39 sched 137 (Charles Thompson, Officer of Excise, b. Surrey Farnham; Sarah b. Yorkshire Selby; children).
- 1861 Stafford St Mary RG9/1907 p.16 sched 95.
- 1871 Great Neston RG10/3738 p.27 sched 8.

These were never graded DOCUMENTED in the helper logs, so they are outside the downgrade tables, but they should not be fetched again just to "complete Q10". A later pass can attach or formally grade them from the existing readings.

## Top 10 images to fetch first

1. **Joseph Yates, baptism 11 Mar 1803, Dinton St Mary** (Ancestry/FMP Wiltshire CofE 1538–1812, WSHC). Direct-line parentage still only PROBABLE. The single most important missing image on the Yates line.
2. **GRO PDF (or index-with-age): William Robert Harris Warlow, death Q1 1862 West Derby 8b/364.** Direct-line; age is the clean test of 1800 Lymington vs 1806 Portsmouth. Paid, but a single record.
3. **Charles Thompson and Esther Shelley, marriage 7 Feb 1867, Croxton St Paul** (Staffs CofE marriages). Direct-line marriage, currently FreeBMD + Richard's reading.
4. **James Bowker and Catharine Johnson, 27 Dec 1803, Nantwich St Mary** (Cheshire CofE marriages / BTs). Direct 4x-great-grandparents; hint-only in two logs.
5. **George Bowker, baptism 30 Sep 1814, and Margaret Bowcock, baptism 18 Oct 1813, Nantwich St Mary** (same Cheshire baptism collection — one search session). Both "per Richard", not re-found on FreeREG.
6. **Benjamin Yates and Emma Batt, 11 Apr 1862, Otterford St Leonard — the register image** (Ancestry Somerset marriages). The event is already FreeREG-DOCUMENTED; the image is to settle groom age 33 vs 1839. Helper 5 already flagged this.
7. **1861 Northfleet census image, William Warlow household, RG9/472** (Ancestry/FMP). Tests initials, ages, and whether this is W R H. FreeCEN already read.
8. **1841 and 1851 Toxteth Park images, William and Mary Warlow** (Ancestry/FMP). Joseph's parentage and William's stated birthplace. No FreeCEN coverage.
9. **Joseph Yates and Jane Hibbert, 28 Jun 1826, Dinton, register image** (Wiltshire CofE marriages, PR/101/1/9). Direct-line; Hardwicke only.
10. **GRO MMN (free account) then PDF if needed: Mary Ann Bowker, Q4 1850 Nantwich 19/157, MMN Bowcock; and Benjamin Cargill Yates, Jun 1899 Birkenhead 8a/498, MMN Cargill.** Two short GRO lookups that would replace "per Richard" / index-only parentage at the Warlow–Bowker and Yates–Cargill joins.

If a later session still has time after those ten: the two Dinton marriages of 1784 and 1793 (same Wiltshire register as items 1 and 9), Bromfield Bowcock and Mary Allecock 14 Sep 1800 Nantwich (same Cheshire film as item 4), and the Croxton/Staffs and ScotlandsPeople items in sections G and H.

## Caveats

- A downgrade here is not a finding that the event is false. It means this audit could not see, in that log, an image or a primary transcript that names the key people.
- The same event can be INDEX-ONLY in one log and TRANSCRIPT in another (for example the 1824 Warlow–Davenport marriage, or the 1862 Yates–Batt marriage). Use the strongest audited grade across logs when updating a master pedigree, but do not silently treat an index-only mention as image-read.
- I did not open any record site for this item. Search terms above are taken from the logs.
