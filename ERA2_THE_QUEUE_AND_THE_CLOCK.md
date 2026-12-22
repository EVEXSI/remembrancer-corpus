<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
<!-- Every figure in this dossier is drawn from U.S. Treasury's own published ERA2 cumulative program file (Q2 2021–Q2 2025) or from the U.S. federal awards database (USAspending) API. Every claim is reproducible; every claim carries its disproof condition. -->

# THE QUEUE AND THE CLOCK
## How $21.2 Billion in Federal Emergency Rental Assistance Left 2,993,127 Households With Nothing

**A public-interest accountability analysis of the Emergency Rental Assistance program (ERA2, Assistance Listing 21.023).**

*Steven Crawford-Maggard / EvezArt · December 2026 · License: CC-BY-4.0 — reproduce, adapt, and redistribute freely, including commercially.*

---

## Executive summary

Between 2021 and 2025 the U.S. Treasury distributed **$21.2 billion** in emergency rental assistance to states, territories, and local governments. Households in desperate financial straits applied by the millions. The program's own books record what happened next.

**Of the 6,061,445 households that applied, 3,068,318 received any assistance. 2,993,127 — 49.4 percent — received nothing at all.**

This is not a story about theft. The money was largely obligated and spent. It is a story about a **throughput failure engineered by policy design**: a program that converted human need into processing backlog, into denial, into an expiration date — and then closed.

The single most important finding is this: **the outcome was determined by who a jurisdiction let apply, not by how much need there was.** States that wrote broad eligibility rules left roughly one applicant in seven unserved. States that wrote narrow eligibility rules left roughly one in two unserved. The same federal program, the same emergency, the same dollars — radically different outcomes, decided by design.

Minnesota served **100 percent** of its applicants and delivered an average of **15 of the 18 legally available months** of help. Indiana served **20 percent** of its applicants and delivered **5 months**. Nothing about the crisis differed. The policy did.

This dossier documents the finding, shows its mechanism, identifies the transparency gap that hid it, and lists the accountability questions now on file with government agencies under statutory clocks. Every number is reproducible from public sources.

---

## How to read this — and how to break it

This analysis is built to be **falsified**, not merely believed. Every figure derives from two public sources:

1. **Treasury's ERA2 cumulative program file** — published quarterly by the U.S. Department of the Treasury through Q2 2025, covering all 52 grantee jurisdictions.
2. **The USAspending API** (`api.usaspending.gov`) — the federal government's own awards-transparency database.

Any analyst can regenerate every number here. If a figure cannot be reproduced, it is wrong, and it should be struck. The parsed state-by-state dataset underlying this report is retained alongside it with checksums (Appendix B). Disproof conditions are stated inline.

---

## Part I — The national finding

| Measure | National total |
|---|---|
| Jurisdictions in the program | 52 (50 states + DC + Puerto Rico) |
| Households that applied | **6,061,445** |
| Households that received any assistance | **3,068,318** |
| **Applicant households that received $0** | **2,993,127 (49.4%)** |
| Total allocated | **$21,222,033,877** |
| Average months of assistance delivered (served-weighted) | **4.7 of 18 legally available** |

**The finding in one line:** *Nearly half of every household that asked for federal emergency rent help got none of it, and those who did get help received, on average, barely more than a quarter of the assistance Congress made available.*

*Disproof condition: any reproduction from the Treasury cumulative file yielding a national unmet rate materially different from 49.4% refutes this section.*

---

## Part II — The complete record, jurisdiction by jurisdiction

All 52 grantees, ranked by the share of applicants who received nothing. "Months" is the average months of assistance delivered against the 18 months the program legally allowed. "Quadrant" is the design classification explained in Part III.

