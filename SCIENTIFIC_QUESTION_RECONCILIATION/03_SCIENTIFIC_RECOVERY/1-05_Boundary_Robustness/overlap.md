# r120 · First and later interruptions on the same lines

**The archived OPEN comparison is available.** Across 25 lines with both kinds of scores, later targets rank 10.58 percentage points lower against their own matched controls. This is the saved full-sample descriptive result of MECH1-T1. Its uncertainty is unresolved. The difference between the two [BND primary estimates](boundaries.md) uses different populations and cannot answer this question.

## Paired evidence

| Scorer and source | Firsts = lines | Later targets (second + third) | Physical bifolios | First | Later | Later − first |
|---|---:|---:|---:|---:|---:|---:|
| LO1 OPEN · BND3 / BND4O, MECH1-T1 secondary | 25 | 34 (25 + 9) | 11 | 0.584776 | 0.478932 | **−0.105844** |
| TC1 STOP · BND1 / BND4S, retrospective only | 45 | 56 (45 + 11) | 16 | 0.797947 | 0.792609 | **−0.005338** |

Use the archived superiority of each target over its entire original control pool. Average all eligible later values on each line, subtract the first value on that line, average line differences within each physical bifolio, then weight bifolios equally. Nine OPEN lines and eleven STOP lines supply two later events each. Each such line contributes its first score once. Controls recur across targets, and lines share bifolios. No saved interval was identified for either full paired contrast. The original marginal intervals cannot substitute for paired uncertainty.

The OPEN difference reproduces the frozen MECH1-T1 secondary to numerical precision. The two component means and the analogous STOP summary are retrospective arithmetic. STOP uses the same line aggregation on all paired STOP records. Its small difference cannot establish equivalence. These scores measure form selection at observed interruptions. Neither estimates the probability of stopping or of a restart.

**A different question had a formal test.** The MECH1-T1 primary used the 19 lines on 8 bifolios where later resumed runs were longer on average. Run size counted ordinary tokens after the target until the next interruption or line end, excluding the target. The saved later-minus-first OPEN contrast was −0.112202, 95% bifolio bootstrap interval [−0.271726, +0.054762]. Four bifolios were negative, one positive and three tied. The estimate passed the −0.10 magnitude gate for first-index privilege, but the upper bound exceeded zero and negative one-sided sign p was 0.1875. The rival size rule required ≥+0.10, lower bound >0 and positive p <0.05 (observed 0.96875). **`INCONCLUSIVE_MECH1_T1`** stands. Realized run length is a downstream observation, distinct from independently measured space. This interval belongs only to those 19 lines.

## Population audit

An event key combines the full Step4A locus with *k*, the count of tokens preceding the marker. STOP uses one-based token *k* and OPEN zero-based token *k*. Step4A verifies that all BND1 and BND3 primary markers are the first recorded `<->` on their lines and every later ordinal agrees with the recorded order.

| Roster intersection | Shared target lines | Same interruption events | Shared physical bifolios |
|---|---:|---:|---:|
| BND1 / BND3 | 178 | 178 | 26 |
| BND4S / BND4O | 26 | 35 | 11 |
| BND1 / BND4S | 45 | 0 | 16 |
| BND3 / BND4O | 25 | 0 | 11 |
| BND1 / BND4O | 26 | 0 | 11 |
| BND3 / BND4S | 39 | 0 | 15 |

Every OPEN event also has a STOP observation on the opposite side. This overlap limits independence and establishes no coupling. All 56 later STOP observations have a scored first on their line. The sole unpaired later OPEN target, `f29v.8,+P0::b2::post0ord5`, remains in BND4O. The first post-marker token at `f29v.8,+P0@4` is `chcti`, with Step4B `three_layer_valid=False`.

**Comparability.** Each scorer uses its original position-specific controls. The control *lines* coincide for 56/56 STOP pairs and 27/34 OPEN pairs. All seven OPEN differences involve invalid Step4B control forms at the other ordinal. Even coincident control lines supply different positions. No pools were intersected or reselected. All 1,434 original BND1 links agree in Currier class despite the absence of that explicit matching requirement. Across complete rosters, saved scores agree exactly on the 97 TC1 and 39 LO1 control tokens observed at the same position in both respective studies.

| Paired roster | First links / unique control positions | Later links / unique control positions |
|---|---:|---:|
| OPEN | 98 / 76 | 122 / 90 |
| STOP | 161 / 132 | 194 / 153 |

## Reproduction

The corpus root `mech1_t1_capacity_vs_first_interruption_v0_1.source_records` holds `MECH1_T1_preregistration_v0.1_FROZEN` (outcome, population and sources), `MECH1_T1_results_v0.1` (primary and `secondary_nondecision.full_25_line_equal_bifolio_later_minus_first_matched_superiority`) and `MECH1_T1_closeout_v0.1`.

Run [check_overlap.py](check_overlap.py) with the four original ZIP paths in BND1, BND3, BND4O, BND4S order, followed by the Step4A v0.6 JSONL and Step4B v0.7 CSV paths. The script verifies the six hashes and checks target summaries against saved scores. It reads BND3 LO1 target results, frozen primary roster and external row scores, plus native target and mapping scores in the other three archives. Append `--pairs` to emit [every paired target ID and its values](same_line.csv). Those rows document repeated firsts. The summary averages later scores within line before aggregation.
