# Study "Hands": results of the single locked scoring run

**Date:** 25 December 2026. The run started at 11:41:51 Oslo (`run_start.txt`: "2026-12-25 11:41:51 CET") and wrote its output at 13:38 Oslo.
**Preregistration:** `STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md`, SHA-256 `a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2` (matches).
**Code addendum:** `addendum/STUDY_HANDS_ADDENDUM_v2_2026-12-25.md`, SHA-256 `cfcb3690…ac7e`. All 26 files in `SHA256SUMS_addendum_v2` check OK, as do all 8 files in `SHA256SUMS_v3`.
**Run outputs:** `hands_score_results.json` and `score_stdout.log` are byte-identical (SHA-256 `63faad0e…eedb8`). `score_stderr.log` is empty. Hashes are in `SHA256SUMS_run`.
**Status:** written on the box only. Not filed to GitHub or Dropbox. No code was rerun or edited. This summary only reads the run output and recomputes the decision rules by hand from the prereg text.

**Question-drift statement (§10):** this report answers the frozen question exactly as written in prereg §0. Nothing here changes the question, the outcomes, the thresholds, the cells, the families or the measures.

---

## 1. The frozen question

> **Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?**

The primary measures are M1 (facing advantage: facing-character score minus whole-pair score) and M2 (boundary drop: ordinary-join score minus turn score). M3 (h2) and M4 (word-length SD) are secondary and cannot by themselves make the answer YES. The two primary comparisons are Hand 1 herbal vs pharmaceutical and Hand 2 herbal vs biological. Δ is always the non-herbal cell minus the herbal cell.

**Confound disclosure (prereg §4.5, repeated as required).** Section goes together with layout (label columns and short lines on pharmaceutical pages, circular and radial text on biological pages), line length, the mix of label-like and paragraph lines, and quire position. So this study can say whether the measures **change with section**, not whether subject matter **causes** the change.

## 2. Integrity ramp (§8.2)

**Passed.** All four checks reproduced exactly, with every rounded value and every integer count matching:
- Study #2 primary Currier B evaluation arm: whole-pair 54.76%, facing 69.59%, ordinary 62.13%, turn 51.11%, h2 1.934, SD 1.812, TTR 0.347.
- Study #2 strict-holdout Currier B arm: 51.86 / 64.77 / 61.14 / 48.78, h2 2.045, SD 1.835, TTR 0.454.
- Study #2 Currier A arm: 53.82 / 64.14 / 58.62 / 53.15, h2 2.126, SD 1.865, TTR 0.411.
- Locked baseline: Q20 swap test, 4,901 swaps, facing 71.88%, whole 54.94%. Manuscript-wide two-join test: ordinary 62.29%, turns 51.07%.

The study was not stopped. **Volume ramp (§8.3):** no primary cell fell below its floor (`volume_floor_fail` is false for all four). Loaded volumes match prereg §4.4: H1 herbal 1,173 lines / 23 bifolios, H1 pharmaceutical 223 / 3, H2 herbal 253 / 5, H2 biological 563 / 4.

## 3. Per-hand outcomes and the overall answer

| | Outcome |
|---|---|
| Hand 1 (herbal vs pharmaceutical) | **UNANSWERED** |
| Hand 2 (herbal vs biological) | **UNANSWERED** |
| Overall answer | **UNANSWERED** ("closed for now") |
| MIXED / split-hand note | none (both hands give the same outcome) |

**Decision-table route, checked by hand against §0.1, §0.2, §0.3 and §8.4:**

1. **No meaningful section change.** None of the four primary tests has Holm-adjusted p ≤ 0.05 under the primary (same-hand) scheme. The smallest is 0.0635, for both Hand 2 tests. So no test is a meaningful section change, and neither hand is YES.
2. **No equivalence.** None of the four primary-scheme 95% intervals for Δ lies inside (−threshold, +threshold):
   - H1 M1 [−1.81, +7.03] against ±5
   - H1 M2 [−14.95, +7.35] against ±3
   - H2 M1 [+5.15, +11.97] against ±5
   - H2 M2 [+4.56, +14.43] against ±3

   So no test is "equivalent within the threshold", and neither hand can be NO on the interval rule.