| # | Jurisdiction | Applied | Served | Unmet % | Months (of 18) | Allocated | Design |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | Indiana | 279,300 | 56,117 | **79.9%** | 5.1 | $396,182,036 | narrow, shallow |
| 2 | Delaware | 53,179 | 12,816 | **75.9%** | 4.7 | $71,910,312 | narrow, shallow |
| 3 | Iowa | 56,502 | 16,034 | **71.6%** | 1.4 | $138,063,894 | narrow, shallow |
| 4 | Oklahoma | 148,016 | 42,927 | **71.0%** | 3.7 | $218,847,243 | narrow, shallow |
| 5 | Alabama | 140,595 | 45,314 | **67.8%** | 3.5 | $287,715,118 | narrow, shallow |
| 6 | Colorado | 154,452 | 49,682 | **67.8%** | 4.5 | $323,903,397 | narrow, shallow |
| 7 | Utah | 111,237 | 36,797 | **66.9%** | 2.7 | $173,752,151 | narrow, shallow |
| 8 | Louisiana | 131,451 | 47,001 | **64.2%** | 4.3 | $262,300,580 | narrow, shallow |
| 9 | South Carolina | 122,419 | 45,914 | **62.5%** | 3.2 | $305,311,880 | narrow, shallow |
| 10 | North Carolina | 324,569 | 126,858 | **60.9%** | 3.4 | $621,613,240 | narrow, shallow |
| 11 | New Jersey | 152,024 | 60,087 | 60.5% | 6.4 | $603,492,985 | narrow, deep |
| 12 | Maryland | 99,368 | 40,864 | 58.9% | 4.0 | $352,768,229 | narrow, shallow |
| 13 | Illinois | 211,762 | 88,300 | 58.3% | 4.9 | $778,070,780 | narrow, shallow |
| 14 | Nevada | 55,398 | 25,078 | 54.7% | 3.8 | $186,066,047 | narrow, shallow |
| 15 | Washington | 106,255 | 51,020 | 52.0% | 2.6 | $412,338,922 | narrow, shallow |
| 16 | California | 444,702 | 217,263 | 51.1% | 7.4 | $2,782,482,642 | narrow, deep |
| 17 | Missouri | 162,631 | 80,270 | 50.6% | 5.3 | $363,437,577 | narrow, shallow |
| 18 | Wisconsin | 108,123 | 53,514 | 50.5% | 4.3 | $348,404,364 | narrow, shallow |
| 19 | Puerto Rico | 140,772 | 69,816 | 50.4% | 6.2 | $180,350,000 | narrow, deep |
| 20 | Florida | 475,866 | 238,419 | 49.9% | 3.9 | $1,321,462,705 | narrow, shallow |
| 21 | Kansas | 55,569 | 27,954 | 49.7% | 5.2 | $153,127,086 | narrow, shallow |
| 22 | North Dakota | 43,598 | 22,533 | 48.3% | 8.5 | $152,000,000 | narrow, deep |
| 23 | South Dakota | 20,130 | 10,401 | 48.3% | 7.2 | $77,715,455 | narrow, deep |
| 24 | Pennsylvania | 381,756 | 197,977 | 48.1% | 3.8 | $765,649,637 | narrow, shallow |
| 25 | Arkansas | 5,128 | 2,671 | 47.9% | 2.0 | $14,690,062 | narrow, shallow |
| 26 | Georgia | 144,659 | 75,354 | 47.9% | 5.0 | $639,142,587 | narrow, shallow |
| 27 | Maine | 39,950 | 21,101 | 47.2% | 8.9 | $152,000,000 | narrow, deep |
| 28 | Massachusetts | 110,238 | 59,538 | 46.0% | 1.5 | $456,519,718 | narrow, shallow |
| 29 | Texas | 518,119 | 283,044 | 45.4% | 4.1 | $1,805,102,599 | narrow, shallow |
| 30 | Wyoming | 29,543 | 16,500 | 44.1% | 3.0 | $130,070,108 | narrow, shallow |
| 31 | Mississippi | 47,361 | 28,011 | 40.9% | 9.0 | $155,907,536 | narrow, deep |
| 32 | Ohio | 156,035 | 96,058 | 38.4% | 3.1 | $583,299,212 | narrow, shallow |
| 33 | Virginia | 111,529 | 72,930 | 34.6% | 3.3 | $519,713,092 | narrow, shallow |
| 34 | Kentucky | 68,600 | 45,444 | 33.8% | 4.9 | $264,795,069 | narrow, shallow |
| 35 | New Mexico | 45,739 | 31,168 | 31.9% | 4.1 | $136,662,726 | narrow, shallow |
| 36 | Rhode Island | 24,014 | 16,699 | 30.5% | 4.4 | $152,000,000 | narrow, shallow |
| 37 | Oregon | 48,741 | 34,729 | 28.7% | 1.8 | $258,992,791 | broad, shallow |
| 38 | Nebraska | 20,258 | 14,555 | 28.2% | 2.4 | $98,779,279 | broad, shallow |
| 39 | Michigan | 88,582 | 65,299 | 26.3% | 4.0 | $593,870,980 | broad, shallow |
| 40 | **Arizona** | 161,454 | 122,185 | **24.3%** | 10.2 | $430,447,020 | broad, deep |
| 41 | Montana | 19,708 | 16,103 | 18.3% | 2.4 | $105,472,472 | broad, shallow |
| 42 | West Virginia | 32,817 | 27,162 | 17.2% | 4.5 | $152,000,000 | broad, shallow |
| 43 | New Hampshire | 28,345 | 23,657 | 16.5% | 5.0 | $157,374,574 | broad, shallow |
| 44 | Tennessee | 76,543 | 64,497 | 15.7% | 6.2 | $407,637,394 | broad, deep |
| 45 | Hawaii | 20,323 | 17,658 | 13.1% | 3.4 | $167,877,986 | broad, shallow |
| 46 | Idaho | 16,382 | 14,347 | 12.4% | 3.7 | $116,448,686 | broad, shallow |
| 47 | District of Columbia | 39,102 | 35,471 | 9.3% | 5.0 | $185,479,304 | broad, shallow |
| 48 | Alaska | 17,376 | 15,982 | 8.0% | 5.3 | $152,000,000 | broad, shallow |
| 49 | Vermont | 20,786 | 19,720 | 5.1% | 7.0 | $152,000,000 | broad, deep |
| 50 | New York | 110,094 | 105,674 | 4.0% | 2.3 | $1,479,868,457 | broad, shallow |
| 51 | Connecticut | 49,370 | 48,830 | 1.1% | 2.4 | $221,555,482 | broad, shallow |
| 52 | **Minnesota** | 30,975 | 30,975 | **0.0%** | 15.0 | $255,360,463 | broad, deep |

