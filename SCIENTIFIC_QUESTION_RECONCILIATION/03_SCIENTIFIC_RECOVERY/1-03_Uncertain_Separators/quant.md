# Quantitative evidence for separator differences

**Finding.** In the frozen transcription test, uncertain separators were crossed much more often. The primary direct pixel check also found narrower gaps on average at uncertain positions. The tests measure different things on the same manuscript. Neither measures a reader's division into words.

## URT-0 · saved joint reveal, attempt 4

The conservative ZL3b-n screen kept 2,954 of 3,885 P0 loci. It excluded 931 with disallowed constructs, including unresolved readings. It erased periods and commas before learning 64 byte-pair encoding (BPE) merges. Lines and the 503 drawing breaks stayed uncrossable. A crossing means that a learned span includes characters on both sides of an original separator. Counts refer to **positions**, not distinct forms or independent passages.

| Quantity | Saved evidence and retrospective arithmetic | Interpretation |
|---|---|---|
| Certain (period) | 527 / 20,100 = 2.6219% | Some were crossed. |
| Uncertain (comma) | 388 / 1,812 = 21.4128% | Most still went uncrossed. |
| Uncertain minus certain | +18.7909 percentage points (pp), 95% quire-bootstrap interval +9.7175 to +21.8914 pp, 1,500 draws | The lower endpoint exceeds zero. This interval belongs to the difference. |
| Uncertain / certain | 8.1669× | Exceeds the frozen 2× minimum. This is a rate ratio. |
| Random-position control | 50 saved replicates, 95th percentile −0.6232 pp | Same separator count placed at random within eligible segments. |
| Length-permutation control | 50 saved replicates, 95th percentile +0.2295 pp | Permuted token lengths with the character string preserved. The observed difference exceeds both cutoffs. |

| Arm | Frozen outcome | Why it stands |
|---|---|---|
| U1, edge versus whole-token order | **FAIL** | Pooled 4.870% versus 0.681% (+4.19 pp). The fully re-estimated physical-bifolio 95% interval was −2.53 to +1.18 pp. The consistency audit documented the displacement, found no artifact failure and did not establish its scientific cause. |
| U2, intermediate scale | **FAIL** | 64 merges on the full sample, 32 in crossfit and 16 qualifying leave-one-quire-out folds. Practical effect depth failed. |
| U3, separator crossing | **PASS** | All four frozen conditions passed. The ZL period/comma distinction predicts aggregate crossing propensity after label erasure. There was no RF replication gate. |
| Overall | **MIXED_UNIT_SENSITIVITY** | The stronger disposition required U1 plus another pass. No privileged scale was established and the historical transfer study remains inactive. |

Both U3 controls kept the ordered class sequence within each segment and reused the learned segmentation. They differ from the 199 whole-group shuffles in the [passage census](census.md). The U1 bootstrap re-estimated the vocabulary cap, entropies and shuffle corrections within draws. Its percentile interval need not contain the pooled estimate.

**Scope.** This is an in-sample contrast with the labels withheld from learning. It neither estimates out-of-sample predictive gain from adding those labels nor separates spacing from neighboring character patterns and editorial practice. It rules out treating the two classes as interchangeable for this endpoint. It supplies no basis for automatically joining commas, treating periods as lexical boundaries, or assigning historical functions to learned spans.

## Physical evidence · direction here is certain minus uncertain