3. **Baseline-presence ramp (§8.4).** The ramp fires in H1 herbal, H1 pharmaceutical and H2 herbal. It does not fire in H2 biological. So each hand has at least one cell where the ramp fires, and neither hand's outcome can be NO. This is a second, independent bar on NO.
4. **Pooled-only signals.** No primary test meets the Holm and threshold conditions under the pooled scheme (pooled Holm p is 1.0 for Hand 1 and 0.254 for Hand 2). So there is no pooled-only section signal and no primary-only change without pooled agreement. Neither of these rules changes anything here.
5. **Per hand (§0.2):** Hand 1 is neither YES nor NO, so UNANSWERED. Hand 2 is neither YES nor NO, so UNANSWERED.
6. **Overall (§0.3):** UNANSWERED + UNANSWERED maps to **UNANSWERED ("closed for now")**. The direct §0.1 cross-check also gives UNANSWERED, and the driver reports `consistent: true`.

**Driver vs prereg:** the driver's verdict agrees with the prereg text on every point above. I found no inconsistency that affects the outcome. Two small notes, neither of which changes anything:
- The driver applies the Hand 2 unique-most-extreme rule under both schemes. The prereg text (§0.2, §7.2) does not name a scheme. This is addendum v2 flag F5, and it does not matter here because no Hand 2 test is unique under either scheme.
- The prereg header still says "DRAFT … AWAITING KIM'S WRITTEN SIGN-OFF". That is a leftover label. The run was authorized by Kim at 11:41, and the frozen file is unchanged.

## 4. Primary measures, cell by cell

### 4.1 Cell values (ZL)

| Cell | Scheme | M1 facing advantage (pp) | facing % | whole-pair % | M2 boundary drop (pp) | ordinary % | turn % |
|---|---|---:|---:|---:|---:|---:|---:|
| H1 herbal | same-hand (primary) | 6.29 | 61.48 | 55.19 | 5.06 | 58.33 | 53.27 |
| H1 pharmaceutical | same-hand (primary) | 8.52 | 64.67 | 56.14 | 0.89 | 57.58 | 56.69 |
| H2 herbal | same-hand (primary) | 7.89 | 62.18 | 54.29 | 7.58 | 60.87 | 53.29 |
| H2 biological | same-hand (primary) | 16.80 | 73.88 | 57.07 | 17.27 | 65.03 | 47.76 |
| H1 herbal | pooled | 8.32 | 63.33 | 55.01 | 6.36 | 58.15 | 51.79 |
| H1 pharmaceutical | pooled | 10.97 | 67.15 | 56.18 | 8.48 | 59.13 | 50.65 |
| H2 herbal | pooled | 6.43 | 63.65 | 57.21 | 8.05 | 61.62 | 53.58 |
| H2 biological | pooled | 14.02 | 72.57 | 58.55 | 15.14 | 64.88 | 49.74 |

### 4.2 Tests: Δ between sections, CI, p-values, threshold

Thresholds (§6.3, tolerance-based): M1 |Δ| ≥ 5.0 pp, M2 |Δ| ≥ 3.0 pp.

