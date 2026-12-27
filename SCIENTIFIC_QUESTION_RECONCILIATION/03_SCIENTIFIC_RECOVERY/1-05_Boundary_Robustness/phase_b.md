# What survives a change of reading?

Phase B applied the original comparison designs to alternative readings of the same manuscript. **Both pre-interruption comparisons retained direction and practical scale across six views. The result for ordinary opening forms after the first interruption depended on the view.** Phase B included neither later OPEN transfer (BND4O) nor paragraph START transfer (BND2).

## Matched superiority in Phase B

Each cell gives **equal-bifolio superiority · targets / physical bifolios**. The original ZL primary intervals and promotion tests are in [the BND table](boundaries.md). The [complete Phase B extract](phase_b.csv) gives mapping counts, effect retention, 95% cluster intervals and deletion diagnostics for all 18 cells.

| Transcription and policy | Before first · BND1 | Before later · BND4S | After first · BND3 |
|---|---:|---:|---:|
| ZL strict | 0.743279 · 316/33 | 0.792823 · 56/16 | 0.633833 · 178/26 |
| ZL permissive | 0.652625 · 316/33 | 0.721018 · 56/16 | 0.625040 · 178/26 |
| ZL exclude ambiguous loci | 0.793322 · 110/27 | 0.708333 · 23/9 | **0.498192 · 67/18** |
| RF strict | 0.706270 · 316/33 | 0.752252 · 56/16 | 0.628259 · 175/26 |
| RF permissive | 0.693621 · 316/33 | 0.709484 · 56/16 | 0.588405 · 174/26 |
| RF exclude ambiguous loci | 0.695307 · 275/33 | 0.718584 · 53/16 | 0.619353 · 152/26 |

Strict joins across uncertain commas. Permissive splits there. Exclusion removes whole flagged loci before applying strict rules (see [the complete policy](n1.md)). The BND views project frozen target and control **loci and token ordinals** into each reading. A split can change the spelling or move the ordinal away from the marker. Retaining a target ID therefore does not guarantee preservation of its physical span. No new marker search, position matching or stable-intersection rescoring took place here.

### Where the result changes

- **BND1 and BND4S** both retain `STABLE_DIRECTION_AND_PRACTICAL_SCALE`. Every cell retained at least half the parent excess with no quire or section/hand reversal. ZL exclusion still leaves only 23 later STOP targets on nine bifolios. Its Phase B bifolio interval [0.449, 0.931] includes 0.50. Stability is a classification across views, with no requirement that every interval exclude chance.
- **BND3** retains `REPRESENTATION_OR_CLUSTERING_DEPENDENT`. Five views preserved direction and scale. ZL exclusion retained 67/178 targets (37.6%) and gave 0.498192 [0.380290, 0.609921]. Equal-quire and equal-section/hand summaries were 0.522663 and 0.613294. Recomputing the bifolio statistic after individual omissions gave 0.471925–0.539633 across nine quires and 0.478869–0.585538 across six section/hand groups. Omitting A, B, E, M or O, or B/H2, H/H2, H/H3 or P/H1, left estimates at or below 0.50. This view is executable and imprecise. It supplies no positive evidence for a reversal of the underlying effect.
- **Selection matters.** Within ZL, 110, 23 and 67 target identities respectively survive all three policies in table-column order. Within RF the corresponding counts are 275, 53 and 152. The last count is 152/175 of the RF strict roster. Changes in population, controls and representation cannot be separated from these results. The original plan supplied intersections without a common-target score. A high same-page sensitivity (0.705128 on just 13 targets and 24 links for BND3 ZL exclusion) averages a different subset by target. It cannot replace the primary comparison.

### Reading the rule

For these endpoints an executable view requires at least 25% of original targets and four physical bifolios. Relative to the historical strict parent, subtract 0.50 from each superiority before taking the retention ratio. These studies had only ZL parents, including for the RF projection. The rule requires positive direction in all executable views, at least 50% retention in five of six (all executable if fewer), and no prespecified higher-level deletion reversal. It differs from the historical BND promotion gates. For example, 0.588405 in RF permissive retains 66% of the parent excess.

Phase B groups target-level superiorities by page, bifolio, quire or section/hand, averages groups equally and reports percentile intervals from 5,000 resamples of groups. Deletions instead recompute the original equal-bifolio statistic. These intervals and the original studies' intervals come from different calculations. The [N1 table](n1.md) shows how the same distinction affects accuracy.

The underlying FAM2 paragraph, LO1 ordinary opening and TC1 terminal discrimination tasks were all stable across six views. Their respective AUC ranges were 0.931–0.939, 0.774–0.798 and 0.799–0.823. Each compares its own original classes. Strong classification of known positions cannot guarantee transfer to a resumption. SOB1 retained direction with magnitude sensitivity in its separate obstacle population.

### Record

The suite retains `PASS_PHASE_B_EXACT_PARENT_CORE_ROBUSTNESS_COMPLETE_8_STABLE_1_MAGNITUDE_SENSITIVE_2_REPRESENTATION_OR_CLUSTERING_DEPENDENT_NO_HISTORICAL_REWRITE`. All 11 ZL and five historical RF strict parent cells passed reproduction tolerance. Approximate surrogate patterns had already been seen. Those estimates remain quarantined. This internal check supplies no independent replication.

[phase_b.py](phase_b.py) verifies release hashes and extracts saved results only. See the v0.4 activation addendum, v0.4.1 results (views, endpoint synthesis, stable targets and scoring boundary), closeout and the original functions `token_at`, `boundary_endpoint`, `bootstrap_cluster` and `classify` in the [Phase B archive](archives.csv).
