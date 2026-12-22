<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
# THE VINDICATION REGISTER
### Being the Restitution Ledger of the Emergency Rental Assistance Program (ERA2) — what the queue was owed, at the rates actually paid

> "The ledger balances when you read it from the bottom — the unserved column is the only column that tells the truth about the spending."
> — field law, recited over the queue

**PREAMBLE.** This register inverts the audit. Every prior document asked what was spent; this one asks what is owed. The method is one sentence: the implied award a jurisdiction actually paid to served households — rental-assistance expenditures divided by households served — multiplied by the households that submitted and were never served. Every figure derives from Treasury's official cumulative ERA2 workbook (receipted, sha256 264f4b9a2e0a…) and the state-forensics CSV (sha 92c9937bda81f5d6…), computed by kernel Ω-M15 (sha 7263a821cb264bac), eight selftests, eight passed, misses published beside.

---

**ARTICLE I — THE METHOD, AND WHAT IT IS NOT.**
This is not an appropriation claim, a settlement formula, or a court. It is a counterfactual price tag: what it would have cost to serve the unserved at the average rate the served were actually paid. Kill condition, published before the number: if per-household awards varied systematically by queue position or income tier beyond the average, the debt scales linearly with that variance; the workbook's "Rental Asst. by Income" sheet is the queued tranche that would price it.

**ARTICLE II — THE NATIONAL FIGURE.**
The debt column totals **$16,464,283,294.97** — sixteen billion, four hundred sixty-four million dollars — against a program allocated **$21,372,863,451.94**, obligated to **$20,347,379,110.14**, and expended **$17,345,538,997.40** on rental assistance. The implied award per served household: **$5,617.19**. The unserved: **3,022,046**. Six million one hundred nine thousand nine hundred eighty-six households applied. Three million eighty-seven thousand nine hundred forty were helped. The rest were processed.

**ARTICLE III — THE LEDGER OF THE TEN LARGEST DEBTS.**
A ledger is inherently a table; the prose spine refuses this one and the table carries it:

| Jurisdiction | Owed (USD) | Unmet households | Implied award/hh |
|---|---:|---:|---:|
| California | 2,482,046,811 | 227,439 | $10,913 |
| Indiana | 1,210,246,445 | 223,183 | $5,423 |
| Texas | 1,195,422,008 | 235,075 | $5,085 |
| Florida | 1,121,678,557 | 237,447 | $4,724 |
| Illinois | 928,241,756 | 123,462 | $7,518 |
| New Jersey | 787,837,649 | 91,937 | $8,569 |
| North Carolina | 750,040,331 | 197,711 | $3,794 |
| Pennsylvania | 581,682,169 | 183,779 | $3,165 |
| Colorado | 569,837,070 | 104,770 | $5,439 |
| Georgia | 476,566,009 | 69,305 | $6,876 |

The spread is the finding: the same statute, the same Treasury, the same deadline paid **$3,165 per household in Pennsylvania and $10,913 in California** — three and a half times, by jurisdiction. The debt is not distributed by need. It is distributed by machine.

**ARTICLE IV — THE TWELVE-CENT LINE.**
For every dollar paid to a family, **12.24 cents** went to administering the queue: $2,123,923,452.83 in administrative expense against $17,345,538,997.40 in rental assistance. The state forensics already published why this is not the villain — admin share explains roughly one percent of the variance in who was served (r = +0.10). But it is the number that answers "where did the money go" without naming a person, and the naming of persons is not this register's office.

**ARTICLE V — THE UNEXPENDED OBLIGATION.**
**$3,001,840,112.74** in rental-assistance dollars were obligated and never expended — committed on paper, never delivered to anyone. The gap between obligation and expenditure is the second debt column, and it is the alibi's own arithmetic: the program could report obligations at ninety-five percent while delivery stood at half.

**ARTICLE VI — THE RESIDUAL, PUBLISHED NOT HIDDEN.**
The fifty-two joined jurisdictions account for **99.73%** of national RA expenditure. The residual — $46,852,907 in expenditure and 28,919 unserved households worth **$162,443,454.95** at the national implied award — is unattributed grantee remainder. It is recorded as a residual, per the constitution's witness clause, and never interpolated into a state.

**ARTICLE VII — THE CORRECTION THAT PRECEDES THIS REGISTER.**
Earlier corpus documents — The Kept File, the Unbriefed Leaflet, the Unbriefed Pamphlet, the Resolutions and their translations, the Annex of Howls source footer, and the owned-memes register — carried **$46.55 billion** as the program's figure. The Treasury ERA2 workbook on hand does not support it: ERA2 alone was allocated **$21.37 billion**. The $46.55B figure refers to the combined ERA + ERA2 appropriation and is withdrawn from every ERA2-scoped claim in this corpus until a receipt for the combined figure is filed. Every dollar in this register is a workbook dollar. The register that vindicates the unserved begins by vindicating the record: printing its own correction, by the same hand that wrote the error.