| Test | Scheme | Δ (pp) | 95% CI for Δ | raw p | Holm p | Threshold | Meets Holm ≤ 0.05 and \|Δ\| ≥ threshold? | Equivalent (CI inside ±threshold)? |
|---|---|---:|---|---:|---:|---:|---|---|
| H1 M1 | same-hand | +2.23 | [−1.81, +7.03] | 0.6127 | 0.9508 | 5.0 | no | no |
| H1 M1 | pooled | +2.65 | [−0.97, +6.64] | 0.5050 | 1.0000 | 5.0 | no | (equivalence judged on primary only) |
| H1 M2 | same-hand | −4.17 | [−14.95, +7.35] | 0.4754 | 0.9508 | 3.0 | no | no |
| H1 M2 | pooled | +2.12 | [−1.63, +5.77] | 0.6308 | 1.0000 | 3.0 | no | (primary only) |
| H2 M1 | same-hand | +8.91 | [+5.15, +11.97] | 0.0159 | 0.0635 | 5.0 | no | no |
| H2 M1 | pooled | +7.59 | [+2.26, +11.43] | 0.0635 | 0.2540 | 5.0 | no | (primary only) |
| H2 M2 | same-hand | +9.69 | [+4.56, +14.43] | 0.0159 | 0.0635 | 3.0 | no | no |
| H2 M2 | pooled | +7.10 | [−0.35, +12.86] | 0.0794 | 0.2540 | 3.0 | no | (primary only) |

Hand 1 permutation: 2,600 assignments. Hand 2 permutation: 126 assignments.

**Classification flags (driver, checked against the definitions):** for all four tests, `meaningful_section_change`, `pooled_only_section_signal`, `primary_change_without_pooled_agreement`, `equivalent_within_threshold_primary` and `detectable_but_not_meaningful_primary` are all false. H1 M2 is the only test whose Δ changes sign between schemes (same-hand −4.17, pooled +2.12).

**What the numbers show, in plain words:**
- **Hand 1:** the differences are small and not significant under either scheme. But the intervals are wide, especially for M2, because the pharmaceutical cell has only 3 bifolios. So Hand 1 shows neither a change nor equivalence.
- **Hand 2:** both primary measures are larger in the biological cell than in the herbal cell, by about 9–10 pp under the same-hand scheme and about 7–8 pp under the pooled scheme. Under the same-hand scheme both intervals lie entirely above zero, and entirely at or above the meaningful-change threshold. The exact permutation p is 0.0159, which is the floor for a Hand 2 result that is not unique (2/126). After Holm adjustment it is 0.0635, above 0.05. So this is a visible, consistent difference that **does not meet the preregistered bar for YES**. It is also not equivalence, because the intervals sit outside the threshold. Under the prereg it counts as inconclusive, not as evidence of change and not as evidence of no change.

## 5. Secondary measures (h2, word-length SD)

These use no training tables, so the scheme does not affect them. They are Holm-adjusted in their own family of 4 and cannot by themselves make the answer YES.

| Test | Δ | 95% CI | raw p | Holm p (secondary family) | Threshold | Unique most extreme? |
|---|---:|---|---:|---:|---:|---|
| H1 M3 h2 (bits) | −0.041 | [−0.133, +0.033] | 0.6838 | 1.0000 | 0.15 | no |
| H1 M4 word-length SD (chars) | +0.026 | [−0.080, +0.172] | 0.8035 | 1.0000 | 0.20 | no |
| H2 M3 h2 (bits) | −0.271 | [−0.363, −0.170] | 0.0079 | 0.0317 | 0.15 | **yes** (1 of 126) |
| H2 M4 word-length SD (chars) | −0.035 | [−0.122, +0.035] | 0.5238 | 1.0000 | 0.20 | no |

Cell values: h2 is 2.111 (H1 herbal), 2.070 (H1 pharmaceutical), 2.028 (H2 herbal) and 1.756 (H2 biological). Word-length SD is 1.855, 1.881, 1.794 and 1.759.

**Hand 2 h2** is lower in the biological cell by 0.27 bits. It is Holm-significant in the secondary family, above its 0.15-bit threshold, and it is the unique most extreme of the 126 assignments. This is a secondary result. It is reported, but by the prereg it cannot make the answer YES, and it does not change the UNANSWERED outcome.

## 6. Baseline-presence ramp (§8.4)

The ramp is applied under the primary (same-hand) scheme in both cells of each hand. It fires in a cell if M1 facing advantage < 10 pp **or** M2 boundary drop < 6 pp. Those are the Study #2 minimum clauses.

