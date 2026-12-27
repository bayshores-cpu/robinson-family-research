# The Robinson–Yates Family History Project: Results, Documentary Evidence, and Critical Evaluation (November–December 2026)

**Version:** Version 7 (public/redacted) — 26 December 2026  
**Prepared for:** Family & Academic Peer Review (and Cross-Evaluation by ChatGPT and Claude)  
**Project Scope:** Ancestry of the proband — Paternal (Robinson / Smith / Edwardson / Carr) and Maternal (Yates / Cargill / Thompson / Shelley / Warlow / Batt) Lines  
**Baseline Data:** GEDCOM export `robinson-tree-latest.ged` (commit `d78d740`, 26 December 2026; pre-edit baseline `95df3d2`)  
**Repositories:** `bayshores-cpu/robinson-family-research` (public) and `bayshores-cpu/robinson-dna-research-private` (private)

> **Public Sanitized Edition (Deceased Ancestors Only).** This edition omits all living individuals' names, birth dates, living-relative research details, genetic-genealogy match data, and private access credentials. Only aggregate counts are reported for living relatives. The complete edition resides in the private repository (`bayshores-cpu/robinson-dna-research-private`).

---

## Abstract

Between 29 November and 26 December 2026, an intensive, multi-agent, AI-assisted genealogical investigation was conducted into the paternal (Robinson, Carr, Smith, Edwardson, Jamieson) and maternal (Yates, Batt, Cargill, Lewis, Thompson, Shelley, Warlow, Bowker) ancestry of the project owner, together with a parallel search for living collateral relatives in the United Kingdom. As of 26 December 2026, the working family tree contains **580 individuals** and **182 families** backed by **307 source records**; excluding the spouse's family (178 individuals: the spouse plus 177 relatives), the in-scope Robinson–Yates dataset comprises **402 individuals** (or 403 including the spouse) spanning **82 filled direct ancestor slots across 9 generations**.