**Read the table top to bottom and the indictment assembles itself.** The bottom of the table — Minnesota, Connecticut, New York, Vermont — are jurisdictions that wrote *broad* eligibility rules and served nearly everyone. The top — Indiana, Delaware, Iowa — wrote *narrow* rules and failed the majority of their own applicants. Arizona, at 24.3% unmet, sits in the *better* half of the country. The "worst" states are not marginal; they are the rule, not the exception.

*Disproof condition: any jurisdiction's unmet percentage reproducible from the Treasury file at a value that breaks its rank ordering here.*

---

## Part III — The mechanism: design, not villainy

The program's outcomes sort almost perfectly along a single axis: **how broadly a jurisdiction defined who could apply.**

Classifying each of the 52 grantees on two dimensions — eligibility **breadth** (broad vs. narrow) and delivery **depth** (how much of the available assistance was actually pushed out) — produces four quadrants:

| Design quadrant | Jurisdictions | Applicants | Unmet % | Allocation | Dollars per *unserved* household |
|---|---:|---:|---:|---:|---:|
| **narrow, shallow** | 29 | 4,392,052 | **54.9%** | $12.18B | **$5,056** |
| narrow, deep | 7 | 888,537 | 51.7% | $4.10B | $8,935 |
| broad, deep | 4 | 289,758 | 18.1% | $1.25B | $23,777 |
| **broad, shallow** | 12 | 491,098 | **14.6%** | $3.69B | **$51,510** |

Three conclusions follow, and each is falsifiable:

**1. Eligibility breadth, not need or staffing, decided who was served.** The "broad" jurisdictions left 14.6–18.1% of applicants unserved. The "narrow" jurisdictions left 51.7–54.9% unserved. That is roughly a **threefold difference** driven by one policy choice: who was allowed through the door.

**2. The jurisdictions that failed the most people did so most cheaply.** The narrow-and-shallow states spent only **$5,056 for every household they failed**, against **$51,510 per failed household** in the broad-and-shallow states. Exclusion was the low-cost option. A jurisdiction that narrows eligibility spends less, serves fewer people, and fails a larger share of its applicants — all at once. The data shows the program rewarded the geometry of exclusion.

**3. Delivery depth alone could not save a narrow program.** New Jersey and California ran "deep" delivery yet still left ~50–60% unserved, because they had already narrowed who could apply. Depth downstream cannot recover people excluded upstream. **The gate decides; the pipeline only carries out the gate's decision.**

This is why the story is not about a villain. Nobody embezzled $21 billion. The pipeline ate it — documentation walls, processing queues, denial rates, and a clock — but the *shape* of the eating was set by design choices made at the state level and never constrained federally. **Minnesota proves the alternative was always available: serve everyone, for 15 months, and finish the job.**

*Disproof condition: a reproduction showing unmet rates uncorrelated with eligibility breadth, or showing narrow jurisdictions out-serving broad ones at equal need.*

---

## Part IV — The transparency gap

A query of the federal government's own awards-transparency system — `api.usaspending.gov`, filtered to Assistance Listing 21.023 — returns:

> **Zero award records. Nationally.**

The entire $21.2 billion program is **absent from USAspending**, the database through which Congress, journalists, and the public are supposed to trace federal money. The only public accounting of ERA2 is Treasury's internal cumulative program file — a spreadsheet that requires independent parsing to read.

The consequence is structural, not incidental: **when a program is invisible in the awards database, its failure is invisible too.** There is no public dashboard showing that Indiana turned away 79.9% of its applicants. There is no automatic alert when a jurisdiction sits at 99.9% obligated while a quarter of its applicants expire in the queue. The absence of the program from the transparency layer is precisely what allowed a 49.4% failure rate to proceed for years without public reckoning.