| Cell | M1 facing advantage (pp) | M1 < 10? | M2 boundary drop (pp) | M2 < 6? | Ramp fires? |
|---|---:|---|---:|---|---|
| H1 herbal | 6.29 | yes | 5.06 | yes | **yes** |
| H1 pharmaceutical | 8.52 | yes | 0.89 | yes | **yes** |
| H2 herbal | 7.89 | yes | 7.58 | no | **yes** (M1 only) |
| H2 biological | 16.80 | no | 17.27 | no | no |

**What firing means for the outcome.** Under §8.4, if the ramp fires in either cell of a hand, a "no change" result for that hand is uninformative. That hand then cannot be NO, and it is UNANSWERED unless it is YES. The ramp never blocks a YES. Here it rules out NO for both hands. It is not the only reason for UNANSWERED, though: none of the four intervals is equivalent either, so both hands would be UNANSWERED even without the ramp.

**What firing means substantively, described carefully.** In the prereg's own terms, the locked line-bound effect is "absent" in a cell when it falls below those minimum clauses. By that definition:
- In **Hand 1 herbal**, both locked effects are below their minimum clauses (M1 6.29 pp, M2 5.06 pp).
- In **Hand 1 pharmaceutical**, both are below, and the boundary drop is close to zero (M2 0.89 pp; ordinary 57.58% vs turn 56.69%).
- In **Hand 2 herbal**, the facing advantage is below its clause (7.89 pp), but the boundary drop is above its clause (7.58 pp).
- In **Hand 2 biological**, both effects are clearly present and large (16.80 and 17.27 pp).

For comparison, the locked baseline gives a facing advantage of about 17 pp in Q20 and a boundary drop of about 11 pp manuscript-wide. So in three of the four primary cells, at least one locked line-bound effect is weaker than the Study #2 minimum under same-hand training. That is a descriptive finding in its own right, and it is worth noting.

Limits on that reading:
- **"Absent" here is a threshold label, not a statistical test.** The ramp has no p-value or interval. The effects in these cells are mostly still positive, just smaller than the clause.
- **The values depend on the training scheme.** Under pooled training, H1 pharmaceutical M1 is 10.97 and M2 is 8.48, so that cell would clear both clauses. H1 herbal stays below on M1 (8.32) and clears M2 only just (6.36). H2 herbal stays below on M1 (6.43). The ramp is defined on the primary scheme only, so these pooled values are context, not a re-run of the ramp.
- **Training mismatch is disclosed in advance (§5.1).** Hand 1 same-hand training is about 84% herbal, and Hand 2 same-hand training is bio-heavy. Out-of-domain scoring can lower scores. But H1 herbal is the in-domain majority for Hand 1 and still falls below both clauses, so training mismatch alone does not explain the pattern.
- **The confounds in §4.5 apply.** Layout, line length and label-like lines differ between sections, and the small cells (3 and 4–5 bifolios) give noisy cell values.
- These are cell-level values for single hand × section cells. They do not revise the published pool-level or manuscript-wide baseline, which the integrity ramp reproduced exactly.

## 7. Hand 2 unique-most-extreme flags

Prereg wording (§0.2, §7.2), as required: **Hand 2 can effectively support only NO or UNANSWERED, with YES possible only if its observed labelling is the single most extreme of the 126.**

| Test | Unique most extreme, same-hand | Unique most extreme, pooled | Assignments at least as extreme (same-hand) | Floor-limited (§7.2)? |
|---|---|---|---|---|
| H2 M1 | no | no | 2 of 126 | yes |
| H2 M2 | no | no | 2 of 126 | yes |

Neither Hand 2 primary test is the unique most extreme under either scheme. Neither passes the Holm condition under either scheme (0.0635 and 0.254). So the Checker's case "a Hand 2 test that passes both schemes without being unique" does not arise, and the label "Hand 2 change not confirmable (non-unique)" does not apply to any test here. Both Hand 2 primary tests are **floor-limited** under §7.2: not Holm-significant, with exact p = 2/126. They are inconclusive, not evidence of no change.