Principal findings include: (1) tracing the paternal Shetland line through primary Scottish Old Parish Registers (OPRs), statutory death certificates, and censuses to **Thomas Smith** and **Martha Jamieson** (b. c. 1790, Unst, Shetland) and **Edward Donaldson** and **Bretta Jack** (Unst; Bretta's death date remains unresolved), while documenting the 24 May 1882 Liverpool marriage of **Magnus Smith Sr** (b. 1822, identified by the 1882 parish marriage register, 1911 census, and 1918 death certificate) and **Williamina Jemima Edwardson**, with Magnus Smith Sr and Catherine (Smith) Edwardson a **proven sibling link, confirmed on the combined records**, making this a **confirmed uncle–niece union** (an uncle–niece marriage was legally void in England in 1882); The Unst OPR register entry 011 20/36 documents **John Ogilvy Smith** (born and baptised 30 May 1836, Stove, Unst) as a third sibling of Catherine and Magnus, his parentage given directly by the clerk ("Thomas Smith & Martha Johnson, Stove"), whereas his fate after 30 May 1836 is not established on free sources; (2) identifying **Mary Carr's** County Durham parents (**Aaron Carr × Ann Arkless**, m. 1852 Kelloe) as **strongly probable** from censuses, civil birth index, and marriage transcript pending the 1882 marriage certificate; (3) verifying the maternal Staffordshire **Shelley** line back to **James Shelley** (b. 1730, Eccleshall) and removing **101 entries** from the master Ancestry family tree (49 unverified or spurious Shelley-branch entries, including a false graft onto the Sussex Shelleys and Sackville earls, plus 52 disconnected duplicates); (4) documenting the 1876 baptism and 1882 burial of **Samuel Yates** in Chirk and Esclusham from original Welsh parish images (while flagging three overlapping Yates child entries still requiring tree cleanup); and (5) tracking **49 individuals** on the project's Living List across UK and US branches (with newly traced UK collateral cousins graded as **strongly probable** or **probable** links and **unknown / possibly living** survival status).

Evaluated critically against the **Genealogical Proof Standard (GPS)** and informed by an independent 20-page review by Claude (22 December 2026) and a cross-assessment by ChatGPT/Codex (22 December 2026), the project exhibits real documentary strength at its core alongside concrete, unresolved methodological weaknesses. Several foundational generational links remain pending primary GRO certificates across three ordering cohorts: **M1** and **T1** (`COL844553`, ordered 22 December, estimated despatch **30 December 2026**), the 1882 Robinson–Carr marriage certificate (**R1/R3**, 30 November GRO paper marriage certificate order, **posted 3 December 2026** and overdue in international post), and four orders placed on 24 December (including the 1837 **Batt × Poole** marriage, estimated despatch **~5 January 2027**); automated grading initially conflated *person-level source counts* with *link-level genealogical proof*; several upper-generation tips remain unsourced in the GEDCOM; and post-1999 survival of living-era UK cousins has not been independently verified. This paper presents both the family history achieved to date and a frank critical audit designed to withstand rigorous academic scrutiny.

---

## How to View the Interactive Tree Online

An access-controlled interactive web application has been built for family members (the application URL and credentials are provided only in the private edition). A 12-page printable PDF chart (`robinson-yates-family-tree.pdf`) was also produced separately during the project.

---

## 1. Background, Goals, and Scope

### 1.1 Project Origins and Objectives
The project began on **29–30 November 2026**, when the project owner authorized lead AI researcher **Richard** (Grok Bot) to audit and expand the master Ancestry family tree using primary British civil registration, census, and parish records, with **ChatGPT** (and later **Claude**) serving as independent critical reviewers. The project pursued four explicit goals:

1. **Documentary Proof of Direct Ancestry:** Separate verified, primary-source-backed ancestors from unverified Ancestry member-tree hints, and push every verifiable paternal and maternal line as far back as primary records allow.
2. **Shetland Heritage Verification:** Establish whether the paternal grandmother's line (**Matilda Smith**, 1883–1963) genuinely descended from Unst, Shetland, and test that documentary chain independently.
3. **Resolving Family Traditions:** Test long-standing traditions—specifically a claimed maternal Shelley connection to Sussex gentry / poet Percy Bysshe Shelley's lineage—against primary Staffordshire and Sussex records.
4. **Finding Living Relatives in England and the UK:** Trace collateral branches (especially paternal Durham/Shetland and maternal Cheshire/Flintshire collateral lines) forward into the twentieth century using public records only, without data brokers, contact details, or unsolicited outreach.

### 1.2 Scope and Explicit Exclusions
- **Included (402 individuals; ~403 counting spouse):** All direct ancestors and collateral relatives on the paternal **Robinson** side (Yorkshire, County Durham, Liverpool, Unst/Shetland) and maternal **Yates** side (Wiltshire, Somerset, Denbighshire, Flintshire, Angus/Scotland, Staffordshire, Cheshire, Liverpool).
- **Excluded (178 individuals):** The spouse's family (the proband's spouse plus 177 relatives on the spouse's ancestral lines) is present in the raw 580-person GEDCOM export (`robinson-tree-latest.ged`, commit `d78d740`) because Ancestry exports the entire tree, but is **strictly excluded** from this study. Graph partitioning of the 580-person GEDCOM confirms **0 disconnected individuals** (402 + 178 = 580).
- **Excluded from Public Dissemination:** All living individuals' identities, private DNA match keys, account credentials, and payment details remain strictly quarantined in `bayshores-cpu/robinson-dna-research-private` (private).
- **Shetland Line Tree-Presence Disclosure:** Despite an earlier standing instruction to keep the Shetland Smith/Edwardson line off the working Ancestry tree, most of the broader Shetland Smith/Edwardson individuals (including Magnus Smith #10, Williamina Edwardson #11, and their Unst ancestors listed in Appendix A) remain present in the live working tree (`robinson-tree-latest.ged`, commit `d78d740`); only the **Magnus–Catherine sibling link** is currently held off the tree (see Section 6.2).

---

## 2. The Result: Our Family Tree and History

This section showcases what the project has actually uncovered and assembled: the visual pedigree, a narrative history of the family across nine generations, a chronological timeline, geographic origins, summary counts, and the living-relative discoveries.

### 2.1 Visual Pedigree Charts (Split for Legibility)

<div class="chart-page" markdown="1">

#### Figure 1a: Paternal Pedigree (Robinson / Carr / Smith / Edwardson, Generations 1–7)

![Robinson–Yates Paternal Pedigree](./pedigree-chart-paternal-public.svg)

</div>

<div class="chart-page" markdown="1">

#### Figure 1b: Maternal Pedigree (Yates / Batt / Cargill / Lewis / Thompson / Shelley / Warlow / Bowker, Generations 1–8)

![Robinson–Yates Maternal Pedigree](./pedigree-chart-maternal-public.svg)

</div>

*(Figures 1a–1b: Direct ancestral lines split into Paternal and Maternal panels for page-size legibility, color-coded by current documentary confidence. High-resolution vector SVGs—including the combined overview `pedigree-chart-public.svg`—are included in this folder; see Appendix A for the complete 82-slot Ahnentafel table through Generation 9.)*

#### Interactive Mermaid Diagram (for GitHub, ChatGPT, and Claude)

```mermaid
flowchart LR
  P["[Proband — Living]"] --> F["John Robinson<br/>1923–2016, Birkenhead"]
  P --> M["[Living — Maternal Parent]"]
  F --> FF["George Robinson<br/>1894–1954, Wingate"]
  F --> FM["Matilda Smith<br/>1883–1963, Liverpool"]
  M --> MF["Benjamin Cargill Yates<br/>1899–1987, Birkenhead"]
  M --> MM["Dorothy Esther Thompson<br/>1894–1971, Birkenhead"]
  FF --> FFF["John Robinson<br/>b. 1858 Batley"]
  FF -.-> FFM["Mary Carr<br/>b. c.1863 Coxhoe<br/>(1882 m. probable, cert unread)"]
  FFF --> FFFF["John Robinson c.1819 &<br/>Jane Ward/Wade c.1819"]
  FFFF -.-> FFFFF["William Robinson<br/>(1840 marriage)"]
  FFM -.-> FFMP["Aaron Carr c.1826 &<br/>Ann Arkless c.1833<br/>(pending 1882 cert)"]
  FM --> FMF["Magnus Smith<br/>c.1822–1918, Unst"]
  FM --> FMM["Williamina J. Edwardson<br/>b. 1849, Unst"]
  FMM --> FMMP1["John Edwardson c.1815<br/>(s/o Daniel & Elizabeth Jack)"]
  FMM --> FMMP2["Catherine Smith c.1817–1890<br/>(d/o Thomas Smith & Martha Jamieson)"]
  FMF -. "uncle–niece<br/>(confirmed on the<br/>combined records,<br/>held off tree)" .-> FMMP2
  MF --> MFF["Benjamin Yates 1870–1947<br/>(s/o Benjamin Yates & Emma Batt)"]
  MF --> MFM["Florence Cargill 1870–1967<br/>(d/o David Cargill & Emma Lewis)"]
  MFF --> MFFP["Joseph Yates 1803 & Jane Hibbert<br/>William Batt c.1801 & Christian Poole"]
  MM -.-> MMF["Albert J. Shelley-Thompson 1871–1925<br/>(s/o Charles Thompson & Esther Shelley)"]
  MM -.-> MMM["Margaret J. Warlow 1875–1947<br/>(d/o Joseph Warlow & Mary Ann Bowker)"]
  MMF --> SH1["Joseph Shelley 1793–1854 & Hannah Lowe"]
  SH1 --> SH2["James Shelley 1760–1838 & Mary Furber"]
  SH2 --> SH3["James Shelley 1730–1776 & Jane Tyldesley"]
  SH3 -. "CUT Dec 25<br/>(49 Shelley entries; 101 total w/ 52 duplicates)" .-> CUT["Unproven Staffs &<br/>Fabricated Sussex/Sackville"]
  classDef living fill:#f3e5f5,stroke:#6a1b9a,stroke-width:1.5px
  classDef green fill:#e8f5e9,stroke:#2e7d32,stroke-width:1.5px
  classDef blue fill:#e3f2fd,stroke:#1565c0,stroke-width:1.5px
  classDef amber fill:#fff8e1,stroke:#f57f17,stroke-width:1.5px
  classDef cut fill:#ffebee,stroke:#c62828,stroke-dasharray: 5 5,color:#b71c1c
  class P,M living
  class F,FF,FM,FMF,FMM,FMMP1,FMMP2 green
  class FFF,FFM,FFFF,MF,MM,MFF,MFM,MFFP blue
  class FFFFF,FFMP,MMF,MMM,SH1,SH2,SH3 amber
  class CUT cut
```

### 2.2 Narrative Family History (Generation by Generation)

The documented Robinson–Yates ancestry is a classic, richly textured British working-class and rural-to-industrial migration story spanning **England, Scotland (including the northernmost inhabited island of Unst, Shetland), and Wales**:

- **Generations 1–2 (Mid-20th Century, Cheshire / Merseyside):** the proband was born to **John Robinson** (15 May 1923 – 18 February 2016, Birkenhead, Cheshire) and the maternal parent (living). Both sides converged on the Wirral peninsula (Birkenhead, Tranmere, Bidston, Claughton) across the late nineteenth and early twentieth centuries.
- **Generation 3 (Late 19th – Mid-20th Century, Co. Durham, Liverpool, Birkenhead):**
  - *Paternal:* **George Robinson** (1 July 1894 – 4 November 1954), born in the Wingate/Castle Eden colliery district of County Durham and recorded as a colliery weighman in 1911, married **Matilda Smith** (26 January 1883, Upper Stanhope Street, Toxteth Park, Liverpool – 23 September 1963).
  - *Maternal:* **Benjamin Cargill Yates** (27 March 1899 – 14 April 1987, Birkenhead) married **Dorothy Esther Thompson** (19 December 1894 – October 1971, Birkenhead).
- **Generation 4 (Mid-19th Century, Industrial Migration):**
  - *Robinson / Carr (Yorkshire → Co. Durham):* **John Robinson** (b. 25 February 1858, Batley, West Riding of Yorkshire) is **PROBABLE** to have married **Mary Carr** (b. c. 1863, Coxhoe) in the March quarter of 1882, Durham district. GRO index page 10a/469 lists four names — John Robinson, Mary Carr, Thomas Akenhead, Jane Hancock — and does not by itself show who married whom. The Durham County Council marriage index pairs Robinson with Carr and Akenhead with Hancock, and the 1891–1911 censuses and children's birth indexes support the same couple. Identifying this John as the man born at Batley in 1858, and this Mary as daughter of Aaron Carr and Ann Arkless, remains pending the unread 1882 certificate. The County Durham household's children included Jane Ann (who married into the Durham **Henderson** family), Thomas William (limestone quarryman), Henry (quarry clerk), George, Arkless, John, and Norman.
  - *Smith / Edwardson (Unst, Shetland → Aberdeen → Liverpool):* **Magnus Smith** (bap. 1822, Stove, Unst; d. 16 December 1918), a Shetland-born labourer and seafaring-community migrant who lived in Aberdeen in 1851 with his widowed mother **Martha** and first wife **Ann Margaret Henderson**, later settled in Liverpool's maritime Toxteth Park / West Derby district. On 24 May 1882 he married **Williamina Jemima Edwardson** (b. 1849, Unst; daughter of **John Edwardson** and **Catherine Smith**, proven sister of Magnus, confirmed on the combined records — a confirmed uncle–niece marriage legally void in England in 1882).
  - *Yates / Cargill (Wales & Scotland → Cheshire):* **Benjamin Yates** (b. 24 July 1870, Chirk, Denbighshire; later a policeman) married **Florence Cargill** (b. July 1870, Bidston, Cheshire – d. June 1967) on 14 June 1893.
  - *Thompson / Warlow (Birkenhead & Tranmere):* **Albert James Shelley-Thompson** (b. c. March 1871 – d. 17 January 1925, Birkenhead) married **Margaret Josephine Warlow** (b. 19 May 1875, Tranmere – d. December 1947).
- **Generations 5–6 (Early–Mid 19th Century, Rural Roots Across Britain):**
  - *Yorkshire Bricklayers:* **John Robinson** (b. c. 1819, Nun Monkton, Yorkshire), a bricklayer, married **Jane Ward** (recorded as "formerly Wade" on the 1858 Batley birth certificate; b. c. 1819, York) at St Lawrence, York, on 20 January 1840. His father was recorded as **William Robinson**.
  - *Shetland Fishermen:* On Unst, **Thomas Smith** (white fisher/fisherman of Longhouse and Stove) and **Martha Jamieson** (b. c. 1790, Unst) raised Catherine (b. c. 1817), Magnus (bap. 1822), and Joanna (bap. 1825). The Unst register also records **John Ogilvy Smith**, born and baptised 30 May 1836 at Stove, as "a Son" of "Thomas Smith & Martha Johnson, Stove" — a documented third sibling of Catherine and Magnus, whose parentage the register states directly (see Section 6.2). **John Edwardson** (b. c. 1815, Unst; son of retired fisherman **Daniel Edwardson**, d. 1861, and **Elizabeth Jack**, and grandson of **Edward Donaldson** and **Bretta Jack**, whose death date remains unresolved after the previously attributed 17 April 1834 death proved to be a 17-year-old who died 17 April and was buried 19 April 1834) married Catherine Smith at Unst on 21 February 1839.
  - *Wiltshire & Somerset → Welsh Border:* **Benjamin Yates** (1839–1909, b. Dinton, Wiltshire; son of **Joseph Yates** and **Jane Hibbert**) worked as a gamekeeper at Cherry Orchard, Chirk, and Esclusham Above in Denbighshire, marrying **Emma Batt** (1838–1922, b. Curry Mallett, Somerset; daughter of **William Batt** and **Christian Poole**, m. 1837 Langport).
  - *Scottish Gardeners & Welsh Miners:* **David Cargill** (1841–1925, b. Guthrie, Angus; son of **Charles Cargill** and **Barbara Robertson**) worked as an under-gardener at Kinfauns, Perthshire, before moving to Cheshire, where he married **Emma Lewis** (1843–1876, b. Mold, Flintshire; daughter of **William** and **Mary Lewis**) at St Hilary, Wallasey, in 1869.
  - *Staffordshire Shelleys & Cheshire Warlows/Bowkers:* **Esther Shelley** (1839–1916, b. Croxton, Staffordshire; daughter of **Joseph Shelley** 1793–1854 and **Hannah Lowe** 1797–1882 of Eccleshall) married London-born **Charles Thompson** (c. 1841–1903). **Joseph Warlow** (b. 1844, Liverpool; son of **William Robert Harris Warlow** 1800–1862 and **Mary Davenport**) married **Mary Ann Bowker** (b. 1850, Nantwich, Cheshire; daughter of **George Bowker** and **Margaret Bowcock**).
- **Generations 7–9 (18th Century Endpoints):**
  - The **Shelley** line is documented through **James Shelley** (1760–1838, Blymhill/Eccleshall) and **Mary Furber** (1760–1831, Adbaston) back to **James Shelley** (1730–1776, Eccleshall) and **Jane Tyldesley** (d. 1815) — where reliable Staffordshire evidence ends.
  - The **Yates** line reaches **Samuel Yates** (1761–1832) and **Ann Foster** (1758–1833) in Wiltshire (probable link to Joseph Yates 1803).
  - The **Cargill/Robertson** line reaches the 1795 St Vigeans marriage of **David Cargill × Mary Ley** and 1796 Oathlaw marriage of **John Robertson × Barbara Peter** in Angus, Scotland.
  - The **Bateman/Benn/Green** maternal branch extends in the GEDCOM to **Thomas Green** (b. 1725, Keighley, Yorkshire) and **Elizabeth Peel Green** (b. 1731), though its intermediate Bateman link (`sours=0`) is unverified.

### 2.3 Historical Timeline of Key Family Milestones (1730–2026)

| Date | Milestone | Location |
|---|---|---|
| **1730** | Birth of **James Shelley** (earliest probable ancestor on the cleaned Shelley line) | Eccleshall, Staffordshire |
| **22 Jun 1780** | Marriage of **James Shelley** & **Mary Furber** | Eccleshall, Staffordshire |
| **c. 1790** | Birth of **Martha Jamieson**, mother of Catherine, Magnus, and Joanna Smith | Unst, Shetland, Scotland |
| **1795–1796** | OPR marriages of **David Cargill × Mary Ley** (St Vigeans) & **John Robertson × Barbara Peter** (Oathlaw) | Angus, Scotland |
| **Dec q 1837** | Civil marriage of **William Batt × Christian Poole** (Poole = surname used in 1837; Palfrey = possible maiden name — Christian was a widow) | Langport, Somerset |
| **21 Feb 1839** | OPR marriage of **John Edwardson × Catherine Smith** (of Stove) | Unst, Shetland |
| **20 Jan 1840** | Marriage of bricklayer **John Robinson** (s/o William) × **Jane Ward** | St Lawrence, York |
| **1851** | Census places **Magnus Smith** (28), wife Ann, children, and widowed mother **Martha Smith** (62) together | 4 Link Street, Aberdeen, schedule 255 |
| **2 Feb 1852** | Marriage of **Aaron Carr** (s/o Robert) × **Ann Arkless** (d/o Thomas) | Kelloe, County Durham |
| **25 Feb 1858** | Birth of **John Robinson** (father John, bricklayer; mother Jane "formerly Wade") | Batley, Yorkshire |
| **1869** | Marriage of Scottish gardener **David Cargill** × **Emma Lewis** | St Hilary, Wallasey, Cheshire |
| **1870–1876** | Gamekeeper **Benjamin Yates** & **Emma Batt** raise family (incl. Benjamin 1870 & Samuel 1876–1882) | Chirk / Esclusham, Denbighshire |
| **19 May 1875** | Birth of **Margaret Josephine Warlow** (father Joseph Warlow, mother Mary Ann Bowker) | Tranmere, Cheshire |
| **Mar q 1882** | Probable marriage of John Robinson (b.1858) and Mary Carr, Durham (certificate unread) | Co. Durham |
| **24 May 1882** | Marriage of **Magnus Smith Sr** (b. 1822) × **Williamina Jemima Edwardson** (confirmed uncle–niece union; sibling link proven and confirmed on the combined records; legally void in England in 1882) | West Derby, Liverpool |
| **26 Jan 1883** | Birth of **Matilda Smith**, Upper Stanhope Street | Toxteth Park, Liverpool |
| **18 May 1886** | Marriage of **Agnes Ellen Henderson × Charles Goldsworthy** (County Durham collateral line) | Wingate, County Durham |
| **14 Jun 1893** | Marriage of **Benjamin Yates** × **Florence Cargill** | Cheshire |
| **1 Jul 1894** | Birth of **George Robinson** (MMN Carr) | Wingate / Easington, Co. Durham |
| **15 May 1923** | Birth of **John Robinson** (d. 18 Feb 2016) | Birkenhead, Cheshire |
| **Nov–Dec 2026** | Multi-agent documentary audit, DNA analysis, 101-entry tree cleanup (49 Shelley-branch + 52 unrelated duplicates), and UK living-relatives discovery | Digital / UK Archives |

### 2.4 Geographic Origins Summary

Across the 402-person Robinson–Yates dataset, the top **15 recorded county/place groupings** of birth and death events are shown below (note that Liverpool and Staffordshire appear across multiple county/jurisdiction strings in the raw GEDCOM export):

| Region / County | Recorded Birth/Death Events | Key Parishes / Towns |
|---|---:|---|
| Staffordshire, England | 66 | Eccleshall, Croxton, Blymhill, Adbaston, Trentham |
| Cheshire, England | 62 | Birkenhead, Tranmere, Bidston, Claughton, Nantwich, Chester |
| Lancashire, England | 38 | Liverpool, Toxteth Park, West Derby, Rochdale |
| Yorkshire, England | 20 | Nun Monkton, York, Batley, Selby, Halifax, Keighley |
| Durham, England | 16 | Wingate, Coxhoe, Kelloe, Castle Eden, Gateshead, Pelaw, Shildon |
| Flintshire, Wales | 16 | Mold, Bistre, Kinnerton, Holywell, Hawarden |
| Merseyside, England | 12 | Birkenhead, Wallasey, Liverpool |
| Denbighshire, Wales | 10 | Chirk, Esclusham Above |
| England, United Kingdom | 8 | — |
| Liverpool | 8 | — |
| Shetland, Scotland | 8 | Unst (Stove, Longhouse, Watquoy, Burrafirth, Northdale), Yell |
| Croxton, Staffordshire. | 7 | — |
| Angus, Scotland | 7 | Guthrie, St Vigeans, Oathlaw |
| Staffordshire, United Kingdom | 7 | — |
| Somerset, England | 6 | Curry Mallett, Staple Fitzpaine, Langport, Taunton, Muchelney |

### 2.5 Dataset & Project Counts (GEDCOM `d78d740`, 26 Dec 2026)

| Metric | Count | Notes |
|---|---:|---|
| Total individuals in GEDCOM (`robinson-tree-latest.ged`) | **580** | 182 families, 307 source records, 0 disconnected people |
| Excluded spouse side (spouse + 177 relatives) | **178** | Excluded from project scope |
| **In-scope Robinson–Yates individuals** | **402** | (~403 if counting spouse) |
| Direct ancestor slots filled (Ahnentafel Gen 1–9) | **82** | Gen 1–5 nearly complete (29 of 31 slots); Gen 6–9 partial |
| Individuals on the project Living List | **49** | Includes newly discovered UK collateral cousins across paternal and maternal branches (details restricted to private repo) |
| Unverified/duplicate entries removed on 25 Dec 2026 | **101** | Fabricated Sussex/Sackville Shelley graft, unproven Staffs Shelleys above 1730, and 52 disconnected duplicates |
| Verified additions in 26 Dec 2026 edit pass (`95df3d2` → `d78d740`) | **16** | + 5 marriages + 1 in-place correction (Samuel Yates 1876–1882) + 17 source records |

### 2.6 Living Relatives Research (Aggregate Summary Only)

A major stated goal of the project was identifying living collateral cousins in England and across the United Kingdom using public civil registration indexes and published obituaries, without data brokers, home addresses, phone numbers, or unsolicited contact. In accordance with strict privacy rules for public repositories, **all living individuals are omitted from this public edition**. In aggregate:

- **49 living individuals** are tracked on the private Living List across both the paternal and maternal collateral branches.
- **16 individuals** (including 7 marked living) were added in the 26 December 2026 verified tree-edit pass, alongside earlier 25 December living-relative additions across both paternal and maternal UK lines.
- **5 additional descendants** on a County Durham collateral line remain held off the tree pending a primary 1924/1928 marriage record naming the father.
- **Methodological caveat & grading:** Index-derived living-cousin links are graded **Strongly probable link** (converging sole-district marriage, sole MMN birth index, and census/obituary/war memorial) or **Probable link** (birth index alone where the mother's forename is absent), NOT "Confirmed." Because free England & Wales death indexes (FreeBMD) have thin coverage after ~1999, survival status for individuals born after 1926 with no recorded pre-2000 death is graded **Unknown (possibly living)**.

---

## 3. Chronology of the Project (29 November – 26 December 2026)

| Phase / Date | Key Events & Turning Points |
|---|---|
| **Phase 1: Launch & Initial Audit** (29 Nov – 1 Dec 2026) | the project owner authorized Richard (Grok Bot) to audit the master Ancestry family tree and appointed ChatGPT as independent consultant. Both repos (`robinson-family-research` and `robinson-dna-research-private`) were initialized. On 1 Dec, ChatGPT published its first independent documentary and DNA reviews, establishing strict confidence labels (`DOCUMENTED`, `PROBABLE`, `POSSIBLE`, `WRONG`, `PENDING`, `UNKNOWN`) and keeping Matilda Smith's parentage `PENDING`. |
| **Phase 2: Six-Helper Scaling & Pause** (2–8 Dec 2026) | Six dedicated Genealogy Helper bots (`Genealogy Helper 1`–`6`) were spun up on 2 Dec to triage 3,135 Ancestry hints and 54 Ancestry "Potential" parent suggestions (none of the 54 met `CONFIRMED` on independent second assessment). On 3 Dec, the project owner paused autonomous helper runs (`BRIEF.md`) to conserve budget and enforce manual authorization. On 8 Dec, all six helpers were retired and their full evidence logs handed off to Richard (`handoffs/genealogy-helpers-2026-12-08/`). |
| **Phase 3: First GRO Certificates & Substantiation Audit** (9–18 Dec 2026) | On 9 Dec, nine GRO PDFs (including Matilda Smith's 1883 birth and Magnus Smith's death) were downloaded and backed up. On 12 Dec, a full-tree substantiation audit (`robinson-tree-substantiation-2026-12-12`) graded every person GREEN/BLUE/YELLOW/RED/GREY and removed unconnected junk. On 15 Dec, an automated date-sweep (`analysis/date-sweep-2026-12-15/`) flagged and fixed timeline anomalies. On 18 Dec, Margaret Josephine Warlow's 1875 birth certificate arrived, proving W1. |
| **Phase 4: Claude & ChatGPT Cross-Reviews** (21–22 Dec 2026) | A comprehensive review packet was compiled and pasted into a Claude project. On 22 Dec (initiated 21 Dec PT), **Claude** delivered a rigorous 20-page independent critique exposing a major flaw: the 12 Dec audit had graded *person-level sources* rather than *generational links*, inflating GREEN counts (37 claimed vs. 13–15 under the Whole-Chain Rule). **ChatGPT/Codex** independently reviewed Claude's critique the same day and largely sided with Claude. Richard responded point-by-point, ran free GRO online MMN index checks (supporting T1 Warlow, C1 Lewis, R1 Carr, and Ward=Wade), and drafted a link-based regrade. |
| **Phase 5: Resource Audit, Paid Orders & Shetland Breakthroughs** (24 Dec 2026) | Claude's 21-page, 149-source UK resources checklist was folded into `research/SOURCE-ACCESS-PLAYBOOK.md`. With approval, new GRO certificate orders (Batt × Poole 1837, Magnus Smith × Williamina Edwardson 24 May 1882, Warlow 1875, Robinson deaths, and—unfortunately—Carr × Cole 1861) and ScotlandsPeople credit packs were executed on 24 December (four GRO orders plus two 30-credit ScotlandsPeople packs; payment details kept private; see Section 12.1). Primary OPR and statutory death images confirmed the 1839 Edwardson–Smith marriage, 1849 Williamina baptism, and 1861 Daniel Edwardson death, while the held 1851 Aberdeen census (batch 57) supported **Martha Jamieson** as Magnus's mother; separately, the 1882 uncle–niece sibling link (batch 55) was graded **strongly probable**, based on correlated indirect evidence (raised on 27 Dec 2026 to a **proven sibling link, confirmed on the combined records**). |
| **Phase 6: Shelley Purge, Living Relatives & Sync** (25–26 Dec 2026) | On 25 Dec, batch 60 audited the Shelley line and proved the Sussex/Sackville nobility graft impossible (Henry Shelley × Barbara Cromer married 1578; their real William b. 1585 died in infancy). the project owner insisted the master Ancestry family tree itself be cleaned, not just local notes: Richard deleted **101 entries** (49 unverified/fabricated Shelley-branch entries plus 52 unrelated disconnected duplicates, bringing the tree from 665 to 564 individuals). Meanwhile, batch 62 re-identified Mary Carr's parents as **Aaron Carr × Ann Arkless** (strongly probable, pending the unread 1882 marriage certificate); batch 79 clarified Samuel Yates's 1876 baptism and 1882 burial from Chirk/Esclusham register images (though three overlapping Yates child entries remain unresolved in the live tree; see Section 11.1); and batches 72–85 uncovered living UK collateral cousins across paternal and maternal lines (details restricted to private repo). On 26 Dec, 16 verified additions and 1 correction were pushed to Ancestry and exported as `robinson-tree-latest.ged` (`d78d740`, 580 individuals). |

---

## 4. Methodology Evaluated Against the Genealogical Proof Standard (GPS)

The Board for Certification of Genealogists' **Genealogical Proof Standard (GPS)** sets five mandatory criteria for a sound genealogical conclusion. Below is a candid audit of how this project performed on each element:

| GPS Element | Standard Requirement | Project Implementation | Honest Assessment |
|---|---|---|---|
| **1. Reasonably Exhaustive Research** | Search all relevant record groups (civil, parish, census, probate, newspapers) to avoid missing contradictory evidence. | Formalized on 24 Dec in `SOURCE-ACCESS-PLAYBOOK.md` (9-step escalation across Findmypast, Ancestry, BNA, FamilySearch, GRO, FreeBMD, ScotlandsPeople, FreeREG/FreeCEN, and Claude's 149-source UK audit). | **Partial / Improving.** Strong for post-1837 civil/census records and Unst/Angus OPRs; weak for pre-1837 probate, manorial/rental records, Welsh nonconformist registers, and post-1999 UK deaths. |
| **2. Complete & Accurate Source Citations** | Cite every fact precisely enough that an independent reviewer can locate the exact image or entry. | Research markdown logs consistently record GRO vol/page, RG piece/folio/page, OPR parish/ref, and Findmypast image IDs. | **Uneven in GEDCOM.** While Markdown logs are well-cited, the live GEDCOM still contains **zero-source ancestors** (`Aaron Carr`, `Ann Arkless`, `William Bateman`, `Betty Benn`, `George Davenport`, `John Batt`). |
| **3. Analysis & Correlation of Evidence** | Distinguish original vs. derivative sources, primary vs. secondary information, and direct vs. indirect evidence. | Adopted the 6-tier label system (`CONFIRMED`/`DOCUMENTED`, `PROBABLE`, `POSSIBLE`, `WRONG`, `PENDING`, `UNKNOWN`) and the **12 Dec Viewer Whole-Chain Rule** (GREEN requires *every* link down to a parent to be proven). | **Flawed early, strengthened after 22 Dec.** Claude's review exposed that 12 Dec grading scored *person-level attachments* instead of *parent–child links*, and graded informant-only death records inconsistently across branches. |
| **4. Resolution of Conflicting Evidence** | Identify every discrepancy and resolve it with stronger evidence rather than ignoring it. | Strong successes on Samuel vs. James Yates (1876), Mary Carr's parents (Arkless vs. Cole), Martha Jamieson vs. Johnsdaughter, and the Shelley Sussex graft. | **Mixed.** Several conflicts remain open or unpropagated to the GEDCOM (e.g., `Christaina Palfrey` vs. Poole; Ward vs. Wade). |
| **5. Soundly Written Conclusion** | Assemble proof arguments clearly separating documented fact from inference. | Detailed batch logs, undo logs, and tri-model peer reviews (Richard, ChatGPT, Claude) provide an unusually transparent audit trail. | **Strong in documentation, lagging in tree hygiene.** Formal GPS-style proof summaries exist for only a handful of links (Shetland uncle–niece, Shelley cut, Samuel Yates); most lines remain at index/census-note level. |

---

## 5. Sources, Repositories, and Access Limits

The project drew on a structured stack of UK and international repositories documented in `research/SOURCE-ACCESS-PLAYBOOK.md` and audited against Claude's 149-source UK checklist (24 December 2026: **35 used**, **4 searched with no result**, **68 not yet used**, **4 inaccessible**, **38 not yet checked**):

- **Paid Databases Used:** Ancestry World Explorer (UK censuses 1841–1921, Durham BTs coll. 9932, York/West Yorkshire parish registers, GRO indexes), Findmypast (Staffordshire, Cheshire, Denbighshire, Durham, and Wiltshire parish register images; 1921 census; 1939 Register; Scotland OPR transcripts), and the British Newspaper Archive (regional notices, *Shetland Times*, *Liverpool Weekly Courier*, *Birkenhead News*).
- **Free Online Indexes & Archives:** FamilySearch (catalog/films, Scotland OPR indexes), GRO Online Historic Birth/Death Index (free sign-in; mother's maiden names 1837–1934 & 1984+, death ages), FreeBMD (quarter/district/vol/page; thin death coverage after ~1999), FreeREG, FreeCEN, North East War Memorials Project (NEWMP), `funeral-notices.co.uk`, Find a Grave, and the National Library of Wales wills index.
- **Pay-Per-Record Government Archives:** General Register Office (GRO: £8.00 digital birth/death PDFs; £12.50 paper certificates, mandatory for marriages) and **ScotlandsPeople** (free index; 6 credits = £1.50 per OPR/statutory image).
- **Documented Technical & Coverage Limits:**
  1. *ScotlandsPeople holiday closure:* Image ordering closed until **5 January 2027** (12 credits held in reserve; fee increases scheduled 1 April 2027).
  2. *FreeBMD limitations:* No ages/parents on marriage indexes; ALTCHA verification occasionally blocks spouse "Info" pages; death coverage drops sharply after ~1999.
  3. *1939 Register & 1921 Census closures:* Individuals born after ~1919 without a matched death remain officially closed (blacked out), blocking free confirmation of living-era Henderson and Goldsworthy children.
  4. *Parish register gaps:* Ancestry coll. 9932 Durham BTs end at 1852 (Kelloe) / 1837 (Chester-le-Street); Findmypast lacks Kelloe marriage images; FreeREG lacks Dinton and Barford St Martin (Wiltshire) coverage.
  5. *GRO index transcription quirks:* Unusual surnames are mis-indexed (e.g., *Edwardson* indexed as *Edwards* in 1884–1890 Liverpool births), requiring phonetic/truncated searches.

---

## 6. Findings by Ancestral Line (Evidence Tables)

**Definitions of Grading Scales Used in This Paper:**

- **GPS Source & Evidence Taxonomy** *(Section 6 tables, column 3)*: **Sources** are *Original* (created at or near the event, or a digital image thereof), *Derivative* (index, transcript, compiled database), or *Authored / Oral* (personal/family accounts and compiled narratives); **Information** is *Primary* (eyewitness), *Secondary* (secondhand/reported), or *Undetermined*; **Evidence** is *Direct* (explicitly states the claimed relationship/fact) or *Indirect* (requires correlation across records).
- **Evidence Confidence Scale** *(Section 6 tables, column 4)*: **CONFIRMED** (supported by primary/corroborated records under project criteria; see Section 11 for caveats on index-level entries), **DOCUMENTED** (explicitly attested by an original record image, though an inferred link or secondary informant may remain), **STRONGLY PROBABLE / PROBABLE** (supported by converging indirect or derivative evidence with an open gap or pending certificate), and **WRONG / FABRICATED** (disproved by contrary primary evidence).
- **Whole-Chain Color Scale** *(Figures 1a–1b & project status tracking)*: **GREEN** (unbroken primary-source-backed chain from the proband), **BLUE** (person documented, but a parent–child or upstream link remains pending primary certificate verification), **YELLOW/AMBER** (probable / index-only / requires verification), and **RED** (disproved / cut).

### 6.1 Paternal: Robinson, Carr, and Ward/Wade (Yorkshire & County Durham)

| Claim | Primary / Key Source(s) | Evidence Type | Confidence |
|---|---|---|---|
| **John Robinson (1923–2016)** = son of George Robinson × Matilda Smith (R0) | Family knowledge; Birkenhead birth/baptism & GRO index (MMN Smith); George's 1954 death | Oral source / Secondary (or Undetermined) information (family knowledge) + Derivative / Direct (GRO index) + Original / Direct (1954 death) | **CONFIRMED** |
| **George Robinson (1894–1954)** = son of John Robinson (b. 1858) × Mary Carr (R1) | GRO online birth index 1894 S Easington 10A/435 (MMN Carr); 1901/1911 Wingate censuses (batch 62) | Derivative + Original / Direct & Indirect | **STRONGLY PROBABLE (parental couple) / PENDING 1882 CERT (link to Batley 1858 John & Carr parentage)** *(awaiting 1882 GRO paper marriage certificate, posted 3 Dec 2026, overdue in international post)* |
| **John Robinson (b. 1858, Batley)** × **Mary Carr (b. c. 1863, Coxhoe)** married Mar q 1882, Durham district (10a/469) | GRO marriage index 1882 M Durham 10a/469 lists four names (John Robinson, Mary Carr, Thomas Akenhead, Jane Hancock) and does not itself pair spouses; **Durham County Council marriage index** pairs Robinson with Carr and Akenhead with Hancock; corroborated by 1891–1911 censuses & children's MMN Carr birth indexes | Derivative + Original / Indirect *(Original marriage cert unread)* | **PROBABLE** *(identifying this John as the man born at Batley in 1858, and this Mary as daughter of Aaron Carr × Ann Arkless, remains pending the unread 1882 certificate)* |
| **John Robinson (b. 25 Feb 1858, Batley)** = son of John Robinson (bricklayer) × Jane "formerly Wade" (R2) | GRO birth certificate PDF (ordered 30 Nov, read 6 Dec, archived 9 Dec 2026; one of two items in the 30 Nov GRO order) | Original / Direct | **CONFIRMED** |
| **John Robinson (b. c. 1819, Nun Monkton)** × **Jane Ward/Wade** = couple married 20 Jan 1840 St Lawrence, York; father **William Robinson** (R3) | 1840 York marriage register; 1851–1871 censuses; GRO MMN checks showing WARD on 4 earlier children (1840–1850) vs. WADE on John (1858) | Original + Derivative / Indirect | **PROBABLE (leaning Ward)** *(negative marriage search for 1837–1858 not yet performed; William Robinson remains BLUE)* |
| **Mary Carr (b. c. 1863, Coxhoe)** = daughter of **Aaron Carr × Ann Arkless** (m. 2 Feb 1852 Kelloe) | 1871 RG10/4966 & 1881 RG11/4960 Coxhoe censuses; GRO birth 1863 Durham 10A/351 (MMN Arkless); 1852 Kelloe marriage transcript (FMP R_845225671); independent support: 1911 census RG14 piece 29994 records a son named **"Arkless"** in John and Mary's household, strongly corroborating Mary's mother being **Ann Arkless** (Aaron Carr × Ann Arkless) | Original + Derivative / Direct *(pending 1882 marriage cert to tie bride Mary Carr to Aaron Carr)* | **STRONGLY PROBABLE (pending unread 1882 cert)** *(0 GEDCOM sources attached; identifying the 1882 bride as daughter of Aaron Carr × Ann Arkless remains pending the unread 1882 Robinson–Carr marriage cert; replaces erroneous Joseph Carr × Isabella Cole)* |
| **Aaron Carr (b. 1826, Kelloe)** = son of **Robert Carr (tailor) × Mary Whitaker** | 1852 marriage names father Robert Carr; Kelloe BT baptism 2 Jun 1826 (batch 71) | Derivative / Indirect | **STRONGLY PROBABLE** *(held off tree pending second review)* |
| **John Robinson (b. 1858) × Mary household** in the 1911 census — North Road, Wingate, Castle Eden parish | 1911 census, **RG14 piece 29994**, North Road, Wingate, Castle Eden parish: John, 53 (b. Yorkshire, consistent with John b. 1858 Batley; limestone quarryman); Mary, 47 (b. Coxhoe); sons Henry, 19 (b. Coxhoe; quarry clerk), George, 17 (b. **Wingate**), **Arkless**, 14, and John, 11 | Original / Direct (household) & Indirect (parentage) | **DOCUMENTED (1911 household)** *(**Discrepancy:** George's birthplace is recorded here as Wingate, whereas earlier work gave Coxhoe. The census does not give Mary's maiden name; the 1882 Robinson–Carr marriage and Mary's identification as Mary Carr remain **PROBABLE** pending the unread 1882 marriage certificate, as the 1882 GRO index page 10a/469 lists four names and does not itself pair spouses)* |
| **Harry Robinson × Elizabeth Snowdon**, married Jul–Sep q 1921, Easington (10a/941) — groom = **Harry Robinson (b. 31 Aug 1902)**, not Henry Robinson (b. ~1892) | 1921 census RG15/24708, schedule 279: Harry Robinson (b. 31 Aug 1902), son of **Ralph Robinson × Eva Allen Robinson**, of Easington Colliery; 1939 Register: Harry Robinson (b. 1902), married to Elizabeth (b. 1903); a secondary public tree names her Snowdon | Original + Derivative / Indirect + Authored / Secondary | **STRONGLY PROBABLE (Harry Robinson b. 1902 as the 1921 groom)** *(marriage certificate would confirm; this is a different, younger man, and the 1921 marriage is **not** to be attached to George Robinson's brother **Henry Robinson**, b. ~1892)* |

### 6.2 Paternal: Smith, Edwardson, and Jamieson (Unst, Shetland & Liverpool)

| Claim | Primary / Key Source(s) | Evidence Type | Confidence |
|---|---|---|---|
| **Matilda Smith (b. 26 Jan 1883, Toxteth Park; d. 23 Sep 1963)** = daughter of **Magnus Smith** × **Williamina Jemima Edwardson** | GRO birth certificate (downloaded 9 Dec 2026) | Original / Direct | **CONFIRMED** |
| **Magnus Smith Sr (c. 1822–1918)** × **Williamina Jemima Edwardson (b. 1849)** married 24 May 1882, St Catharine, Edge Hill (West Derby); groom pinned as **Magnus Smith Sr (b. 1822)**, rejecting son Magnus Henderson Smith (b. 1858) | 1882 St Catharine, Edge Hill marriage register (LRO 283-CAT-3-1, p. 235, entry 470: widower, ship carpenter, father Thomas Smith); **1911 census** (5 Fountain St, aged 88, b. Unst, with daughter Matilda 28); **1918 GRO death cert** (aged 96, informant daughter Matilda); GRO civil copy ordered 24 Dec (`COL854049`, est. ~5 Jan 2027) | Original / Direct | **DOCUMENTED** *(groom confirmed as Magnus Sr b. 1822 by three primary records; uncle–niece marriage was legally void in England in 1882)* |
| **Williamina Jemima Edwardson (bap. 16 Sep 1849, Unst)** = daughter of **John Edwardson × Catherine Smith** | ScotlandsPeople OPR Births image (Unst 011, p. 57, ref 20/57, obtained 24 Dec 2026) | Original / Direct | **CONFIRMED** |
| **John Edwardson × Catherine Smith (of Stove)** married 21 Feb 1839, Unst | ScotlandsPeople OPR Marriages image (Unst 011, p. 212, ref 30/212, obtained 24 Dec 2026) | Original / Direct | **CONFIRMED** |
| **Catherine Smith (c. 1817–1890)** = daughter of **Thomas Smith × Martha Jamieson** (U3) | 1890 Unst statutory death image (011/26, informant son Magnus J. Edwardson); 1818 Longhouse OPR baptism (011 10/71) | Original / Direct *(death = secondary informant)* | **CONFIRMED** |
| **Magnus Smith Sr (bap. 1822, Stove)** = son of **Thomas Smith × Martha Jamieson** — underlying **1882 uncle–niece sibling relationship** | 1822 Unst OPR baptism (011 20/9, father Thomas Smith of Stove — mother not named); 1841 Watquoy census (FreeCEN 11/7/10: **"Martha Johnson"**); original ScotlandsPeople register image, Unst OPR **011/20/36** (30 May 1836 baptism of John Ogilvy Smith [30 May from the entry; year 1836 from the page heading, confirmed by the ScotlandsPeople index]: father **Thomas Smith**, mother **Martha Johnson**, residence **Stove**); **1851 Aberdeen census** (4 Link Street, Aberdeen, schedule 255; FMP GBC/1851/0018561160: Martha Smith, mother, widow, 62, b. Shetland); sibling deaths (Johanna 1858 Aberdeen & Catherine 1890 Unst) naming Thomas Smith × Martha m.s. Jamieson | Original / Direct & Indirect | **CONFIRMED** *(proven sibling link, confirmed on the combined records; the 24 May 1882 marriage was a confirmed uncle–niece union; sibling link held off Ancestry tree by owner's preference — see Proof Argument below)* |
| **John Ogilvy Smith (born & baptised 30 May 1836, Stove, Unst)** = son of **Thomas Smith × Martha Johnson** — documented third sibling of **Catherine Smith (b. 1818)** and **Magnus Smith (bap. 1822)** | Unst OPR **011 20/36** (original ScotlandsPeople register image), the second copy OPR **11/3 p. 101**, and FamilySearch [ark:/61903/1:1:VQQV-B9J](https://www.familysearch.org/ark:/61903/1:1:VQQV-B9J) | Original / Direct | **DOCUMENTED** *(parentage stated directly by the register; later life not traced on free sources — see below)* |
| **John Edwardson (b. c. 1815)** = son of **Daniel Edwardson (d. 4 May 1861, Unst)** × **Elizabeth Jack**; Daniel = son of **Edward Donaldson × Bretta Jack** | 1861 Unst statutory death image (011/16, downloaded 24 Dec 2026: Daniel, widower of Elizabeth Jack, parents Edward Donaldson × Britta Jack) | Original / Direct *(secondary informant on death)* | **DOCUMENTED** *(single-record informant proof; Bretta's previously attributed 17 Apr 1834 death proved to be a 17-year-old who died 17 Apr and was buried 19 Apr 1834—death date unresolved)* |

#### Written Proof Argument: Magnus Smith Sr (bap. 1822) & Catherine Smith (c. 1817–1890) Sibling Link

- **Grade:** **Proven sibling link — confirmed on the combined records.** The marriage of Magnus Smith Sr and Williamina Jemima Edwardson on **24 May 1882** was a **confirmed uncle–niece union**. The proof is cumulative across several records; no single record names Magnus and Catherine as siblings. Magnus's parents are fixed as **Thomas Smith & Martha Johnson** by his own records: his 1822 baptism; the 1836 baptism of his sibling John Ogilvy Smith at Stove, recorded in the original ScotlandsPeople register image, Unst OPR **011/20/36** (30 May 1836 [30 May from the entry; year 1836 from the page heading, confirmed by the ScotlandsPeople index]: father Thomas Smith, mother Martha Johnson, residence Stove); the 1841 Watquoy census; and the 1851 Aberdeen census (4 Link Street, Aberdeen, schedule 255). Most entries on that register page name only the father, whereas this entry names both parents — "Thomas Smith & Martha Johnson" — which is part of why it carries evidential weight for the parentage. Catherine is tied to the same couple by her 1818 Langhouse (Longhouse) baptism, her 1839 marriage as "of Stove", her 1841 Stove residence, and her 1890 death record.
- **Primary-record limitation:** Magnus Smith's c. 1822 Unst baptism (ScotlandsPeople OPR image, Unst 011, 20/9, father Thomas Smith of Stove) **does not name the mother**. Magnus's mother's maiden surname **is directly recorded**, however: the **1841 census** (Watquoy, Unst) lists her as **"Martha Johnson"** (Scottish records commonly entered wives and widows under their birth surname).
- **Correlated indirect evidence:** The sibling relationship (Magnus Smith Sr and Catherine Smith as children of **Thomas Smith × Martha Jamieson**) rests on converging indirect evidence across four primary records: (1) the **1851 Aberdeen census** (4 Link Street, Aberdeen, schedule 255; Findmypast `GBC/1851/0018561160`; the earlier "55 Links Street" was a transcription error in the compiled Bayanne database) names *"Martha Smith, mother, widow, 62, b. Shetland"* in Magnus's household; (2) the **1841 Unst census** (Watquoy, FreeCEN 11/7/10) places widow **"Martha Johnson"** with Magnus; and (3–4) two sibling statutory death certificates — **Johanna Smith** (1858 Aberdeen) and **Catherine (Smith) Edwardson** (1890 Unst, `011/26`) — both name parents **Thomas Smith × Martha m.s. Jamieson**.
- **Legal citation:** Marriage Act 1835, section 2: marriages within the prohibited degrees of consanguinity or affinity are void from the outset. This applies in England; half-blood relationships are still within the prohibited degrees.
- **Compiled-source second opinion:** Bayanne database, person **I63419**, already joins Catherine (d. 1890, Burrafirth) and Magnus (d. 1918, Birkenhead) as children of Thomas Smith and Martha. Bayanne is a **compiled database, not primary evidence**.
- **Baptism index coverage:** A ScotlandsPeople index search of Unst OPR births under the exact surname Smith for **1805–1840** (106 results, searched 24 Dec 2026), together with FamilySearch Scotland Births and Baptisms (saved 9 Dec 2026), covers **1815–1830**, including 1815–1817 and 1827–1830. It found only one Magnus among the children of a Thomas Smith (Magnus, 1822), as well as a different Magnus (1819, father Magnus); another Unst Thomas Smith had children in 1811/1817 (see `research/2026-12-26-magnus-smith-uncle-niece-investigator-brief.md`, evidence row 35). This index coverage does not include every spelling variant. **Flagged to-do (post-5 Jan 2027 ScotlandsPeople reopening):** reconcile an 1817 *"Johnsdaughter"* patronymic against *"Jamieson"*.
- **Tree-presence disclosure:** Although an earlier standing instruction was to keep the Shetland Smith/Edwardson line off the working Ancestry tree, most of the broader Shetland Smith/Edwardson individuals remain present in the live working tree (as listed in Appendix A); only the **Magnus–Catherine sibling link** is currently held off the tree.

#### John Ogilvy Smith (born & baptised 30 May 1836, Stove, Unst): Documented Third Sibling

- **Parentage — documented directly:** **John Ogilvy Smith** is a documented third sibling of **Catherine Smith (b. 1818)** and **Magnus Smith (bap. 1822)**, all children of **Thomas Smith × Martha Johnson** of Stove, Unst. The original ScotlandsPeople register image, Unst OPR **011 20/36**, records: *"Thomas Smith & Martha Johnson, Stove — a Son — John Ogilvy"*, with both date columns reading 30 May (the year 1836 is taken from the page heading, confirmed by the ScotlandsPeople index, not from the entry itself). The clerk names both parents, whereas most entries on that page name only the father. Sources: Unst OPR **011 20/36** (original ScotlandsPeople register image), the second copy OPR **11/3 p. 101**, and FamilySearch [ark:/61903/1:1:VQQV-B9J](https://www.familysearch.org/ark:/61903/1:1:VQQV-B9J).
- **Distinct from the Magnus–Catherine tie:** The register establishes John Ogilvy's own parentage directly. That Magnus and Catherine were siblings remains the **combined-records conclusion** set out in the proof argument above, drawn from assembling several records; no single record names Magnus and Catherine as siblings.
- **Later life — not established:** What happened to John Ogilvy after 30 May 1836 is **not established on free sources**. No burial record has been found. His absence from Martha's 1841 widowed household at Watquoy is **not** evidence of death, because other children of the family were also absent from that household (which lists Martha Johnson, Magnus 19, Johanna 15 and Thomas 9): Catherine, married in 1839, and James (b. 1827) and William (b. 1829), both recorded to a father Thomas Smith in Unst. Whether he survived into adulthood, married, or died as an adult could not be traced on free sources and remains open.
- **Probable further sibling (circumstantial only — not confirmed):** **James Ogilvy Smith** (born 21 Aug, baptised 19 Sep 1827) is a **probable** further sibling, on circumstantial grounds only. The original ScotlandsPeople register image, Unst OPR **011/20/18** (Unst, "Baptisms 1827"), reads *"Thomas Smith, Stove — a Son — James Ogilvy"*: he shares the father's name and residence, "Thomas Smith, Stove", and the distinctive middle name "Ogilvy" with John Ogilvy Smith (1836). The 1827 entry names **only the father** and does **not** name a mother, so James's tie to Martha Johnson — and to Catherine, Magnus and John Ogilvy — is **not proven**.

### 6.3 Maternal: Yates and Batt/Poole (Wiltshire, Somerset & Denbighshire)

| Claim | Primary / Key Source(s) | Evidence Type | Confidence |
|---|---|---|---|
| **Maternal parent (M1)** = daughter of **Benjamin Cargill Yates (1899–1987)** × **Dorothy Esther Thompson (1894–1971)** | Family knowledge & civil index; full birth certificate ordered 22 Dec (`COL844553`, est. despatch 30 Dec 2026) | Oral source / Secondary (or Undetermined) information (family knowledge) + Derivative / Direct (civil index) | **PROBABLE / PENDING CERT** *(blocks maternal GREEN under Whole-Chain Rule)* |
| **Benjamin Yates (b. 24 Jul 1870, Chirk)** × **Florence Cargill** married 14 Jun 1893 | Marriage register read (father's name matches); 1870 Chirk baptism names parents Benjamin Yates & Emma Batt (Y2) | Original / Direct | **CONFIRMED** |
| **Samuel Yates (11 May 1876 – Aug 1882)** = son of Benjamin Yates × Emma Batt (probable match to "James" in 1881 census) | Findmypast Denbighshire parish images: Chirk baptism p. 185 no. 1476 & Esclusham burial p. 5 no. 36 (batch 79) | Original / Direct *(baptism & burial)* + Indirect *(census correlation)* | **PROBABLE / PARTIALLY CLARIFIED** *(parish events confirmed; identification with 1881 "James" is not conclusive while three overlapping child entries remain in GEDCOM — see Section 11.1)* |
| **Emma Yates (17 Mar 1867 – Aug 1868)** = infant daughter of Benjamin Yates × Emma Batt | FreeREG Chirk baptism & burial transcripts + GRO indexes (batch 74; no original register image viewed — unlike her brother Samuel, whose parish image was read) | Derivative / Direct | **STRONGLY PROBABLE** *(downgraded from Confirmed: transcript/index-only, no original register image viewed; added 26 Dec)* |
| **Benjamin Yates (1839–1909, Dinton)** = son of **Joseph Yates (1803–1875)** × **Jane Hibbert** | Wiltshire census & baptismal correlation (24 Dec) | Original + Derivative / Direct | **CONFIRMED** |
| **Joseph Yates (b. 1803)** = son of **Samuel Yates (1761–1832)** × **Ann Foster (1758–1833)** | 1793 marriage confirmed; no direct record tying Joseph 1803 to Samuel × Ann | Derivative / Indirect | **PROBABLE** *(William Foster & Elizabeth above are YELLOW/unsourced)* |
| **Emma Batt (1838–1922, Curry Mallett)** = daughter of **William Batt (c. 1801–1879)** × **Christian Poole** (m. Dec q 1837 Langport 10/589) | Censuses + FreeBMD 1837 marriage index (>99% coverage records **Poole** as the surname used in 1837; **Palfrey** is a possible/probable maiden name because Christian Poole was a widow — cf. Christian Caroline Palfrey × John Poole, 1832); GRO cert `COL854079` ordered 24 Dec | Derivative / Indirect *(Original pending)* | **PROBABLE (Strong)** *(GEDCOM displays "Christaina Palfrey"; Ancestry name correction held pending the 1837 certificate, which should name her father)* |
| **Daisy Teggins Batt (b. 1904)** → **Christiana Batt (née Yates, b. 1864 Chirk)** → Benjamin & Emma Yates | 1911 Creech St Michael census (RG14/14221) + 1939 Register (26 Dec Findmypast pass); GRO online birth index Mar q 1904, Taunton, vol 5c page 269, **Daisy Teggins Batt** (MMN **Yates**; "Teggins" is her second forename) | Original + Derivative / Direct & Indirect | **CONFIRMED** *(Daisy's birth index confirms her mother was Christiana née Yates; Christiana's marriage record is still missing)* |

### 6.4 Maternal: Cargill and Lewis (Angus, Scotland & Flintshire/Cheshire)

| Claim | Primary / Key Source(s) | Evidence Type | Confidence |
|---|---|---|---|
| **Florence Cargill (b. Jul 1870, Bidston)** = daughter of **David Cargill (1841–1925)** × **Emma Lewis (1843–1876)** (C1) | GRO birth index 1870 S Birkenhead 08A/483 (MMN Lewis); 1871 Claughton census image (RG10/3752 f.167 p.96); 1869 St Hilary Wallasey marriage image (p. 75 no. 149) | Original + Derivative / Direct | **CONFIRMED** *(corrected earlier Q1 1870 citation error)* |
| **David Cargill (b. 9 Nov 1841, Guthrie, Angus)** = son of **Charles Cargill (c. 1797–1871)** × **Barbara Robertson (c. 1802–1877)** | 1851 Scotland and 1861 Kinfauns census images (archived in private repo); *1841 Guthrie census (6 June 1841) documents parents' household prior to David's 9 Nov 1841 birth and is not direct evidence for David* | Original / Direct *(1851 & 1861)* | **CONFIRMED** |
| **Charles Cargill** & **Barbara Robertson** parental OPR marriages: **David Cargill × Mary Ley** (9 Mar 1795 St Vigeans) & **John Robertson × Barbara Peter** (4 Jun 1796 Oathlaw) | ScotlandsPeople OPR marriage images (319 p. 17 & 315 p. 165, obtained 24 Dec 2026); **unresolved conflict:** Charles Cargill's 1871 death record names **Alexander Cargill & Elizabeth** as his parents | Original / Direct *(events confirmed; generational link indirect & conflicted on Cargill side)* | **DOCUMENTED (events)** / **PROBABLE (links; Cargill parentage conflicted by 1871 death)** |
| **Emma Lewis (b. 1843, Mold)** = daughter of **William Lewis (c. 1810–1880)** × **Mary Lewis (b. 1818)** | 1851 & 1861 Bistre, Flintshire census images (archived in private repo); 1869 marriage | Original / Direct | **CONFIRMED** |

### 6.5 Maternal: Thompson and Shelley (London, Birkenhead & Staffordshire)

| Claim | Primary / Key Source(s) | Evidence Type | Confidence |
|---|---|---|---|
| **Dorothy Esther Thompson (1894–1971)** = daughter of **Albert James Shelley-Thompson (1871–1925)** × **Margaret Josephine Warlow (1875–1947)** (T1) | GRO birth index 1895 M Birkenhead 08A/564 (MMN Warlow); 1894 Thompson–Warlow marriage; family account; birth PDF (`COL844553`, ordered 22 Dec, est. despatch 30 Dec 2026) | Derivative / Indirect + Oral source / Secondary (or Undetermined) information (family account) *(Original pending)* | **PROBABLE** *(Claude: POSSIBLE; upgraded after 22 Dec GRO MMN check)* |
| **Albert James Shelley-Thompson (b. 1871)** = son of **Charles Thompson (c. 1841–1903, London)** × **Esther Shelley (1839–1916, Croxton, Staffs)** | 1871–1911 censuses; Birkenhead records; Esther's 10 primary records | Original / Direct | **CONFIRMED** |
| **Lilian Doris Jessie Grant Strachan** = wife of **Charles Albert Joseph Shelley-Thompson** | London, England, Church of England Marriages and Banns, 1754–1941: **banns** No. 103, p. 35, St Mary, Hornsey (Cranley Gardens, Haringey), London, not Kent (LMA DRO/020/A/03); groom **Charles Albert Joseph Shelley Thompson** (bachelor, of St George's, Harringay), bride **Lilian Doris Jessie Grant Strachan** (spinster); banns read on Sundays 4, 11 and 18 September 1927 (year field blank; these dates fell on Sundays in 1927). Lilian's married surname **Shelley-Thompson** matches the Lilian who died in Thanet in 1983; shared emigration to Australia (Lilian arrived at Fremantle on 6 Dec 1936; secondary trees place them in Hawthorn, Victoria, by 1942) | Original + Derivative / Indirect + Authored / Secondary | **STRONGLY PROBABLE** *(banns show intent; no marriage certificate or marriage register imaged; the "18 Sep 1927" date on public trees is only the third reading of the banns. Neither Charles nor Lilian was found in the 1939 Register, consistent with their emigration to Australia)* |
| **Esther Shelley (1839–1916)** = daughter of **Joseph Shelley (1793–1854)** × **Hannah Lowe (1797–1882)** | 1841 Woodwall Green, Eccleshall census (HO107/988/12 — no relationships recorded); Tithe Map; **parents Joseph Shelley & Hannah Lowe** documented by their own Staffs baptism & 1820 Eccleshall marriage registers (*Esther's own baptism has not been found*; see Section 12.1) | Original / Indirect *(1841 census for Esther)* + Original / Direct *(Joseph & Hannah's own baptism & 1820 marriage registers)* | **STRONGLY PROBABLE** *(Esther's own baptism has not been found; 1841 census does not record relationships)* |
| **Joseph Shelley (1793–1854)** = son of **James Shelley (1760–1838)** × **Mary Furber (1760–1831)** | Staffs parish registers 1538–1812 (bap. Blymhill; m. 22 Jun 1780 Eccleshall); Lichfield probate | Original / Direct | **CONFIRMED** |
| **James Shelley (1760–1838)** = son of **James Shelley (1730–1776)** × **Jane Tyldesley (d. 1815)** | Staffs extracted parish & christening indexes (2 sources) | Derivative / Direct | **PROBABLE (index-level)** *(earliest accepted ancestor on this line)* |
| **Lines above James Shelley (1730):** Robert (1690), Robertus (1650), William (1602), William (1576) → Henry Shelley (1554, Sussex) × Barbara Cromer → Sackville earls | Member trees & Geneanet only; disproved by *The Weald* Sussex registers & Berry's *Sussex Genealogies* (Henry × Barbara m. 1578; their William b. 1585 died in infancy) | Contrary Original & Published Pedigree | **WRONG / FABRICATED** *(49 Shelley-branch entries deleted from Ancestry tree 25 Dec, alongside 52 unrelated duplicates for 101 total removals)* |

### 6.6 Maternal: Warlow and Bowker (Liverpool & Nantwich, Cheshire)

| Claim | Primary / Key Source(s) | Evidence Type | Confidence |
|---|---|---|---|
| **Margaret Josephine Warlow (b. 19 May 1875, Tranmere)** = daughter of **Joseph Warlow (1844–c.1937)** × **Mary Ann Bowker (1850–aft.1901)** (W1) | GRO birth certificate (COL814312, downloaded 18 Dec 2026) | Original / Direct | **CONFIRMED** |
| **George Picton Warlow** (brother of Margaret) married sisters **Eva Cater** (20 Apr 1899 St Mary Birkenhead) & **Bella Robina Cater** (8 Dec 1907 Presbyterian Church Claughton); son **Russell Picton Warlow** (b. 1914) | Findmypast Cheshire parish image (GBPRS/CHS/4018971/00173); *Liverpool Weekly Courier* & *Birkenhead News*; FreeBMD 1914 Birkenhead 8A/958 (MMN Cater); GRO online birth index Sep q 1914, Birkenhead, vol 8a page 958 (MMN **Cater**; registered name Russell Picton, matching George Picton Warlow) | Original + Derivative / Direct & Indirect | **CONFIRMED (marriages)** / **CONFIRMED (Russell as son of George Picton Warlow and a Cater wife)** *(likely Bella Robina Cater, m. 1907; the birth index does not name the father)* |
| **Joseph Warlow (b. 1844, Liverpool)** = son of **William Robert Harris Warlow (1800–1862)** × **Mary Davenport (d. 1882)** | Liverpool/Cheshire censuses & probate/civil records (6 sources) | Original + Derivative / Direct | **PROBABLE / DOCUMENTED** *(upper Davenport `sours=0`)* |
| **Mary Ann Bowker (b. 1850, Nantwich)** = daughter of **George Bowker (c. 1815–1883)** × **Margaret Bowcock (c. 1814–1890)** | Nantwich censuses & Cheshire parish records (12–14 sources) | Original + Derivative / Direct | **DOCUMENTED** *(George Bowker's suggested mother Catherine Johnson rejected as unproven)* |

---

## 7. Genetic Genealogy (DNA Evidence)

Genetic genealogy formed a parallel private research track intended to test documentary hypotheses—most notably whether autosomal DNA supports Shetland/Unst ancestry and, separately, the parentage of Matilda Smith (1883–1963). In accordance with public-repository privacy rules, **all individual match codes, centimorgan totals, segment counts, and living-match tree details are omitted from this public edition** (full pseudonymised tables and analysis reside in the private repository).

At an aggregate methodological level:

- **Regional signal without individual proof:** Autosomal clustering on the paternal side shows a tight mutual cluster with Shetland-associated surnames and one collateral match whose member tree connects to a documented daughter of Thomas Smith and Martha (née Jamieson) of Unst (Catherine Edwardson, d. 1890). This supports regional Shetland/Unst ancestry as a hypothesis, **not** as proof of any single parent–child link.
- **Unresolved genetic-genealogy gaps & theoretical kinship note:** The current DNA review lacks longest-segment lengths, unweighted (pre-Timber) shared totals, chromosome-level segment triangulation, and a complete shared-match matrix. An Edwardson × Catherine Smith descendant at the proband's generation is a **3rd cousin (3C)**—and **doubly related (3C + 3C1R)** under the confirmed uncle–niece marriage of 24 May 1882 (full-sibling link confirmed on the combined records) (giving Matilda an inbreeding coefficient of *F* = 1/8 under full-sibling uncle–niece, or *F* = 1/16 if half-siblings or a cousin marriage). The collateral match whose member tree connects to Catherine (Smith) Edwardson is consistent with a single third cousin and sits within the plausible range of the double relationship; on DNA alone it **neither confirms nor refutes** the double link, and that match's tree still requires independent verification. Endogamy on Unst cannot be separated from pedigree collapse using total shared DNA alone.
- **Independent sibling testing:** A second family kit exists but was properly excluded from analysis because no recorded owner authorization was on file.
- **Maternal DNA:** Preliminary maternal match clustering shows member-tree hints converging on Benjamin Yates × Emma Batt, David Cargill × Emma Lewis, William & Mary Lewis, and William Robert Harris Warlow × Mary Davenport, plus one unexplained maternal cluster requiring tree reconstruction.

- **DNA plan, Line B:** **Henry Charles Edwardson** is excluded as a Line B candidate. The 1866 (Henry Charles, 011/61) and 1868 (Laurence David, 011/37) births were matched to Catherine only by the mother's maiden surname "Smith"; Catherine was 47–50 then and neither boy is in her 1881 household. A Henry C. Edwardson aged 14 was in North Leith in 1881 as son of Robert (32) and Mary A. (32), both born Unst. The valid Line B candidates remain **Robert (bp. 1840), Magnus John (1855) and Mary Ann (1860) Edwardson**.

---

## 8. Conflicts and How They Were Resolved

A hallmark of rigorous genealogy is exposing and resolving conflicting evidence rather than smoothing it over. Eight major conflicts arose during this project:

1. **Samuel vs. James Yates (b. 1876, Chirk) — CLARIFIED (25 Dec, Batch 79; residual tree duplicates remain):** The 1881 Esclusham Above census (RG11/5518 f.87 p.5) listed a 5-year-old son "James Yates" (b. Chirk) in Benjamin and Emma Yates's household, conflicting with birth/burial records for a "Samuel Yates." Original Findmypast Denbighshire parish register images strongly support identifying the census child with Samuel: Chirk baptism entry 1476 records **Samuel** (b. 11 May 1876, bap. 11 June 1876, abode Cherry Orchard, father gamekeeper), and Esclusham burial entry 36 records **Samuel Yates** buried 21 August 1882, aged 6, of Llwyn Einion. Although the "James" entry was corrected in-place in GEDCOM `d78d740`, three overlapping child entries (`Samuel Yates 1876–1882`, `John Yates b. 1875`, and `Samuel J. Yates b. abt 1876, d. 1922`) remain in the live tree and still require cleanup (see Section 11.1).
2. **Mary Carr's Parents (Aaron Carr × Ann Arkless vs. Joseph Carr × Isabella Cole) — STRONGLY PROBABLE (25 Dec, Batch 62; pending 1882 marriage certificate):** An earlier hypothesis pointed to Joseph Carr × Isabella Cole of Wingate, leading to a paid GRO certificate order (`COL853468`, ordered 24 Dec). The very next day, 1871 (RG10/4966) and 1881 (RG11/4960) Coxhoe censuses, the sole matching 1863 Durham birth entry (10A/351, MMN **Arkless**), and the 2 February 1852 Kelloe marriage (Aaron Carr × Ann Arkless) showed Joseph × Isabella's daughter was a different *Mary Jane Carr* of Witton Gilbert and strongly identify **Aaron Carr × Ann Arkless** as Mary Carr's parents (**Strongly probable** pending the unread 1882 marriage certificate and GEDCOM source attachment; added 25 Dec; `COL853468` logged as a sunk cost). Independent support for the Arkless side comes from the 1911 census (RG14 piece 29994), which records a son named **"Arkless"** in John and Mary's household; that census does not give Mary's maiden name.
3. **Martha's Maiden Surname (Jamieson vs. Johnsdaughter/Johnson) — LARGELY RESOLVED (24 Dec, Batches 55–57; 1817 patronymic reconciliation open):** Early notes wavered between *Johnsdaughter/Johnson* and *Jamieson*. Two independent statutory death certificates for her daughters—Johanna Smith (1858 Aberdeen) and Catherine Edwardson (1890 Unst, 011/26)—explicitly record her maiden surname as **Jamieson/Jameson**, while the 1851 Aberdeen census (4 Link Street, Aberdeen, schedule 255; Findmypast GBC/1851/0018561160) names *"Martha Smith, mother, widow, 62, b. Shetland"* in Magnus Smith's household (and the 1841 Unst census at Watquoy places widow **"Martha Johnson"** with Magnus, directly recording her birth surname as **Johnson**; Scottish records commonly entered wives and widows under their birth surname). Reconciling an 1817 *"Johnsdaughter"* patronymic against *"Jamieson"* remains flagged as a post-5 Jan 2027 to-do (see Section 6.2).
4. **The Sussex Shelley / Sackville Nobility Graft — RESOLVED (25 Dec, Batch 60):** Ancestry member trees grafted ordinary Staffordshire yeoman **William Shelley** (b. 1576, Charnes/Eccleshall) onto **Henry Shelley** (1554–1623, Warminghurst, Sussex) and **Barbara Cromer**, climbing to the Sackville earls. Independent checks against Sussex parish registers (*The Weald*) and Berry's *Sussex Genealogies* proved Henry and Barbara did not marry until 16 September 1578, and their actual son William (bap. 1585/86) died in infancy—making a 1576 Staffordshire son chronologically and genealogically impossible. The 49 unverified/fabricated entries above James Shelley (1730) were deleted directly from the master Ancestry family tree (together with 52 unrelated disconnected duplicates, totaling 101 removals on 25 December).
5. **Daniel Edwardson's Wife (Elizabeth Jack vs. Isbister) — RESOLVED (24 Dec, Batch 31):** An 1871 Unst death for an Elizabeth Edwardson (age 90, MMN Isbister) created ambiguity. Daniel Edwardson's 1861 statutory death image (Unst 011/16) explicitly names him "widower of **Elizabeth Jack**" and parents **Edward Donaldson × Britta Jack**, settling the wife's surname.
6. **Matilda Smith's Birth Year (1883 vs. 1893) — RESOLVED (9 Dec; father's identity settled by 1882/1911/1918 records):** Early oral/tree notes gave 1893 (making Matilda ~30 at John Robinson's 1923 birth and prompting searches for Magnus Henderson Smith b. 1858 as her father). The 1883 GRO birth certificate proved Matilda was born **26 January 1883** at Upper Stanhope Street, Toxteth Park, to **Magnus Smith** and **Williamina Jemima Edwardson** (meaning Matilda was 40 at John's 1923 birth), but did not by itself distinguish which Magnus Smith was her father; pinning him as **Magnus Smith Sr** (b. c. 1822) rather than his son Magnus Henderson Smith (b. 1858) rests on the **1882 St Catharine, Edge Hill marriage register** (widower, father Thomas Smith), the **1911 census** (aged 88, born Unst, with daughter Matilda), and the **1918 GRO death certificate** (aged 96, informant Matilda).
7. **William Batt × Christian Poole vs. Christaina Palfrey (1837) — IN PROGRESS:** FreeBMD's Dec q 1837 Langport marriage index (vol 10 p. 589, >99% coverage) records **Poole** as the surname used at the 1837 marriage. Because Christian Poole was a **widow**, *Palfrey* remains her **possible/probable maiden name** (a Christian Caroline Palfrey married John Poole in 1832), so the two surnames may describe the same woman. GRO certificate `COL854079` (ordered 24 Dec, due ~5 Jan 2027) should name her father; the planned Ancestry name correction for `Christaina Palfrey` is **held** until that certificate is read.
8. **Jane Ward vs. "Jane formerly Wade" (1840–1858) — PROBABLE (LEANING WARD):** The 1840 York marriage names bride **Jane Ward** (father Henry Ward), whereas John Robinson's 1858 Batley birth certificate names mother **Jane formerly Wade**. Free GRO online MMN checks (22 Dec) across four earlier children born 1840–1850 (Mary, William, Henry, James) in matching Yorkshire districts all show **WARD**, leaning toward *Wade* as a single-entry registrar/informant variant on the 1858 registration; however, **a negative marriage search for 1837–1858 has not yet been performed** to rule out a second marriage to a Jane Wade between 1850 and 1858.

---

## 9. Errors Found and Corrected

Transparency requires logging the project's own mistakes alongside its discoveries:

1. **Over-Graded 12 December Audit (Caught by Claude, 22 Dec):** The initial 12 December substantiation audit reported **37 GREEN ancestors** (18 paternal, 19 maternal) because its automated script graded *source attachments on individual profiles* rather than *proven parent–child links*. Applying the approved Whole-Chain Rule dropped the count to **13–15 GREEN** (zero GREEN on the maternal side until M1 is proven, and none above George Robinson until R1 is proven).
2. **Persistence of Fabricated Shelley Branch on Ancestry (Caught by Owner, 25 Dec):** Earlier research notes rejected the Sussex Shelley graft, yet the fabricated ancestors remained attached in the master Ancestry family tree until 25 December, when the project owner questioned why debunked people were still appearing. A full mirror cleanup then deleted **101 records** from Ancestry itself (49 Shelley-branch entries plus 52 unrelated disconnected duplicates) and re-exported the GEDCOM.
3. **Mis-Targeted GRO Certificate Order (Caught 25 Dec, Batch 62):** Ordering the 1861 Joseph Carr × Isabella Cole marriage certificate (`COL853468`) on 24 December before exhausting 1871/1881 Coxhoe censuses resulted in a mis-targeted order once Aaron Carr × Ann Arkless were identified (strongly probable) as Mary Carr's parents.
4. **False "Not in 1851 Scottish Census" Claim (Caught & Corrected Same Day, 24 Dec, Batch 57):** A ScotlandsPeople-only search missed Magnus Smith in 1851 Aberdeen because the Findmypast image lacked piece/folio indexing—even though the transcription was *already stored in the project's own `sources/` folder* from 9 December. Reconciled within an hour.
5. **Citation & Transcription Errors Corrected:**
   - Florence Cargill's birth was wrongly cited as "Q1 1870 Birkenhead" in the 22 Dec packet; GRO index check corrected it to **Q3 (Sep) 1870 Birkenhead 08A/483** (MMN Lewis).
   - George Picton Warlow's second wife was listed as "Bella *Robins* Cater" from FreeBMD; Findmypast/newspaper checks on 26 Dec corrected her name to **Bella Robina Cater** (sister of first wife Eva Cater).
   - Charles Albert J. Shelley-Thompson's birth year was corrected from 1896 to **14 February 1895** via 1921 census and 1977 death index.
   - An infant death for "Albert George Griffiths" (1923, age 0, MMN Tristram) was caught as a wrong-person conflation for Lilian Cargill's husband Albert Griffiths.
6. **GEDCOM Export Artifacts:** Re-exporting from Ancestry on 26 December (`d78d740`) reintroduced raw HTML entities (`&amp;`, `&apos;`) and a stray `✅` emoji in George Bentley's name that had been stripped on 25 December.

---

## 10. Weakest Links and Unproven Assumptions

Any rigorous evaluation must spotlight where the chain is thinnest:

| # | Weak Link / Assumption | Current Evidence | Why It Is Vulnerable |
|---|---|---|---|
| **1** | **M1 (Maternal parent's birth link)** | Oral family knowledge (Secondary/Undetermined information) & civil index | Without the full birth certificate, the entire maternal side sits at **BLUE** under the Whole-Chain Rule. |
| **2** | **T1 (Dorothy Esther Thompson's parentage)** | 1895 M Birkenhead GRO MMN Warlow + 1894 marriage + family tradition | No single record yet read names *both* Albert James Shelley-Thompson and Margaret Warlow as her parents (`COL844553` PDF ordered 22 Dec, est. despatch 30 Dec 2026). |
| **3** | **R1 & R3 (George Robinson 1894 → John 1858 → John c.1819 → William Robinson)** | GRO MMN Carr + 1901/1911 censuses + Durham County Council marriage index (R1); 1840 York marriage + Ward/Wade MMN pattern (R3) | 1882 Robinson–Carr GRO marriage certificate (posted 3 Dec 2026, overdue in international post) remains unread — leaving the 1882 marriage (GRO index 10a/469 lists four names; paired via Durham County Council index), George's link to John Robinson (b. 1858 Batley), and Mary Carr's parentage (Aaron Carr × Ann Arkless) all **pending**; Ward vs. Wade (**Probable, leaning Ward**; negative marriage search for 1837–1858 not yet performed) and 1861 birthplace variance keep William Robinson **BLUE/PROBABLE**. |
| **4** | **Magnus Smith Sr × Williamina Edwardson (24 May 1882 marriage & uncle–niece sibling link)** | 1882 St Catharine, Edge Hill parish register (p. 235, entry 470) + 1911 census (age 88, b. Unst, w/ daughter Matilda 28) + 1918 GRO death cert (age 96, informant Matilda) + 1883 Matilda birth cert | Three primary records firmly pin the 1882 groom and Matilda's father as **Magnus Smith Sr (b. 1822)**—ruling out his son Magnus Henderson Smith (b. 1858, marine engineer, father Magnus Smith). The underlying **uncle–niece sibling relationship** (Magnus b. 1822 and Catherine b. c. 1817 as children of Thomas Smith × Martha Jamieson) is a **proven sibling link, confirmed on the combined records**, making the 24 May 1882 marriage a **confirmed uncle–niece union** (see Section 6.2, including the original ScotlandsPeople register image, Unst OPR 011/20/36): Magnus's c. 1822 Unst OPR baptism does not name the mother, and while the original 1836 baptism register (011/20/36; 30 May from the entry; year 1836 from the page heading, confirmed by the ScotlandsPeople index), 1851 Aberdeen census, 1841 Unst census, and Johanna (1858) & Catherine (1890) death certificates converge tightly, the ScotlandsPeople index search for Unst Smith births in 1805–1840 covers 1815–1830; another Unst Thomas Smith had children in 1811/1817, and an 1817 "Johnsdaughter" patronymic remains to be reconciled against "Jamieson". Note that an uncle–niece marriage was **legally void in England in 1882** (Marriage Act 1835, section 2: marriages within the prohibited degrees of consanguinity or affinity are void from the outset; this applies in England, and half-blood relationships are still within the prohibited degrees), though parish clergy had no civil check to detect undisclosed kinship between a groom named Smith and a bride named Edwardson. Only the separate GRO paper certificate (`COL854049`, est. ~5 Jan 2027) remains uninspected. |
| **5** | **GEDCOM vs. Research Drift** | Research notes vs. `robinson-tree-latest.ged` | Live GEDCOM displays `Christaina Palfrey` (Ancestry name correction held pending the 1837 cert to distinguish married surname Poole vs. possible maiden name Palfrey), `sours=0` on newly added `Aaron Carr` & `Ann Arkless`, and `Mary Ann.. Bowker*`. |
| **6** | **Zero-Source Upper Maternal Tips** | `William Bateman`, `Elizabeth Benn`, `George Davenport`, `John Batt`, `Elizabeth [Foster]`, `Mary Davenport` | All carry **`sours=0`** in the live GEDCOM (`d78d740`), yet remain attached on the proband's direct Ahnentafel pedigree (Gens 7–9). |
| **7** | **Single-Informant Scottish Deaths** | Daniel Edwardson (1861) → Edward Donaldson × Bretta Jack | Relies on a single retrospective death entry; informant's knowledge of parents born in the 1700s is secondary information. |
| **8** | **Post-1999 "Living" Assumption** | FreeBMD death searches ending ~1999 | Treating anyone born after 1926 with no pre-2000 death as "living" will misclassify people who died between 2000 and 2026 (especially women under married names). |
| **9** | **Batch 82 Goldsworthy Marriages (5 Held Descendants)** | 1911 census + north-east marriage indexes | Index entries do not name the father; correctly held off the tree pending 1924/1928 marriage records. |

---

## 11. Frank Critical Self-Assessment: What a Skeptical Professor Would Challenge

If a skeptical historian or academic genealogist evaluates this project, five pointed critiques will land immediately:

1. **"You built a 580-person tree faster than you could verify it, and your grading system initially masked the gap."**  
   *Fair critique.* Until Claude's 22 December audit, the automated 12 December substantiation script rewarded profiles that had *any* attached Ancestry records—even when the crucial parent–child link remained unproven. A professor will rightly insist that a tree with 150 `YELLOW` profiles and six `sours=0` direct ancestors in Generations 7–8 is a *working research database*, not a finished genealogical proof.
2. **"Why did you edit the live tree before primary certificates arrived, and why does the GEDCOM still contradict your own research notes?"**  
   *Fair critique.* While the project adopted a strong "undo-log + confirmed-only" discipline late in December, `Aaron Carr` and `Ann Arkless` were added to the GEDCOM with `sours=0`, `Christaina Palfrey` remains uncorrected pending the 1837 certificate, and the confirmed 1882 uncle–niece link (sibling link confirmed on the combined records) (Magnus Smith Sr as son of Thomas Smith × Martha Jamieson) is intentionally omitted from the GEDCOM while documented in the notes—creating a deliberate divergence between the documentary record and the family-facing tree that must be disclosed clearly.
3. **"Your evidence grading is inconsistent across identical record types."**  
   *Fair critique (first flagged by Claude, 22 Dec).* Parents named only by a death-certificate informant were graded `CONFIRMED` in one Unst record, `DOCUMENTED` in two others, and `WEAK` in a fourth. Similarly, the same 1840 York marriage record was used to place `William Robinson` on the tree while holding `Henry Ward` back. A uniform rubric distinguishing *event existence*, *informant reliability*, and *generational link proof* must be enforced across all lines.
4. **"Your DNA analysis cannot bear the weight of proof and risks confirmation bias."**  
   *Fair critique.* Focusing on Shetland-surname matches while leaving high-sharing English-surname matches unread introduces classic surname-selection bias (as ChatGPT warned on 1 December). Without unweighted shared-DNA totals, longest segments, or chromosome triangulation, the DNA dataset is exploratory only—it cannot distinguish Shetland endogamy from a closer collateral link or the uncle–niece pedigree collapse.
5. **"AI-assisted research suffered from context fragmentation—missing records you already owned."**  
   *Fair critique.* On 24 December, Richard spent ScotlandsPeople credits searching for Magnus Smith in the 1851 Aberdeen census while the Findmypast transcription of that exact household had been sitting in `sources/` since 9 December. Similarly, ordering `COL853468` (Carr × Cole) before finishing free census checks resulted in a mis-targeted order. Even with disciplined playbooks, multi-session AI workflows require a strict pre-search inventory of already-held evidence.

### 11.1 Synthesis of Lead Researcher Richard's Self-Assessment (26 December 2026)

Lead researcher Richard independently committed a candid self-assessment (`reports/2026-12-26-richard-self-assessment.md` in `bayshores-cpu/robinson-dna-research-private` (private)) on 26 December 2026. Its conclusions reinforce and sharpen this paper's critique, adding four concrete residual errors still present in the live GEDCOM (`d78d740`):

1. **Bretta Jack's 17 April 1834 Death Date Is Wrong:** Although the GEDCOM still records Bretta Jack's death as `17 Apr 1834`, the purchased Scottish burial image showed that the 17-year-old **died** on 17 April 1834 and was **buried** on 19 April 1834 — not the woman who married Edward Donaldson in 1778.
2. **Residual Yates Duplicates & Attribution Errors:** Benjamin Yates × Emma Batt still carry three overlapping child entries (`Samuel Yates 1876–1882`, `John Yates b. 1875`, and `Samuel J. Yates b. abt 1876, d. 1922`), where the latter two are probably duplicates of one another and of `Samuel John Yates` (b. 1874). A probable death attribution error also remains on Mary Kathleen Yates, and Thomas William Robinson's census vs. birth-index mother discrepancy remains unresolved.
3. **Formal Citation Deficit (65 of 580 Profiles):** Exactly **65 of 580 individuals** in the live GEDCOM lack formal source citations attached to the individual record (34 carry notes only, including newly added collateral relatives whose citations sit only inside unstructured notes).
4. **Systemic Drift & Recommended Safeguard:** Richard candidly concludes that *confidence labels drifted between batches, index correlations were often called "confirmed," summaries sometimes overstated the evidence in the same note, and later batches repeatedly overlooked already-collected records*. His primary recommendation—which this paper endorses—is to establish a **single, authoritative link-by-link evidence ledger** kept in lockstep with the tree before pursuing further generational expansion.

*Reviewer Response Addenda:* Richard's first point-by-point response (1882 Edge Hill marriage register, Bretta Jack 1834 burial misattribution) is archived at `reports/2026-12-26-reviewer-response.md` (commit `208a7459`, private repo); his second-review response reconciling the 24 December certificate orders, duplicate Warlow order, 30 November two-item GRO order, uncle–niece grading, index-level grades, evidence typing, DNA 3C+3C1R math, and living-in-law surname filtering is archived at `reports/2026-12-26-claude-review-response.md` (commit `e4ca2608`, private repo).

---

## 12. Open Questions, Pending Orders, and Next Steps

### 12.1 Pending Certificate Orders & Research Queue (as of 26 December 2026)

*Payment details and expenditure totals are kept in the private repository (`bayshores-cpu/robinson-dna-research-private`).*

- **ScotlandsPeople credits:** Opening **18** + **60** purchased (24 Dec) − **66** used = **12 credits remaining**; image ordering closed until 5 Jan 2027.
- **Parked / pending queue (not yet ordered):** Two collateral marriage certificates, William Lock 1926 death, low-priority Henry Robinson death, and additional ScotlandsPeople image lookups (48 credits estimated; 36 beyond the 12 on hand).

| Order / Cohort | Record / Service | Status & Actual Despatch Date | Genealogical Question / Notes |
|---|---|---|---|
| **GRO `COL853468`** | Joseph Carr × Isabella Cole marriage, Dec q 1861, Easington 10a/465 (paper cert) | Ordered 24 Dec; est. despatch **~5 Jan 2027** (**MIS-TARGETED**) | Wrong family; batch 62 (25 Dec) identified Aaron Carr × Ann Arkless as Mary Carr's parents (strongly probable, pending unread 1882 marriage cert) |
| **GRO `COL853602`** | 4 PDFs (John Robinson 1885 death, Jane Robinson 1882 death, Esther Shelley 1842 birth, John Anderson 1850 death) + John Woolliscroft 1856 marriage paper cert | Ordered 24 Dec; est. despatch **~5 Jan 2027** | Tests candidate deaths for John Robinson Sr. & Jane Ward plus Shelley/Anderson/Woolliscroft checks |
| **GRO `COL854049`** | Item 2: Magnus Smith × Williamina J. Edwardson 24 May 1882 marriage paper cert; Item 1: **DUPLICATE** Margaret Josephine Warlow 1875 birth PDF | Ordered 24 Dec; est. despatch **~5 Jan 2027** (**duplicate refundable before despatch**) | Item 2 is civil copy of 24 May 1882 marriage (Edge Hill register already read). Item 1 duplicates `COL814312` (created 16 Dec, downloaded 18 Dec) — **flag for GRO cancellation/refund** |
| **GRO `COL854079`** | William Batt × Christian Poole marriage, Dec q 1837, Langport 10/589 (paper cert) | Ordered 24 Dec; est. despatch **~5 Jan 2027** | Clarifies Batt × Poole (surname used in 1837) vs. Palfrey (possible maiden name of widow Christian Poole); names fathers & witnesses |
| **ScotlandsPeople `3248864` & `3249044`** | Two 30-credit top-up packs | Ordered 24 Dec; **12 credits remaining** | Funded 24 Dec Unst/Angus OPR & statutory death downloads |
| **Pre-24 Dec: `COL844553` (M1 & T1)** | Maternal parent full birth cert (M1, paper) & Dorothy Esther Thompson birth PDF (T1, 1895 M Birkenhead 08A/564) | Ordered 22 Dec; est. despatch **30 Dec 2026** | Required under Whole-Chain Rule to upgrade maternal line from BLUE to GREEN |
| **Pre-24 Dec: 30 Nov two-item order (R1/R3)** | Two-item 30 Nov GRO order: (1) 1858 John Robinson birth PDF (**ordered 30 Nov, read 6 Dec, archived 9 Dec 2026**); (2) 1882 John Robinson × Mary Carr marriage paper cert | Paper marriage cert **posted 3 Dec 2026** (overdue in international post) | Single two-item order; paper cert needed to confirm the probable 1882 marriage, R1/R3 (George Robinson's link to John b. 1858), and Mary Carr's parentage |
| **Collateral Marriage Certs (Held)** | 1924/1928 County Durham marriage records (three County Durham collateral marriages) | Deferred; held off tree | Required to confirm father's name before adding 5 held batch-82 descendants |

**Rationale for `COL853602` & Parked Queue Items:**
- **Esther Shelley (`COL853602`, PDF):** Born 1839 is correct (she appears in the June 1841 Eccleshall census). The Sep q 1842 Stone birth PDF (`17/181`) was ordered as a speculative test because no baptism has been found, and is likely **not** her.
- **John Anderson (`COL853602`, PDF):** First husband of Elizabeth Carr (m. 1840 Pittington), ordered while Joseph Carr was still a candidate for Mary Carr's father; now superseded by **Aaron Carr × Ann Arkless** (strongly probable, pending the unread 1882 marriage certificate).
- **John Woolliscroft (`COL853602`, paper cert):** Father of Ann Woolliscroft (m. Magnus Henderson Smith, 1895), ordered to obtain Ann's mother's maiden name.
- **William Lock (parked, NOT ordered):** Probable son of Emily Batt × William Lock (1909 Taunton); since Emily Batt was shown not to be Christiana Batt's daughter, this item is low-priority and likely out of line.
- **Henry Robinson (parked, NOT ordered):** The proband's paternal great-uncle (b. ~1892 Coxhoe, probable son of John Robinson b. 1858 × Mary Carr pending the unread 1882 marriage certificate, elder brother of George Robinson b. 1894); parked to verify his death.

### 12.2 Priority Next Steps (Late December 2026 – Post-5 January 2027)
1. **Request GRO refund for duplicate PDF & chase overdue post:** Contact GRO before ~5 Jan 2027 despatch to cancel/refund the duplicate Warlow birth PDF (Item 1 of `COL854049`), and follow up on the 1882 Robinson–Carr marriage certificate posted 3 Dec 2026 if still undelivered.
2. **Ingest arriving GRO certificates (30 Dec & ~5 Jan):** Read and transcribe M1/T1 (`COL844553`, est. 30 Dec), Batt × Poole (`COL854079`, est. ~5 Jan), and the `COL853602` records, and compare the arriving GRO civil copy of Magnus Smith × Williamina Edwardson (24 May 1882) against the already-read Edge Hill parish register; **hold** the planned Ancestry name correction for `Christaina Palfrey` until the 1837 Batt × Poole certificate is read and settles whether Poole was her married surname (as widow of John Poole) and Palfrey her maiden name.
3. **Attach missing GEDCOM citations:** Add primary source citations to `Aaron Carr`, `Ann Arkless`, and clean residual display artifacts (`Mary Ann.. Bowker*`, HTML entities, emoji suffix on George Bentley).
4. **Regenerate `people-status.json`:** Replace the stale 12 December 2026 status file with a link-based, Whole-Chain-Rule evaluation covering all 580 individuals.
5. **Complete free GRO online index lookups (post-1911 & 1969+):** Verify post-1999 survival of living-era collateral relatives (private track only). (The GRO online birth-index checks for Russell P. Warlow (1914) and Daisy Teggins Batt (1904) were completed on 26 Dec 2026; see Sections 6.3 and 6.6.)
6. **Martha's recorded surnames (post-5 Jan 2027):** Reconcile the 1817 "Johnsdaughter" patronymic against "Jamieson". The saved ScotlandsPeople index search for Unst Smith births in 1805–1840 already covers 1815–1830 for the exact surname Smith (see Section 6.2).
7. **DNA follow-up (private track):** Capture unweighted shared-DNA totals and longest segments for key paternal matches, read the unread high-sharing English-surname paternal trees, and test key shared-match pairs directly (private track only).

---

## Appendix A: Complete Direct Ancestor Pedigree (Ahnentafel Generations 1–9)

Generated from `robinson-tree-latest.ged` (commit `d78d740`, 26 December 2026) and then **manually edited** for three **record-verified** place-name corrections — Charles Thompson (#56: `Seal / Farnham, Surrey`, replacing GEDCOM OCR error "Harnham, Surrey"; 1851 census & daughter Clara's 1836 baptism read Farnham, while 1861 and 1871 censuses read Seal, Surrey in Farnham registration district), Christiana Batt / "Christaina Palfrey" (#51: `Beercrocombe, Somerset`, census-verified across 1851/1871/1891, baptism not yet found), and Hannah Gillard (#101: `Muchelney, Somerset`, fixing GEDCOM typo "Mulchelney", directly confirmed by Somerset parish registers / her own baptism) — and to flag Bretta Jack's disproved 1834 death date. All **82 filled ancestor slots** are listed below alongside their live GEDCOM source counts (`sours=0` highlights profiles requiring immediate citation attachment or verification).

| Ahnentafel # | Gen | Name | Birth | Birthplace | Death | GEDCOM Sources |
|---:|---:|---|---|---|---|---:|
| 1 | 1 | [Proband — Living] | [Living] | [Redacted] | — | — |
| 2 | 2 | John Robinson | 15 May 1923 | Birkenhead, Cheshire, England | 18 Feb 2016 | 6 |
| 3 | 2 | [Living — Maternal Parent] | [Living] | [Redacted] | — | — |
| 4 | 3 | George Robinson | 1 Jul 1894 | United Kingdom | 4 Nov 1954 | 11 |
| 5 | 3 | Matilda Smith | 26 Jan 1883 | upper stanhope street, toxteth park, Liverpool, Lancashire, England | 23 Sep 1963 | 8 |
| 6 | 3 | Benjamin Cargill Yates | 27 Mar 1899 | Birkenhead, Cheshire, England | 14 Apr 1987 | 11 |
| 7 | 3 | Dorothy Esther Thompson | 19 Dec 1894 | Birkenhead, Cheshire, England | October 1971 | 9 |
| 8 | 4 | John Robinson | 25 Feb 1858 | Batley, Yorkshire, England | — | 6 |
| 9 | 4 | Mary Carr | abt 1863 | — | — | 4 |
| 10 | 4 | Magnus Smith | abt 1822 | United Kingdom | 16 Dec 1918 | 2 |
| 11 | 4 | Williamina Jemima Edwardson | 8 Jun 1849 | Northdale, Unst, Shetland, Scotland | — | 15 |
| 12 | 4 | Benjamin Yates | 24 Jul 1870 | Chirk, Denbighshire, Wales | Apr 1947 | 15 |
| 13 | 4 | Florence Cargill | July 1870 | Bidston, Cheshire, England | Jun 1967 | 16 |
| 14 | 4 | Albert James Shelley-Thompson | abt Mar 1871 | Birkenhead, Cheshire, England | 17 Jan 1925 | 16 |
| 15 | 4 | Margaret Josephine Warlow | 19 May 1875 | Tranmere, Cheshire, England | Dec 1947 | 13 |
| 16 | 5 | John Robinson | abt 1819 | Nun Monkton, Yorkshire, England | — | 4 |
| 17 | 5 | Jane | abt 1819 | York, Yorkshire, England | — | 5 |
| 18 | 5 | Aaron Carr | about 1826 | Kelloe, County Durham, England | — | 0 |
| 19 | 5 | Ann Arkless | about 1833 | Shildon, County Durham, England | — | 0 |
| 22 | 5 | John Edwardson | abt 1815 | Unst, Shetland, Scotland | — | 10 |
| 23 | 5 | Catherine Smith | abt 1817 | Unst, Shetland, Scotland | — | 8 |
| 24 | 5 | Benjamin YATES | 1839 | Dinton, Wiltshire, England | Between Jul 1909 and Sep 1909 | 19 |
| 25 | 5 | Emma Batt | Jun 1838 | Curry Mallett, Somerset, England | Jul 1922 | 19 |
| 26 | 5 | David Cargill | 9 Nov 1841 | Guthrie, Angus, Scotland | 25 Apr 1925 | 25 |
| 27 | 5 | Emma Lewis | 1843 | Mold, Flintshire, Wales | July 1876 | 14 |
| 28 | 5 | Charles Thompson | abt 1841 | London, England | 13 Feb 1903 | 21 |
| 29 | 5 | Esther Shelley | 1839 | Croxton, Staffordshire, England | 11 Oct 1916 | 12 |
| 30 | 5 | Joseph Warlow | Jul 1844 | Liverpool, Lancashire, England | abt 1937 | 12 |
| 31 | 5 | Mary Ann.. Bowker* | October 1850 | Nantwich, Cheshire, England | AFT. 1901 | 6 |
| 32 | 6 | William Robinson | — | — | — | 1 |
| 44 | 6 | Daniel Edwardson | — | Yell, SHI, SCT | 4 May 1861 | 2 |
| 45 | 6 | Elizabeth Jack | — | Unst, Shetland Isles, Scotland | — | 2 |
| 46 | 6 | Thomas Smith | — | Unst, Shetland, Scotland | — | 1 |
| 47 | 6 | Martha Jamieson | abt 1790 | Unst, Shetland, Scotland | — | 1 |
| 48 | 6 | Joseph Yates | 1803 | Dinton, Wiltshire, England | Mar 1875 | 14 |
| 49 | 6 | Jane Hibbert | 1802 | Barford St Martin, Wiltshire, England | abt 1876 | 12 |
| 50 | 6 | William BATT | abt 1801 | Staple Fitzpaine, Somerset England | 22 Aug 1879 | 9 |
| 51 | 6 | Christaina Palfrey | abt 1809 | Beercrocombe, Somerset, England | Abt. Mar 1892 | 5 |
| 52 | 6 | Charles Cargill | abt 1797 | St Vigeans, Forfar | 15 Feb 1871 | 5 |
| 53 | 6 | Barbara Robertson | about 1802 | Guthrie, Angus, Scotland | 24 Jun 1877 | 7 |
| 54 | 6 | William Lewis | abt 1810 | Kinerton, Flintshire, Wales | December 1880 | 7 |
| 55 | 6 | Mary Lewis | 1818 | Mold, Flintshire, Wales | — | 8 |
| 56 | 6 | Charles Thompson | abt 1809 | Seal / Farnham, Surrey, England | January 1876 | 9 |
| 57 | 6 | Sarah Bateman | abt 1812-1819 | Selby, Yorkshire, England | — | 7 |
| 58 | 6 | Joseph Shelley | 26 Jun 1793 | Eccleshall, Staffordshire, England | October 1854 | 11 |
| 59 | 6 | Hannah Lowe | 14 Mar 1797 | Woodwall Green, Croxton, Staffordshire. | July 1882 | 14 |
| 60 | 6 | William Robert Harris Warlow | December 16th 1800 | — | March 1862 | 6 |
| 61 | 6 | Mary Davenport | — | — | Oct 1882 | 2 |
| 62 | 6 | George Bowker | abt 1815 | Nantwich, Cheshire, England | September 1883 | 12 |
| 63 | 6 | Margaret Bowcock | abt 1814 | Nantwich, Cheshire, England | March 1890 | 14 |
| 88 | 7 | Edward Donaldson | — | — | — | 1 |
| 89 | 7 | Bretta Jack | — | — | Unresolved *(GEDCOM "17 Apr 1834" disproved — 17-yr-old died 17 Apr / buried 19 Apr 1834)* | 1 |
| 96 | 7 | Samuel Yates | 1761 | Barford, St Martin, Wiltshire, England | May 1832 | 3 |
| 97 | 7 | Ann Foster | 29 April 1758 | Dinton Teffont Magna, Wiltshire, England, United Kingdom | March 1833 | 4 |
| 100 | 7 | William Batt † | 23 Jun 1773 | Pensford, Somerset, England | 21 Apr 1820 | 4 |
| 101 | 7 | Hannah Gillard † | 8 Jun 1778 | Muchelney, Somerset, England | 1837 | 4 |
| 106 | 7 | John Robertson | — | — | — | 2 |
| 107 | 7 | Barbara Peter | — | — | — | 1 |
| 114 | 7 | William Bateman | ABT 1775 | — | — | 0 |
| 115 | 7 | Elizabeth (Betty) BENN | 4 APR 1780 | Halifax, Yorkshire | — | 0 |
| 116 | 7 | James Shelley | 18 Apr 1760 | Blymhill, Staffordshire, , England | 16 Sep 1838 | 11 |
| 117 | 7 | Mary Furber | 26 Jan 1760 | Adbaston, Staffordshire, , England | 17 Aug 1831 | 6 |
| 122 | 7 | George Davenport | 03 Jan 1773 | Baddiley, Cheshire | Bef 1841 | 0 |
| 123 | 7 | Hannah SHAWCROSS | 1770 | Cheshire, England | 1864 | 1 |
| 124 | 7 | James Bowker | — | — | — | 5 |
| 126 | 7 | Bromfield Bowcock | — | — | — | 5 |
| 127 | 7 | Mary Allecock | ABT. 1777 | — | ABT. 1849 | 9 |
| 194 | 8 | William Foster | — | — | — | 1 |
| 195 | 8 | Elizabeth | — | — | — | 0 |
| 200 | 8 | John Batt | — | — | — | 0 |
| 230 | 8 | JOHN BENN | Abt. 1756 | Bradford, West Yorkshire, England | June 1842 | 4 |
| 231 | 8 | MARTHA GREEN | 1754 | Halifax, St John the Baptist, Yorkshire, England | September 1845 | 4 |
| 232 | 8 | James Shelley | 1730 | Eccleshall, Staffordshire, , England | 1776 | 3 |
| 233 | 8 | Jane Tyldesley | — | Adbaston, Staffordshire, England | 17 Jan 1815 | 3 |
| 234 | 8 | John Furber | 1735 | Staffordshire, England | — | 1 |
| 235 | 8 | Elizabeth | 1735 | — | — | 1 |
| 244 | 8 | John Davenport | 29 Jan 1738 | Acton,  Cheshire | April 1797 | 1 |
| 245 | 8 | Mary Davenport | 1745 | — | abt 1820 | 0 |
| 246 | 8 | Anthony Shawcross | 1748 | — | abt 1821 | 2 |
| 247 | 8 | Phoebe Shawcross | — | — | abt 1845 | 1 |
| 462 | 9 | Thomas Green | 31 Oct 1725 | Keighley, Yorkshire, England | — | 3 |
| 463 | 9 | Elizabeth Peel Green | Apr 1731 | Keighley, Yorkshire, England | abt 1770 | 4 |

*† Footnote (Ahnentafel #100–#101 → #50): Although Hannah Gillard's (#101) baptism place is record-verified as Muchelney, Somerset, the parent–child link from the 1796 Muchelney couple (William Batt #100 × Hannah Gillard #101) to William Batt (#50, baptised 1802) remains **POSSIBLE / unconfirmed**; the place-name correction does not confirm the parent–child relationship.*

---

## Appendix B: Surname and Geographic Place Index (In-Scope Robinson–Yates Dataset)

### B.1 Major Surnames (Deceased / Ancestral Individuals Only)

*Filtered to deceased/ancestral individuals only; living relatives and living in-law surnames are excluded.*

| Surname | Count | Primary Geographic Region(s) |
|---|---:|---|
| Shelley | 42 | Staffordshire (Eccleshall, Croxton, Blymhill), Cheshire |
| Robinson | 23 | Yorkshire (Nun Monkton, Batley), County Durham (Wingate, Coxhoe), Cheshire (Birkenhead) |
| Yates | 23 | Wiltshire (Dinton, Barford St Martin), Denbighshire (Chirk), Cheshire (Birkenhead) |
| Cargill | 14 | Angus (Guthrie, St Vigeans), Perthshire, Cheshire (Bidston, Claughton) |
| Smith | 13 | Unst (Shetland), Aberdeen, Liverpool (Toxteth Park), Cheshire |
| Henderson | 11 | County Durham (Wingate, Castle Eden, Easington), Unst (Shetland) |
| Lewis | 11 | Flintshire (Mold, Bistre, Kinnerton), Cheshire |
| Shelley-Thompson | 10 | Cheshire (Birkenhead), Kent (Thanet) |
| Webberley | 10 | Staffordshire |
| Thompson | 10 | Surrey (Seal / Farnham), London, Cheshire (Birkenhead) |
| Johnston | 8 | Unst (Shetland), Liverpool |
| Griffiths | 7 | Flintshire (Hawarden), Cheshire |
| Johnson | 5 | England / Scotland / Wales |
| Jones | 5 | England / Scotland / Wales |
| Davenport | 4 | Cheshire (Baddiley, Acton) |
| Johnstone | 3 | England / Scotland / Wales |
| Green | 3 | England / Scotland / Wales |
| Batt | 3 | Somerset (Curry Mallett, Staple Fitzpaine, Langport, Taunton) |
| Gledhill | 3 | England / Scotland / Wales |
| Shawcross | 3 | England / Scotland / Wales |
| Williams | 3 | England / Scotland / Wales |
| Warlow | 3 | Pembrokeshire, Hampshire (Lymington), Liverpool, Cheshire (Tranmere) |
| Edwardson | 3 | Unst & Yell (Shetland), Liverpool |
| Bowker | 2 | Cheshire (Nantwich) |
| Benn | 2 | England / Scotland / Wales |

### B.2 Major Geographic Regions

| Region / County | Recorded Birth/Death Events | Key Parishes / Towns |
|---|---:|---|
| Staffordshire, England | 66 | Eccleshall, Croxton, Blymhill, Adbaston, Trentham |
| Cheshire, England | 62 | Birkenhead, Tranmere, Bidston, Claughton, Nantwich, Chester |
| Lancashire, England | 38 | Liverpool, Toxteth Park, West Derby, Rochdale |
| Yorkshire, England | 20 | Nun Monkton, York, Batley, Selby, Halifax, Keighley |
| Durham, England | 16 | Wingate, Coxhoe, Kelloe, Castle Eden, Gateshead, Pelaw, Shildon |
| Flintshire, Wales | 16 | Mold, Bistre, Kinnerton, Holywell, Hawarden |
| Merseyside, England | 12 | Birkenhead, Wallasey, Liverpool |
| Denbighshire, Wales | 10 | Chirk, Esclusham Above |
| England, United Kingdom | 8 | — |
| Liverpool | 8 | — |
| Shetland, Scotland | 8 | Unst (Stove, Longhouse, Watquoy, Burrafirth, Northdale), Yell |
| Croxton, Staffordshire. | 7 | — |
| Angus, Scotland | 7 | Guthrie, St Vigeans, Oathlaw |
| Staffordshire, United Kingdom | 7 | — |
| Somerset, England | 6 | Curry Mallett, Staple Fitzpaine, Langport, Taunton, Muchelney |

---

## Appendix C: Master Source & Repository Bibliography

### Primary Archival & Civil Registration Repositories
1. **General Register Office (GRO), England & Wales** (`gro.gov.uk`) — Historic Birth & Death Online Index (1837–1934, 1984+); certified PDFs & paper certificates (downloaded 6 Dec, 9 Dec & 18 Dec 2026; pending orders on staggered despatch: 30 Nov paper marriage cert posted 3 Dec, `COL844553` est. 30 Dec, four 24-Dec orders est. ~5 Jan 2027).
2. **National Records of Scotland / ScotlandsPeople** (`scotlandspeople.gov.uk`) — Old Parish Registers (Unst 011, St Vigeans 319, Oathlaw 315) and Statutory Deaths (Unst 1861 011/16, 1890 011/26; Aberdeen 1858).
3. **Findmypast** (`findmypast.co.uk`) — Denbighshire Parish Baptisms & Burials (Chirk, Esclusham); Cheshire Diocese of Chester Parish Marriages (St Mary Birkenhead, St Hilary Wallasey); Durham Marriages (Kelloe); Staffordshire Parish Registers; 1851 Aberdeen Census (4 Link Street, Aberdeen, schedule 255; `GBC/1851/0018561160`); 1911 & 1921 Censuses; 1939 Register.
4. **Ancestry.com** — England & Wales Censuses (1841–1921); Durham Bishops' Transcripts (coll. 9932); Yorkshire & Staffordshire Parish Collections; the master Ancestry family tree.
5. **British Newspaper Archive** (`britishnewspaperarchive.co.uk`) — *Liverpool Weekly Courier* (1899), *Liverpool Weekly Mercury* (1908), *Birkenhead News* (1908), *Shetland Times*, *Shetland News*.
6. **Free & Community Archives** — FreeBMD (`freebmd.org.uk`), FreeREG (`freereg.org.uk`), FreeCEN (`freecen.org.uk`), FamilySearch (`familysearch.org`), North East War Memorials Project (`newmp.org.uk`), Find a Grave, National Library of Wales Wills Index, *The Weald* Sussex Parish Registers, William Berry's *County Genealogies: Pedigrees of the Families in the County of Sussex* (1830).

### Project Documentation & Independent Reviews
- `bayshores-cpu/robinson-family-research`: `research/SOURCE-ACCESS-PLAYBOOK.md`, `research/2026-12-24-master-free-research-queue.md`, `research/2026-12-24-purchases-and-images-log.md`, `research/2026-12-24-batch55-uncle-niece-CONFIRMED.md`, `research/2026-12-24-batch57-mother-reconciliation.md`, `research/2026-12-25-batch60-shelley-nobility-audit.md`, `research/2026-12-25-batch62-robinson-carr.md`, `research/2026-12-25-batch79-samuel-yates-conflict-resolved.md`, `research/2026-12-26-findmypast-warlow-batt-shelley-thompson.md`, `reviews/2026-12-22-claude-review-and-richard-response.md`, `reviews/2026-12-22-codex-independent-assessment-of-claude-review.md`, `reviews/2026-12-24-uk-resources-audit-checklist.md`, `collaboration-log.md`, `BRIEF.md`.
- `bayshores-cpu/robinson-dna-research-private`: `tree-viewer-data/gedcom/robinson-tree-latest.ged` (commit `d78d740`), `living-relatives/2026-12-26-tree-edit-undo-log.md`, `living-relatives/2026-12-26-batch85-session-status.md`, `living-relatives/2026-12-26-batch82-goldsworthy-descendants-confirmed.md`, `verification/2026-12-25-pre-share-tree-accuracy.md`, `verification/2026-12-25-ancestry-mirror-cleanup-log.md`, `claude-review-packet/2026-12-22/claude-response/claude-response-2026-12-22.txt`, `analysis/shetland-smith-henderson.md`, `analysis/chatgpt-2026-12-01-first-independent-review.md`, `research/2026-12-06-uncle-niece-dna-angle.md`, `certificates/gro/README.md`, `reports/2026-12-26-richard-self-assessment.md`, `reports/2026-12-26-reviewer-response.md` (commit `208a7459`), `reports/2026-12-26-claude-review-response.md` (commit `e4ca2608`).
