# Which features must a generator reproduce together?

A model can approximate the manuscript’s **ratio** of repeat rates while writing more than three times too many immediate duplicates on both sides of the comparison. A separate set of eleven models fails even if we ignore this ratio altogether. Both findings come from rechecking archived v9.0 numbers. They constrain particular implementations. They leave historical meaning and method open.

A group here follows a transcription, usually strict ZL. A sheet is a physical bifolio. Question numbers refer to `scientific_question_reconciliation_v1_3.records`, including its current readings. CV numbers refer to `senior_postfreeze_current_scientific_view_v0_5.summary`. The records overlap.

## A near match hides two large misses

MGML1’s `L5_R24` passed 15 scalar checks in selection. In a separate development audit its median ratio of immediate repeat rates fell to 4.211, below the required 4.5–7. The other 14 scalar medians passed. Here are the components of the ratio, reconstructed from the twelve archived rates on the same layout.

| Adjacent exact repeats | Opportunities | Manuscript | Range over 12 runs | Run 4 |
|---|---:|---:|---:|---:|
| Within a line | 28,066 | 249 | 806–865 | 852 |
| Across lines on the same page | 3,782 | 6 | 20–37 | 20 |
| Within rate divided by across rate | | 5.592 | 3.099–5.741 | 5.741 |

Run 4, chosen here for its close fit, comes within 3% of the manuscript ratio. Its rates are 3.42 and 3.33 times the manuscript rates. **Every run overproduces immediate repeats on both measures, yet all twelve reproduce zero repeated within-line five-group types.** Three individual ratios lie in the target interval. The formal rule applied to the median. These counts diagnose the mismatch retrospectively and leave the original decision unchanged. None of ten development settings qualified for sealed evaluation.

**Check** · Multiply each rate by its opportunity count, yielding integers in all 24 cells. The layout gives 32,052 groups minus 3,986 lines and 3,986 lines minus 204 pages. Run numbers follow archive order. For run 4, (852/28,066) ÷ (20/3,782) = 5.7405. See r176–180, `mgml1_phase1_development_tuning_closeout_v0_1.development_program.independent_full_scorer_audit.record.summary` and `mgml1_phase1_branch_review_v0_1.real_corpus_metric_fidelity_audit.anti_verbatim`.

## Any two of three targets expose every Step 4D model

Eleven generators each received the manuscript’s page, line length, paragraph and regime layout for 30 draws. I rechecked all 88 family classifications against their normalized errors. A match allows up to one tolerance unit, partial up to two, failure above two. Even granting partial credit, the lists below never intersect.

| Target | Matches | Partial |
|---|---|---|
| Vocabulary size per 1,000 groups, share of forms occurring once, entropy | `pitman_yor_slot` | `dependent_slot` |
| Dependence between the last unit of a group and the first of its neighbour within a line | `boundary_kernel`, `boundary_bigram` | None |
| Previous-line advantage and within-versus-across paragraph similarity | `hierarchical_local` | `self_citation` |

For each pair of rows, seven models fail both and four fail one. The smallest achievable worst error in this set is 4.175 for rows 1+2, 3.614 for 1+3 and 3.415 for 2+3. This retrospective comparison survives dropping internal grammar, immediate-repeat and phrase tests. It establishes no universal tradeoff. Two copy models have seed-replay defects, though the November audit recovered every family classification.

**Check** · For each pair, take the greater of the two `normalized_error` values per model, then the smallest across models. Use `generative_tournament_step4d_v0_9.signature_family_matrix`. See r38, r349–350, CV-02, recovery 1-11 and `senior_november_reconciliation_evidence_v0_1` rows NOV26-R121/123/129. The July preference for a meaningful hybrid was withdrawn.

The local copy model illustrates the tradeoff. It matched the within-to-across paragraph ratio (1.926 versus 1.953) but produced just .0137 bits of dependence across adjacent groups versus .1734. The boundary model produced .1724 bits but essentially zero previous-line advantage (−.04 percentage points). See the same root’s `key_model_comparisons`.

A separate reconstructed Ou-style model, L8b, passed seven broad tests by majority but matched only one of the eight Step 4D families, internal form, which it inherited through genuine vocabulary. The classifier using the true Currier labels scored .810 on synthetic text versus .949 on the manuscript. All ten runs missed tolerance. See r273–274, `ou_statistical_turing_test_method_audit_and_crossbenchmark_v0_1`.

## Which patterns need explaining?

**Proximity without established direction.** Across 3,254 target lines the previous line covered 24.40% of groups within one edit versus 20.72% for older lines matched on length. The sheet-bootstrap 95% interval for the gain was 3.14–4.24 percentage points. Adjacent coverage was 25.25% within paragraphs versus 12.93% across. Two narrower controls put their entire intervals below their practical targets.

| Controlled contrast | Estimate and 95% interval in percentage points | Target |
|---|---:|---:|
| Past over future one-character advantage, 1,096 interior targets | −0.45 [−2.14, +1.22] | +2.00 |
| New first line over old final line as source for novel second-line forms, 411 boundaries | −0.86 [−1.99, +0.25] | +1.10 |

The exploratory forward effect used a different baseline and relations. The matched directional test covered strict ZL only. Exact predecessor advantage on 2,484 pairs was −.00252 against a shuffle mean of −.00277. Local change, sparse copying and more elaborate transformation remain possible. See r35–36, r83–84, r138–139, r346, CV-03, `stage8_small_experiment_sequence_v0_1`, `mu1_matched_directional_single_character_micro_update_v0_2` and `gm1_paragraph_local_state_reset_v0_1`.

**Context helps different tasks unequally.** In 17 matched pairs, exact inventories identified the authentic sheet 66.0% of the time in ZL. Actual order scored 1.70 points below shuffled order on the residual adjacency measure. This leaves local dependencies intact. A fixed two-symbol transition table lost .0426 bits per character to Currier conditioning and .0499 to page adaptation on its eligible subset. Longer histories alone lost ground. Only one architecture variant faced manuscript testing in that programme. See r74–76, r282–283, r287–288, `stage7c_length_balanced_adjacency_disambiguation_v0_1` and `ase5_4_result_M01_f6_04_manuscript_v0_1`.

**Edge effects need separate controls.** Before drawings, ending-like forms beat matched controls across six views at first and later interruptions. After first interruptions, opening superiority fell from .634 to .498 when ambiguous ZL loci were removed. At ordinary turns, requiring consecutive same-paragraph rows leaves six immediate repeats among 3,240 joins versus 8.24 expected from page-specific edge vocabularies with disjoint donors. This exploratory comparison gives little leverage on deliberate avoidance. Its denominator differs from MGML1’s 3,782. See r27, r185–186, r340–341, CV-14, `phaseB_core_robustness_results_v0_4_1` and the subsequent review’s `edges/Edges.md`.

**Practical implication.** Score both repeat rates alongside their ratio. Track whether a model can sustain abundant nearby relatives while avoiding excess exact duplicates. The absence of repeated five-group strings in 16,383 within-line windows offers little separation by itself. Nine of the eleven Step 4D models matched zero every time, and all included zero in their empirical ranges (r347).