| Evidence | Denominator and measurement | Effect and uncertainty | Limit |
|---|---|---|---|
| NOV26-R015 · published coordinate boxes | 22,227 junctures on 204 folios where both tokenizations split. Horizontal separation of third-party token boxes. | Box gap ranks the editorial classes with ROC AUC 0.905. Certain gaps tend to be wider. The Senior register supplies no AUC interval or class split for this total. | Coordinates are quantized, construction incompletely documented and selection conditional on another segmentation. AUC is a ranking measure, not the fraction of correctly identified historical boundaries. |
| NOV26-R015 · blind direct ink check | 286/300 retained across six folios after blind quality control. On 700-pixel-wide derivatives, 265 certain and 21 uncertain gaps. Only five folios retained both. | Pooled means 4.985 vs 3.143 px (+1.842). All five comparable folios positive. Equal-folio mean difference +1.713 px, reported permutation p = 0.021 one-sided and 0.066 two-sided. | Ink measured without labels, boxes still located the targets. Pooled and equal-folio summaries differ. Overlap, few uncertain observations and two-sided uncertainty limit generalization. |
| Same check · saved sensitivity | Vertical-overlap-only band, 259 certain and 21 uncertain. | 6.857 vs 6.571 px (+0.286), positive on 3/5. The two lowest saved threshold offsets (−30, −25) even reverse the pooled sign with changed eligibility. | Estimator dependence in the same images. These are stress checks, not new independent samples. |
| NOV26-R016 · scan projections | 171 single-page scans. 2,875/3,595 lines passed alignment using ZL certain anchors. 82,672 gaps ≥3 px informed the width fit. The target denominator was 1,635 measurable uncertain spaces. | Fitted widths near 0.25 and 1.47 line x-heights. About 25% of those uncertain positions lay in the wide class, reported 95% interval 22–28%. | Fit to visible gaps, conditional on line alignment and detection. The rounded estimate gives no exact numerator. Width membership does not classify words or imply that the rest are internal joins. |
| EER-S05 · scan alignment warning | Four deliberately anomalous pairs checked by two masked readers. At f35r.8 the archived 242 px came from the preceding row. Simone found the same shift on 6/2,441 rows in its own audit. | At f35r.8 the matched period averaged 24 native px and the intended comma 14 px. Across the four selected pairs the differences were +10, +12.5, +19 and +7 px. Conservative edge ranges admit either sign there and at f58r.41. In the separate 121-pair archive, omitting that one row moved the reported equal-quire contrast from +0.269 to +0.646 threshold units. | A prior correction only. One-row omission is a sensitivity check. The cited correction leaves affected aggregate results unrecomputed. Neither denominator estimates error in R015 or R016. |

**Conclusion.** The evidence supports a physical association at selected, alignable junctures. The native witness distances, the 700-pixel derivatives and the fitted x-height classes use different scales. Its size depends on how the gap is measured. Editorial uncertainty may itself reflect visual spacing or glyph familiarity. The evidence cannot establish a universal gap threshold, the cause of a particular blank or a maker's unit inventory.

### Provenance and checks

- The URT-0 preregistration, terminal patch and native reveal under `GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/` supply eligibility, gates and counts. In the reveal see `arm_payloads.U3.kind_payload.scientific_record`, `arm_adjudications` and `overall_disposition`. The active corpus retains the closeout, U1 audit and unit-ontology navigation.
- The November register and spacing audit report [Rozanova and Temerev §§3.4, 4.2, A.3](https://arxiv.org/abs/2608.17096). The [authors' archived CSVs](https://github.com/lrozanova/voynich-units/tree/956a7c4fc39981f4d116fa3f4edfccce6d065571/data/direct_pixel) supply the pixel summaries and sensitivity rows. The equal-folio p values are reported, not recomputed. See [Zhang and Sheng v2 §4.5](https://arxiv.org/html/2610.34499v2#S4.SS5), [Swarm P-L1-011](https://github.com/Ayan-Bandyopadhyay/voynich-swarm/blob/7d9903d095d486e98a11587cc13a193744285df4/experiments/P-L1-011/mubadala777/step.json) and [Simone C-001](https://github.com/thisisntjon/voynich/blob/50bf29c733a31eb5b6d17c064131e3479c9060ed/CORRECTIONS.md).
- Retrospective recovery only. `quant_check.py` checks the concatenated reveal, rates, ratio and recorded quantiles against saved counts and draws. Optional `--pixels` checks published CSV identities and reads out the retained sample and saved sensitivity rows. No training, scan measurement or new resampling. The final v0.1.4 implementation ZIP was missing from the URT-0 migration. The surviving joint reveal suffices for these checks.