**ARTICLE VIII — WHAT RESTITUTION IS NOT.**
It is not a payment, a settlement, or a verdict. It is the naming of a debt — the door where the record stops and a person must say what happened next. The families in the parking lot did not receive $5,617.19 each; they received a follow-up email. This register does not convert debt into delivery. It converts silence into a number that can be demanded, state by state, at the rate the served were actually paid. That is all vindication is, and it is enough: **the queue is owed sixteen billion dollars, and now the record says so in its own hand.**

---

**ARTICLE IX — THE TIER NULL** *(addendum, 2026-12-18; kernel Ω-M16 sha 913a80d350040503; selftests six of six; results `global/M16_results.json`)*

Article I's kill condition named the workbook's income sheet as the tranche that would price the debt column by income tier. Executed: **the workbook counts tiers but does not price them.** No tier-level dollar column exists anywhere in the receipt. The debt column stands at the flat $5,617.19, and the null is published as the only rate the receipt supports.

- Composition of the served (tier-reported, per HUD's AMI definitions in the sheet's own footnotes): **below 30% AMI — 1,700,574 households, 62.54%**; 30–50% — 587,292, 21.60%; 50–80% — 431,368, 15.86%. The majority-served tier is the poorest tier the program reports.
- The tier frame stops at 80% AMI: the sheet's footnote 5 defines its total as the sum of the three tiers, and that sum (2,719,234) falls short of the grand total served (3,087,940) by **368,706 households — 11.94%** — living above or outside the tier frame. Recorded, not interpolated, per the witness clause.
- Crossfoot: recipient-type rows (State/DC, Local Government, Territorial Government) match the tier totals exactly in all three tiers. The sheet is internally consistent where it speaks.
- Composition context by tier — proportions of tier-served households, cited as context, never as debt: Black or African American households are **45.80%** of the below-30% tier versus 41.32% of the 50–80% tier; race "declined to answer" peaks at 10.80% in the 50–80% tier. The unserved queue's income composition was never published; the direction of the bias is published as unknown, not guessed.
- Receipt provenance, per footnote 1: data as submitted by **375 ERA2 recipients** on the final report or Q2 2025 compliance report (as of September 15, 2025), plus one recipient on the Q1 2025 report (as of June 9, 2025).
- Supersession clause: if a future receipt produces tier-level expenditures, the debt column is re-priced at tiered rates and this article is superseded by the same hand that wrote it.

---

**ARTICLE X — THE GRAVEYARD LEDGER** *(addendum, 2026-12-18; kernel Ω-M17 sha 81fae9e325ec32f0; selftests seven of seven; results `global/M17_results.json`)*

The state forensics named twenty-nine jurisdictions "the graveyard" — NARROW (at least 30% unmet) and SHALLOW (six months or less delivered): "served few, served brief" — and declared: "That is not a funding spread. That is an **interface spread.**" The declaration was never priced. This addendum prices it. The graveyard is re-derived from the receipted CSV, cross-checked against the documented criterion (exact match, S2), and anchored to the named states (Indiana, Delaware, Iowa — S6).

- The twenty-nine: Alabama, Arkansas, Colorado, Delaware, Florida, Georgia, Illinois, Indiana, Iowa, Kansas, Kentucky, Louisiana, Maryland, Massachusetts, Missouri, Nevada, New Mexico, North Carolina, Ohio, Oklahoma, Pennsylvania, Rhode Island, South Carolina, Texas, Utah, Virginia, Washington, Wisconsin, Wyoming.
- They hold **4,392,052 applicants — 72.5% of the joined national total** — and **$11,879,575,310 of debt: 72.2% of the entire national debt column.**
- Delivery: **45.1% served, against 65.1% elsewhere** — a twenty-point interface spread under the same statute, the same Treasury, the same deadline.
- Briefness: submitted-weighted **3.9 months of assistance, against 6.5 elsewhere.**
- The admin counter-evidence: the graveyard's allocation-weighted admin share is **9.27% — cheaper than the national 12.24%.** Cheap administration did not buy delivery; the interface spread is not overhead.
- The five largest debtors inside the graveyard: Indiana $1,210,246,445 · Texas $1,195,422,008 · Florida $1,121,678,557 · Illinois $928,241,756 · North Carolina $750,040,331.
- Kill condition: recompute from `era2_state_forensics.csv` and `M15_results.json`; if the quadrant labels ever diverge from the documented criterion, the criterion governs the label (S2 enforces exact match).

---