## 8. Report-only sensitivities and descriptives

None of these enters the decision (§5.1, §9).

### 8.1 Section-excluded same-hand training (ZL, reported only)

| Cell | M1 (pp) | M2 (pp) |
|---|---:|---:|
| H1 herbal | 9.00 | 5.20 |
| H1 pharmaceutical | 10.02 | 2.28 |
| H2 herbal | 6.43 | 8.69 |
| H2 biological | 19.79 | 15.72 |

| Test | Δ (pp) | 95% CI | raw p | Holm p |
|---|---:|---|---:|---:|
| H1 M1 | +1.02 | [−3.16, +5.57] | 0.8246 | 1.0000 |
| H1 M2 | −2.92 | [−12.46, +7.00] | 0.6315 | 1.0000 |
| H2 M1 | +13.36 | [+8.95, +17.52] | 0.0159 | 0.0635 |
| H2 M2 | +7.03 | [−0.20, +12.35] | 0.0635 | 0.1905 |

The pattern matches the primary scheme: Hand 1 differences are small, and Hand 2 differences are positive and larger, with H2 M1 again at the 2/126 floor.

### 8.2 IT2a transcription (same-hand scheme, reported only)

| Cell | M1 (pp) | M2 (pp) | h2 | SD |
|---|---:|---:|---:|---:|
| H1 herbal | 7.45 | 5.86 | 2.080 | 1.748 |
| H1 pharmaceutical | 12.66 | 3.05 | 2.044 | 1.674 |
| H2 herbal | 8.12 | 9.74 | 2.047 | 1.733 |
| H2 biological | 15.41 | 18.17 | 1.738 | 1.620 |

| Test | Δ | 95% CI | raw p | Holm p |
|---|---:|---|---:|---:|
| H1 M1 | +5.21 | [+1.32, +9.68] | 0.2954 | 0.5908 |
| H1 M2 | −2.81 | [−9.26, +3.84] | 0.5688 | 0.5908 |
| H2 M1 | +7.29 | [+2.25, +11.49] | 0.0635 | 0.1905 |
| H2 M2 | +8.42 | [+3.27, +13.07] | 0.0476 | 0.1905 |
| H1 h2 | −0.036 | [−0.124, +0.038] | 0.7069 | 0.8223 |
| H1 SD | −0.074 | [−0.194, +0.072] | 0.4112 | 0.8223 |
| H2 h2 | −0.310 | [−0.403, −0.206] | 0.0079 | 0.0317 |
| H2 SD | −0.114 | [−0.190, −0.052] | 0.0159 | 0.0476 |

### 8.3 Comma reading (same-hand scheme, reported only)

| Cell | M1 (pp) | M2 (pp) | h2 | SD |
|---|---:|---:|---:|---:|
| H1 herbal | 7.81 | 6.43 | 2.090 | 1.796 |
| H1 pharmaceutical | 10.37 | 1.53 | 2.048 | 1.797 |
| H2 herbal | 8.93 | 8.32 | 2.009 | 1.763 |
| H2 biological | 13.93 | 18.15 | 1.731 | 1.727 |

| Test | Δ | 95% CI | raw p | Holm p |
|---|---:|---|---:|---:|
| H1 M1 | +2.55 | [−1.48, +6.67] | 0.5531 | 0.6531 |
| H1 M2 | −4.90 | [−12.82, +3.50] | 0.3265 | 0.6531 |
| H2 M1 | +5.01 | [+0.53, +8.03] | 0.1190 | 0.3571 |
| H2 M2 | +9.83 | [+4.91, +14.13] | 0.0238 | 0.0952 |
| H1 h2 | −0.042 | [−0.139, +0.035] | 0.6858 | 1.0000 |
| H1 SD | +0.001 | [−0.103, +0.139] | 0.9877 | 1.0000 |
| H2 h2 | −0.279 | [−0.370, −0.178] | 0.0079 | 0.0317 |
| H2 SD | −0.037 | [−0.102, +0.024] | 0.2778 | 0.8333 |

