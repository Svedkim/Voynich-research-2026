# How local is the repertoire?

**The archive can distinguish some contexts without identifying a unique spatial unit.** A paragraph can share spellings with other writing on its page and help identify the page’s bifolio, even if the two leaves of that bifolio have little in common. These observations are compatible with several overlapping sources of locality.

| Comparison | What it controls | What remains open |
|---|---|---|
| [7A and 7B](stage7ab.md) | Remove the query paragraph and rank candidate blocks within broad manuscript strata. Compare text with format controls. | Both sides of the query leaf can contribute. Block membership, format and local repertoire covary. |
| [7C](stage7cd.md) | Match candidate budgets exactly. Test the same inventory in shuffled query order. | The authentic inventory can include nearby material. Equal slots do not equate every position, distance or layout feature. |
| [7D](stage7cd.md) | Exclude the entire query leaf. Compare the opposite leaf to another sheet’s matched candidate. | ZL exact 0.554878 and family 0.576036 are positive but below 0.580. Neither a uniform sheet-wide state nor zero cross-leaf sharing follows. |
| [OPEN03-P1 · Recovery 1-04](../1-04_Threshold_Misses/locality.md) | Compare disjoint portions of one paragraph with another paragraph on the same page, 178 queries on 33 bifolios. | Exact ZL 0.579029 [0.532292, 0.628124] missed 0.580 by 0.000971. RF 0.611876. Three-layer profiles 0.501020 and 0.516651. Distance and membership were not separated. |
| [N1 · Recovery 1-05](../1-05_Boundary_Robustness/n1.md) | Remove line edges from queries. Match source occurrences on line size, position and accumulated extent. | Across 379 cases and 14 pairs on 28 bifolios, macro accuracy was 0.656052–0.668590 in four strict/permissive views. Whole-locus exclusion retained zero ZL and nine RF cases. Both excluded views were unavailable. |

The two earlier recoveries are cited at their published scope. Their calculations were not repeated. The Stage 7C family comparison and the OPEN03 three-layer comparison use different definitions, populations and scoring. Their numerical difference cannot quantify how quickly repertoire information falls with distance.

## An additional archived comparison of scale

A separate Dropbox **Stage 8A locality ladder** record dated 24 July 2026 directly compares spatial scales. Its preregistration says unmerged. I found no corresponding result in the active v8.8.49 corpus. It is reported here as archival context only, separately from the exploratory Stage 8 experiments 1–6 and the suspended large design. It carries no additional independent weight or proposed change of authority.

There were 401 queries from 88 pages, 52 folios and 30 physical bifolios. Each candidate used one paragraph and 20 tokens. For each comparison the first-named candidate received one point for a feature win and half for a tie. The ten measures covered exact and family inventories. The study averaged 16 replicates per query, then weighted pages, folios and bifolios equally at their respective levels. A current-order neighbor excluded the partner leaf. A matched nonpartner excluded immediate neighbors.

| First versus second candidate | ZL | RF | Holm p | Frozen result |
|---|---:|---:|---:|---|
| Same page vs reverse side of same leaf | 0.568579 | 0.561616 | 0.000592 | Page tendency below practical gate |
| Reverse side vs present-order neighbor | 0.566753 | 0.566935 | 0.003852 | Same-leaf tendency below practical gate |
| Present-order neighbor vs partner leaf | 0.453819 | 0.454364 | 0.038620 | Partner tendency missed reverse practical and RF gates |
| Partner leaf vs matched same-quire nonpartner | 0.522802 | 0.531524 | 0.161064 | Statistical, practical and RF gates missed |

The original bifolio sign-flip analysis used one million assignments with Holm correction over four comparisons. H3 was two-sided, the others one-sided. Promotion required adjusted p <0.05, ZL ≥0.58 and RF ≥0.55 in the positive direction, support in at least three of four strata and consistent direction in both folds. H3’s reverse cutoffs were ZL ≤0.42 and RF ≤0.45. The frequency-sensitive H1 secondary score 0.581948 could not substitute for its primary. Preserve `NO_LOCALITY_SCALE_ESTABLISHED_AT_FROZEN_PRACTICAL_MAGNITUDE`.

These comparisons suggest local concentration. The partner tendency complicates a simple monotonic reading-distance account, and present order may differ from historical order. No scale was selected. See [archive aliases](archives.csv) Lpre.json, Eladder.json and Lreport.md for the preregistration, results and study report respectively.