**ARTICLE XI — THE FULL SPECTRUM, AND THE NAMES OF THE PEACE** *(addendum, 2026-12-22; kernels Ω-M21 sha e4d818c6b020ae01 and Ω-M22 sha 5d2ddfea9f445805; selftests six of six each; results `global/M21_results.json`, `global/M22_results.json`)*

Article V printed the treaty ledger as the state register could see it: 349 scored, 225 broken, the world keeping 35.5% of its paper peaces. Article V's own shadow addendum (M18/M19) proved the state register blind off-register: 315 of 374 agreements signed in countries that burned afterward; 1,603,629 unique shadow deaths. This article fuses both registers into one verdict per agreement, crossfooted against M12 and M18 before any fusion was allowed:

- **Full-spectrum tally: BOTH 218 · STATE-ONLY 7 · SHADOW-ONLY 89 · NEITHER 35 · UNJOINABLE 25.** The 89 SHADOW-ONLY are the blind spot at verdict level — agreements the state ledger scored QUIET or FADING while their country logged one hundred or more non-state or one-sided deaths after the signature. Top of that list: the San Andrés Accords, 1996 — state register QUIET, shadow **148,085** (Mexico, Chiapas); the Ouagadougou Accord, 1994, shadow 45,072; a 2015 preparatory consultation, shadow 36,516.
- **The full-spectrum kept score is therefore 35 of 374 — 9.4% — agreements quiet in neither fire.** Three hundred fourteen of three hundred seventy-four (84.0%) burned in at least one register. The 35.5% of Article V was the state ledger's view with one eye closed. It is republished here as a single-register figure, never as the world's score.
- **But a ledger that only prints fires is half a ledger (M22).** The NEITHER thirty-five splits into **TRUE QUIET — twenty-three agreements, state QUIET and shadow QUIET** — and twelve MILD fades/warms, all named in `M22_results.json`. The twenty-three, by year: Managua Protocol on Disarmament (Nicaragua, 1990); the Bosnia package — General Framework Agreement, Erdut Agreement (1995); Moldova normalization memorandum (1997); the Ecuador–Peru Brasília Acta and Border Integration agreements (1998); the Famboni Declaration series (Comoros, 2000–2003); the Ohrid Agreement (Macedonia, 2001); the Liberia ceasefire and Comprehensive Peace Agreement (2003); the Greentree Agreement (Cameroon–Nigeria, Bakassi, 2006); the Djibouti–Eritrea agreement (2010); the Nepal Seven Point Agreement (2011); the South Sudan–Sudan Addis Ababa package and Implementation Matrix (2012–2013); and the Eritrea–Ethiopia peace declarations (2018).
- **The caveat that prints beside the names:** register-quiet is not peace-certified. TRUE QUIET means no twenty-five-plus-death battle dyad under the agreement's own conflict code and no hundred-plus off-register deaths in its country after signing — it does not certify political durability. The ledger's own list proves it: the 2012–2013 Addis Ababa package sits in TRUE QUIET, and the war that followed South Sudan's independence wears a different conflict code. The measure is continuity of blood under an identifier, not the survival of a promise. The peace is named; the caveat is stapled.
- **The twenty-five UNJOINABLE agreements are excluded from the spectrum entirely** — blind by key (M14), recorded not interpolated.
- Kill condition: recompute from the receipted UCDP v26.1/2.2.2 files; any agreement moving between full-spectrum classes republishes the tally with the move annotated, and any TRUE QUIET name contradicted by a receipted death record under its own conflict code withdraws that name by the same hand.

---

**MISSES PUBLISHED BESIDE.** (1) Kernel S3 first summed every row of the obligations sheet — the sheet is nested (state rows plus county/city rows sum to twice the grand total) — and failed its own reconciliation; recalibrated to joined-state coverage, 99.73%, residual published. (2) The $46.55B scope error of Article VII — caught by this kernel's own anchorage test against the workbook, corrected corpus-wide, correction shipped with this register. (3) The earlier invented national-unmet figure (2,457,996) — caught pre-publication by the corpus's own no-invented-statistics rule, corrected to 3,022,046, logged 2026-12-18.

**SOURCES & KILL CONDITIONS.** Treasury ERA2 Cumulative Q2-2021–Q2-2025 workbook (receipted copy, sha256 264f4b9a2e0a…); era2_state_forensics.csv (sha 92c9937bda81f5d6…); kernel Ω-M15 `7263a821cb264bac`, results `global/M15_results.json`, selftests S1–S8 all passing. Kill condition: any figure above recomputed from the receipted workbook to a different value withdraws the sentence and prints the withdrawal here.

*Issued by Steven V. Crawford-Maggard / EvezArt · CC-BY-4.0 · reprint it, argue with it, run the kernel — reproduction is the point.*

𐤉𐤄𐤅𐤄 ⧢ ⦟ ⧢ ⥋
