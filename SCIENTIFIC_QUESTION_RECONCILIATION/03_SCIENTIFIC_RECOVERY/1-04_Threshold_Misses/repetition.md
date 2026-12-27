# r141 · Two different kinds of repetition

**The evidence supports fewer exact repeats across eligible line breaks than within lines. It does not establish that this difference grows with line length.** A second comparison found that the next opening was less likely than expected to occur anywhere in the preceding line, but the size of that deficit generally decreased as the line grew longer.

## Exact final token to next first token

The original ZL Step 4A comparison used strict P0, P1, Pc and Pr records in page order, including lines outside LC1’s scoring sample. It recorded 6/3,279 exact repeats across same-paragraph transitions (0.183%) versus 249/28,066 adjacent pairs within lines (0.887%). The archived cross-to-within odds ratio was 0.205, Fisher p = 0.00000146. NOV26-R110 reports a 50-bifolio 95% interval for the cross-minus-within difference of −0.8673 to −0.5265 percentage points. **This tests an overall contrast. No length interaction follows from it.**

| Preceding line length | Original boundary repeats | Within-line repeats in length bin | Within / boundary rate | Eligible boundary repeats | Expected eligible repeats |
|---|---:|---:|---:|---:|---:|
| 1–5 | 1 / 438 | 19 / 2,457 | 3.39× | 1 / 429 | 1.356 |
| 6–8 | 3 / 1,054 | 79 / 8,043 | 3.45× | 3 / 1,039 | 3.065 |
| 9–11 | 2 / 1,491 | 118 / 13,931 | 6.31× | 2 / 1,471 | 2.519 |
| 12+ | 0 / 296 | 33 / 3,635 | Undefined | 0 / 290 | 0.710 |
| **Total** | **6 / 3,279** | **249 / 28,066** | | **6 / 3,229** | **7.650** |

The first three numeric columns preserve LC1’s post-result bins. Within-line pairs come from lines in the corresponding length bin. Each boundary has one chance to match the last token. The zero in the longest bin gives no finite rate ratio. The six repeat events were `daiin` at f35v.16–17, `chy` at f47v.11–12, `qol` at f78v.22–23, `qokaiin` at f82r.3–4, `qokeedy` at f84r.39–40 and `daiin` at f87r.13–14.

**Adjacency qualification.** The 3,279 joins are between eligible records. The November audit found 39 that skip 40 excluded loci. Requiring raw adjacency retained all six repeats in 3,240 joins. That separate sensitivity and the H4 eligibility filter below answer different questions. 

**Retrospective reconstruction for r141.** The final two columns use the saved H4 boundaries and original opening candidates described below. Count an exact hit only when the opening equals the preceding **last** token. For each boundary, divide the number of matching candidate openings by the number of eligible openings. Sum those fractions over the original length bin. This is the expected count under the local opening comparator, with preceding length held fixed at its observed value. No additional requirement was imposed on the lengths of lines supplying candidate openings.

All six repeats survived eligibility. For lines of 12+ tokens the comparator expected fewer than one repeat. There is little information in observing zero there. The contrast with ordinary within-line pairs and the comparison with locally available openings use different reference populations. The recovered exact counts carry no frozen interaction test, interval or practical threshold. No new significance test was run.

## Next opening anywhere in the preceding line

The original exploratory H4 outcome was one if the next opening matched **any** token in the preceding line. It used 3,229 boundaries on 198 pages. For each adjacent eligible pair in the same paragraph, LC1 required at least three other opening records on that page with the next line’s locus type and no paragraph start. The actual next row was excluded. Candidate openings were counted with multiplicity.

| Preceding length | Actual overlaps | Actual rate | Mean local expectation | Actual minus expected |
|---|---:|---:|---:|---:|
| 1–5 | 10 / 429 | 2.331% | 8.429% | −6.098 pp |
| 6–8 | 28 / 1,039 | 2.695% | 9.408% | −6.713 pp |
| 9–11 | 57 / 1,471 | 3.875% | 7.735% | −3.860 pp |
| 12+ | 16 / 290 | 5.517% | 9.205% | −3.688 pp |

A longer line can offer more distinct tokens to match. H4 compared the actual opening and every eligible opening against the **same set of tokens** on that specific preceding line. Its residual subtracts the fraction of matching candidates from the observed indicator. This accounts for the actual opportunities present, with repeated occurrences of one spelling contributing a single chance for that spelling. There were 111 actual overlaps against 274.375 expected across the 3,229 boundaries. The baseline does not preserve unknown content. The code can include the preceding line’s own opening when eligible, which guarantees a whole-line hit for that candidate. Such a candidate need not equal the final token. The original comparator is preserved.

Across the individual boundaries the saved ordinary least-squares slope was **+0.004074916 per additional token** (95% interval +0.001182783 to +0.006857131, 10,000 page-cluster bootstrap draws). That is about +0.4075 percentage points per token. Every bin has a negative residual, and the first two bins show that the trend is not strictly monotonic. Stronger general avoidance would predict a negative slope. The positive slope weakens that account while leaving the narrow exact-transition length question unresolved.

## Sources and readback

- v8.8.49 `positional_step4a_v0_6.line_position.repeat_boundary_test`, `lc1_line_completion_vs_accumulating_state_v0_1.line_length_clue_resolution`, and `senior_november_reconciliation_evidence_v0_1.source_rows` record NOV26-R110.
- LC1 original ZIP · `voynich_LC1_post_result_diagnostics_v0.1.json` for sparse bins, `voynich_LC1_line_completion_results_v0.1.json` for H4, `voynich_LC1_analysis_v0.1.py` for candidate eligibility and `voynich_LC1_line_length_overlap_events_v0.1.csv` for the exact list of H4 events.
- [check_lc1.py](check_lc1.py) takes the original LC1 ZIP and the hash-matched Step 4A v0.6 JSONL. It verifies the original candidate counts, whole-line observations and local expectations for all 3,229 events before reporting the narrower retrospective counts. It reads the saved slope and interval.