Across IT2a and the comma reading, the direction of the Hand 2 primary differences stays positive. No sensitivity reading overrides ZL.

### 8.4 Descriptives: TTR and Hand 2 text-only

**TTR (descriptive only, length-matched within each hand):**

| Reading | H1 herbal | H1 pharmaceutical | N | H2 herbal | H2 biological | N | H2 text-only (unmatched) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZL | 0.477 | 0.465 | 2,161 | 0.446 | 0.371 | 2,209 | 0.471 |
| IT2a | 0.420 | 0.417 | 2,312 | 0.427 | 0.315 | 2,309 | 0.426 |
| comma | 0.418 | 0.416 | 2,339 | 0.407 | 0.322 | 2,356 | 0.412 |

ZL full-cell TTR, unmatched: H1 herbal 0.367, H1 pharmaceutical 0.465, H2 herbal 0.446, H2 biological 0.299.

**Hand 2 text-only (descriptive only, not tested, §4.3), ZL same-hand scheme:** M1 15.48 pp, M2 11.93 pp, h2 1.956, SD 1.812. Bootstrap 95% intervals: M1 [14.76, 16.78], M2 [9.29, 18.82], h2 [1.690, 1.981], SD [1.757, 1.836]. Under pooled training: M1 13.14, M2 12.16. Under section-excluded training: M1 15.83, M2 11.28.

## 9. Was the question answered?

**No. The question was not answered. The answer is UNANSWERED ("closed for now").**

The frozen question, "Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?", gets neither YES nor NO, for these reasons:

- **Not YES.** No primary test is a meaningful section change. None reaches Holm-adjusted p ≤ 0.05 under the primary scheme. The closest are the two Hand 2 tests, at 0.0635, both at the non-unique Hand 2 floor of 2/126 and neither unique most extreme.
- **Not NO, for Hand 1.** Neither Hand 1 interval is equivalent within its threshold (M1 [−1.81, +7.03] against ±5; M2 [−14.95, +7.35] against ±3). The baseline-presence ramp also fires in both Hand 1 cells.
- **Not NO, for Hand 2.** Neither Hand 2 interval is equivalent. Both lie above their thresholds (M1 [+5.15, +11.97]; M2 [+4.56, +14.43]). The baseline-presence ramp also fires in Hand 2 herbal.
- **Overall.** By §0.3, UNANSWERED + UNANSWERED gives UNANSWERED.

This is the NO-side outcome the prereg declared it expected (§0.1): with only 3 or 4 bifolios in the smaller cells, the bootstrap intervals are coarse and often too wide to show equivalence. An UNANSWERED result on the NO side is a limitation the data impose, not a failure of the design.

Two descriptive observations sit beside this, and neither changes the answer. First, in Hand 2 both primary measures are larger in the biological cell, by more than the meaningful-change thresholds, but they do not pass the preregistered significance bar. Second, the baseline-presence ramp shows that at least one locked line-bound effect is below the Study #2 minimum clause in three of the four primary cells under same-hand training (see §6).

Per §9, the results of this single scoring run are final. No threshold, cell, exclusion, training scheme or family may be changed now that the results have been seen.

## Version note (v2, 25 Dec 2026)

v2 corrects three transcription slips found by Voynich Checker (addendum v2 hash ending; IT2a H2 herbal M2 9.75 → 9.74; comma H1 herbal M1 7.82 → 7.81). No result, verdict or interpretation changed. v1 is kept unchanged beside it.

**What an answer would need.** A decisive answer would need more bifolios in the small cells (Hand 1 pharmaceutical has 3, Hand 2 biological 4), which this manuscript cannot supply. By design, Hand 2 can effectively reach only NO or UNANSWERED. For future runs, the run manifest should also record the code hashes used (Checker note); here the verdict was re-derived from the JSON with the frozen driver and reproduces exactly.
