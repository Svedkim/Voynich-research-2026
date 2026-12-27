# Experiment 01 · Where differences fall in four-group matches

**Historical controls, 20 December 2026.** The earlier designs are superseded. Broad validation of v0.3.1 and application to the manuscript remain on hold. These exploratory methods studies used synthetic books and known writing samples. They add no new manuscript observations. Option A remains separate.

[Download the compact methods archive](Experiment_01_Methods.zip) · [Check the original archive identities](SOURCE_ARCHIVES.sha256)

## Why the controls changed

In the published 88-pair inventory, 72 four-group pairs differed. Of these, 44 differed in two groups (61.1%). The share of changed positions at an end was 29.9 percentage points higher for pairs differing in one group than for those differing in two. These are different measurements. The original layout of *Alice’s Adventures in Wonderland* came close to the gap (+30.2 points) with just 3.4% differing in two groups. In the redesigned pilot, synthetic book Concentrated 07 matched 61.1% after rounding with a gap of only +0.2 points. Both examples were selected for illustration.

| Stage and folder | Decision | Where to check inside the folder |
| --- | --- | --- |
| v0.1 design · EP1 | Defined the two directional controls and pilot roster. | Design PDF and `protocol.json` |
| v0.1 pilot · EP1pilot | Both controls passed in 0/8 ordinary and 8/8 concentrated books. The latter relied heavily on boundary markers. | `audit/regimes.csv`, `boundary_check.csv` |
| v0.2 pilot · EP2 | All 16 primary books supported both measurements in both directions. This established feasibility. | `sources.csv`, `decisions.csv` |
| v0.2 blind validation · V02 | The search kept 98.94% of planted pairs. At the largest dose, the book-level test detected only 6.5% of ordinary and 4.0% of concentrated books against an 80% target. The 3,200 versions came from 400 source books. Scorers saw opaque IDs and knew the benchmark and design. | `DESIGN.md`, `results/arms.csv`, `plants/retention.csv` |
| v0.3 pilot · V03 | Only the ordinary setting met all requirements. The other settings missed the intended dose, and concentrated books raised too many false alarms. | `results/decision.csv` |
| v0.3.1 targeted pilot · V031 | Four of six conditions passed across 48 source books. The safeguard blocked exchanges across accidentally merged families in this panel. Warnings persisted even with true family labels. | `results/decision.csv`, `results/family_summary.csv`, `results/reuse.csv` |

**Why passage reuse matters.** In the exploratory breakdown for synthetic book D11 with page preferences, the chosen pairs added 191 end differences. Their other partners at the same starts added 1,565, and the remaining comparisons removed 117. The net increase was 1,639. This is a concrete reason to distinguish the number of changed passages from the number of affected comparisons. It gives no estimate of the size of that effect in the manuscript.

## What is preserved

The compact ZIP contains the original designs and reports, including the illustrated PDFs, with selected decision, audit and diagnostic tables. Read the PDFs where the Markdown contains plot placeholders. The historical README files inside the individual folders describe the complete originals. Their replay instructions require those originals. Raw draw histories, generated books, software and large intermediate tables are outside this extract.

Each row of `CONTENTS.tsv` maps one retained file to its original archive member and SHA-256. All retained files were checked against their original manifests. Inside the ZIP, `SHA256SUMS` covers the extract. The separate `SOURCE_ARCHIVES.sha256` lists the six original ZIPs. No experiment was rerun during consolidation.