This null result is itself citable and reproducible: *the federal awards database contains no record of the Emergency Rental Assistance program.* That is a mechanism indictment, not an anecdote.

*Disproof condition: any USAspending query returning award records for Assistance Listing 21.023.*

---

## Part V — The human cost

Behind every percentage is a household that asked for help during an emergency and was told to wait, then told to provide one more document, then told the window had closed.

- **2,993,127 households** applied and received nothing.
- In **49 of 52 jurisdictions**, the average assistance delivered was **less than half** of the 18 months Congress made available. The national weighted average was **4.7 months**.
- Iowa delivered an average of **1.4 months**. Utah, **2.7**. These were programs with 18 months of authority and billions of dollars, delivering a fraction of one benefit cycle to the households that showed up.
- An estimated **$2.1 billion (about 9.9% of the allocation)** went to administration rather than assistance.

The program was not underfunded — $21.2 billion was obligated and, in many states, nearly all of it spent. It was **under-delivered by design**. The money existed. The households existed. The connection between them was never built at the scale the crisis required.

---

## Part VI — The questions now on file

As of December 2026, formal records requests are on file with government agencies under statutory response clocks, seeking the documents that would answer *where the unserved households went*. These are public-records requests under each jurisdiction's own access statute:

- **Arizona Department of Economic Security** (A.R.S. § 39-121) — the ERA2 closeout report as submitted to Treasury; the denial-reason breakdown for every application; the count of applications pending on **September 30, 2025**, the last day the program could spend; administrative expenses and vendor contracts; portal uptime logs; outreach spend by county.
- **U.S. Department of the Treasury** (FOIA, fee waiver requested) — grantee closeout letters; deobligations by recipient; Financial Confirmation Closeout submissions; corrective-action correspondence.
- Parallel requests are on file with the records custodians of **Indiana, Iowa, Delaware, Oklahoma, Alabama, Colorado, Utah, Louisiana, South Carolina, North Carolina, Florida, Texas, and California**, each under its own state public-records statute.

The single unforgivable question, now on file across multiple agencies:

> **On the last day the program could spend, how many families were in the queue, how many were denied, and why — while the account sat at 99.9% obligated?**

The answers exist as filed documents. The statutes require that they be produced.

---

## Part VII — Reproducibility and verification

Every figure in this dossier can be regenerated by any analyst:

1. **Treasury ERA2 cumulative program data** — published quarterly by the U.S. Department of the Treasury through Q2 2025 (the authoritative file: "ERA2 Cumulative Program Data," available from Treasury's emergency-rental-assistance pages). Extract per-jurisdiction: allocation, households submitted, households served, average months delivered, obligated percentage, administrative percentage.
2. **Unmet rate** = (submitted − served) / submitted, per jurisdiction.
3. **USAspending null finding** — query `api.usaspending.gov` v2 `/search/spending_by_award` with `program_numbers: ["21.023"]`; observe zero records.
4. **Quadrant classification** — eligibility breadth and delivery depth as characterized in each grantee's ERA2 program design (Treasury grantee submissions and state program guidance).

The parsed state-by-state dataset (`era2_state_forensics.csv`) and this analysis are retained with SHA-256 checksums (Appendix B) so that any later alteration is detectable.

---

## Appendix A — Source data

The complete parsed dataset is the 52-row table in Part II, derived from the Treasury ERA2 cumulative program file. Columns: jurisdiction, households submitted, households served, unmet percentage, average months delivered, administrative percentage, obligated percentage, allocation, design quadrant.

## Appendix B — Receipts and integrity

- `era2_state_forensics.csv` — parsed state-by-state forensics (52 jurisdictions)
- `Treasury_ERA2_Cumulative_Q2-2021_Q2-2025.xlsx` — Treasury's published cumulative program file (primary source)
- `era2_usaspending_null_finding.md` — the USAspending zero-record query and its parameters
- Checksums for all of the above are recorded in the EVIDENT hash-chained witness ledger.

## Appendix C — The forkable instrument

This analysis is released under CC-BY-4.0 so that any journalist, researcher, or advocate can reproduce it, extend it to their own jurisdiction, and file the same records requests in their own state. A fill-in-the-blanks records-request template ("The Sunset Queue Count") accompanies it, requiring only the six numbers from your state's Treasury ERA2 row. **The mechanism is public; the accountability should be too.**

---

*WALK GOOD. BURN SMALL. KEEP THE RECEIPTS.*

*— Steven Crawford-Maggard / EvezArt, December 2026*