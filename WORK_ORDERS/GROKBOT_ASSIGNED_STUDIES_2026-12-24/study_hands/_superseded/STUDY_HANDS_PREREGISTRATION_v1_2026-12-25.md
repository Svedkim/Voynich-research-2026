# Study "Hands": do the locked line-bound measures change with section when the scribal hand is held fixed?

## Formal preregistration · DRAFT v1

**Status:** DRAFT PREREGISTRATION v1, 25 December 2026. AWAITING VOYNICH CHECKER REVIEW AND KIM'S WRITTEN SIGN-OFF. `new_test_authorized: false`.

**This document authorizes nothing.** No script may score any Voynich cell for this study until (a) this preregistration meets all three `AGENTS.md` gate conditions, (b) Voynich Checker has reviewed it, (c) the code addendum in §12 is frozen with hashes, and (d) Kim Svedberg approves it in writing. It is written on the box only and is not filed to the repository.

**Blindness statement.** While drafting, no outcome measure (within-line swap scores, two-join scores, h2, word-length SD, TTR) was computed on any hand × section cell, or at all. Every count used here is a metadata or volume count: pages, bifolios, lines, tokens, adjacent pairs and line joins.

---

## 0. Frozen research question

> **Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?**

**This narrowed question replaces the earlier scribe-vs-section framing** ("do the measures follow the scribe or the section?"). Kim chose the narrowing on 25 December 2026. The reason is in the data-volume check (`DATA_VOLUME.md`): the scribe half cannot be tested cleanly. The only same-section, same-Currier-language hand contrasts are herbal hands 2, 3 and 5, and hands 3 and 5 have only 67 and 62 herbal lines on 2 bifolios each. Hand 1 vs hand 2 within the herbal is also Currier A vs Currier B. The section half, with the hand held fixed, has adequate cells for Hand 1 and Hand 2. The scribe-across-sections half is dropped, not postponed inside this study.

### 0.1 Outcomes defined in advance

Units of decision: the two **primary comparisons**, Hand 1 (herbal vs pharmaceutical) and Hand 2 (herbal vs biological), and within each the **primary measures** M1 (within-line neighbour dependence) and M2 (two-join boundary effect). Secondary measures M3 (h2) and M4 (word-length SD) are reported and Holm-adjusted in their own family but cannot by themselves make the answer YES. Definitions, thresholds and tests are in §4–§6.

| Outcome | Rule |
|---|---|
| **YES: the measures change with section** | At least one primary comparison × primary measure shows a **meaningful section change**: Holm-adjusted p ≤ 0.05 in the primary family **and** absolute difference ≥ the meaningful-change threshold (§6.3). |
| **NO: the measures do not change with section** | Every primary comparison × primary measure is **equivalent within the threshold**: its 95% bifolio-bootstrap confidence interval for the difference lies entirely inside (−threshold, +threshold). No primary test is a meaningful section change. |
| **UNANSWERED** | Neither YES nor NO: at least one primary comparison × primary measure is neither a meaningful section change nor equivalent (interval too wide, or significant but below the threshold), or a cell fails a volume floor, or an exit ramp stops the study. Marked "closed for now" with the limitation recorded, per `AGENTS.md` condition 3. |
| **MIXED / split-hand** | Reported alongside the overall outcome whenever Hand 1 and Hand 2 give different results (for example, YES in one hand and equivalence in the other). The overall outcome still follows the rules above; the split is never hidden by pooling. |

A significant difference smaller than the threshold is reported as "detectable but not meaningful" and counts as neither YES nor NO.

The results report must state separately, in its own line, **whether the question was answered** (YES, NO or UNANSWERED), apart from the individual test outcomes.

---

## 1. Background and prior exposure

- Locked baseline (`AGENTS.md`, freeze section 2): within-line swap test, Q20, facing characters 71.88% vs whole adjacent groups 54.94%; two-join boundary test, manuscript-wide, ordinary spaces 62.29% vs same-paragraph line turns 51.07%.
- Study #2 (25 December 2026) published pool-level values of all locked measures for its Currier B and Currier A pools, for example primary Currier B evaluation arm: whole-pair 54.76%, facing 69.59%, ordinary 62.13%, turn 51.11%, h2 1.934 bits, word-length SD 1.812, TTR 0.347. Those pools mix sections within a hand. **No value of any locked measure has been computed or published for a single hand × section cell**, as far as this draft's preparation found. Pool-level exposure is disclosed here.
- Currier A/B follows Davis's hand (Step 3: Cramér's V about 0.97 hand × language vs about 0.65 section × language). Holding the hand fixed therefore also holds Currier language fixed in both primary comparisons.

This is a procedural preregistration, not an outcome-blind one, because the manuscript-wide, Q20 and pool-level values above are known.

## 2. AGENTS.md gate: compliance map

| Condition | Where met |
|---|---|
| 1. Fix the observable unit, eligibility criteria, spacing, spelling and matching tolerances before inspecting outcomes. | §3 units, §4 sample and cells, §5 measures. No definition, threshold or cell may change after any score is seen. |
| 2. Reserve whole sheets unused for tuning and stratify by hand, section and Currier A/B. Record prior exposure. If independent material is insufficient, report and stop. | No tuning or fitting to outcomes takes place. Transition tables are trained leave-one-bifolio-out (§5.1), so no scored bifolio trains its own score. Cells are defined by hand × section, and Currier language is constant within each hand. Prior exposure in §1. Volume floors in §7. |
| 3. Define pass, fail, mixed and split-arm outcomes and a stopping rule in advance. | §0.1 outcomes, §8 exit ramps, §9 stopping rules. |

Question-drift rule (Kim, 25 December 2026): frozen question and outcomes in §0; trace table in §5.6; addendum rule in §10.

## 3. Observable units, transcription and normalization

- **Input:** Step 4A v0.6 line records `/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl`, SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` (3,986 retained paragraph lines; ZL transcription).
- **Token:** a transcribed group between recorded spaces, as in Step 4A (uncertain spaces joined). **Line:** a retained locus. **Paragraph:** `page_id` + `paragraph_index`. **Sheet / bifolio:** `physical_bifolio`. **Hand:** `lfd_hand`. **Section:** `illustration_code`.
- **Single-token lines** are dropped (5 lines), as in Study #2.
- **Primary transcription:** ZL. **Sensitivity:** IT2a and the comma reading (raw ZL `,` as a space), as implemented in Study #2 v4.1. Sensitivity results never override ZL.
- Loader: `s2_score_common.voynich_records(bifolios, source, comma_split=False, keep_single_token=False)`, which also sets `turn_ok` from raw locus consecutiveness.

## 4. Sample, exclusions and comparisons

### 4.1 Frozen exclusions (whole bifolios)

| Exclusion | Bifolios | Pages |
|---|---|---|
| Quire 20 | T-1 … T-6 | f103r–f108v, f111r–f116r |
| M-1 | M-1 | f75r, f75v, f84r, f84v |
| A-1 | A-1 | f1r, f1v, f8r, f8v |

**Do the exclusions touch any cell?** Yes, two cells, checked from metadata only:

| Cell | Touched? | Effect |
|---|---|---|
| Hand 1 herbal | Yes, A-1 | A-1 removed (44 herbal lines). Cell keeps 23 bifolios, 1,173 lines. |
| Hand 1 pharmaceutical | No | 3 bifolios, 223 lines. |
| Hand 2 herbal | No | 5 bifolios, 253 lines. |
| Hand 2 biological | Yes, M-1 | M-1 removed (155 biological lines). Cell keeps 4 bifolios, 563 lines. |
| Hand 2 text-only | No | 2 bifolios, 166 lines. |

Quire 20 touches none of these cells (it is Hand 3 and hand @ stars text). The overlap freeze on f75v, f84r, f108 and Quire 20 is preserved.

### 4.2 Comparisons

| Role | Comparison | Currier | Bifolios |
|---|---|---|---|
| **Primary** | Hand 1 herbal vs Hand 1 pharmaceutical | A | herbal: A-2, A-3, A-4, B-1, B-2, B-3, B-4, C-1, C-2, C-3, C-4, D-1, D-3, D-4, E-3, E-4, F-2, F-4, G-1, G-3, G-4, O-1, Q-1 (23). Pharmaceutical: O-2, S-1, S-2 (3). |
| **Primary** | Hand 2 herbal vs Hand 2 biological | B | herbal: D-2, E-1, E-2, F-3, G-2 (5). Biological: M-2, M-3, M-4, M-5 (4). |
| Descriptive only | Hand 2 text-only | B | M-2 (f76r), N-1 |

Cell membership is by **line**: a cell contains the retained lines whose `lfd_hand` and `illustration_code` match. Every Hand 1 bifolio is single-section. In Hand 2, M-2 has biological lines (f76v, f83r, f83v) and text-only lines (f76r); only its biological lines enter the biological cell.

### 4.3 Decision: Hand 2 text-only is descriptive only

Decided in advance, for three reasons:
1. **It is not separable at bifolio level.** Both of its bifolios are mixed: M-2 is shared with the biological cell, and N-1 also carries 13 cosmological lines. A permutation of section labels across bifolios cannot assign "text-only" to whole bifolios.
2. **Two bifolios are too few.** Even treating pages as units, the cell rests on 2 bifolios, so bifolio-clustered uncertainty would be very wide.
3. **Including it would cost primary power.** Adding it to the Holm family would lower the first Holm threshold, and Hand 2's permutation floor is already close to that threshold (§7.2).

Its measures are computed and reported descriptively, with bootstrap intervals, and are not tested.

### 4.4 Cell volumes (single-token lines dropped; exclusions removed)

| Cell | Pages | Bifolios | Lines | Tokens | Within-line pairs | Line joins |
|---|---:|---:|---:|---:|---:|---:|
| Hand 1 herbal | 92 | 23 | 1,173 | 7,123 | 5,950 | 1,001 |
| Hand 1 pharmaceutical | 16 | 3 | 223 | 2,161 | 1,938 | 179 |
| Hand 2 herbal | 20 | 5 | 253 | 2,209 | 1,956 | 211 |
| Hand 2 biological | 15 | 4 | 563 | 4,483 | 3,920 | 498 |
| Hand 2 text-only (descriptive) | 4 | 2 | 166 | 1,657 | 1,491 | 144 |

## 5. Measures

All measures use the locked baseline definitions exactly as implemented in Study #2's governing code, `study02/addendum/scripts_v4_1/`.

### 5.1 Training tables for M1 and M2

Study #2 trained on a calibration arm. This study has no calibration/evaluation split, because every cell is scored. **Primary training: leave-one-bifolio-out** (`training='published_leave_one_sheet_out'`), the published Grey Mass / Boundaries scheme: each scored bifolio is scored with tables trained on all other bifolios of the training pool. The training pool is all retained lines outside the frozen exclusions (2,675 lines), the same pool for every cell, so both sections of a hand are scored under the same scheme and no scored bifolio trains its own score. Because the tables depend only on the bifolio, not on its section label, they stay fixed under permutation.

Disclosed limitation: the training pool includes other hands and sections, and includes the other cell of the same comparison. Sensitivity: leave-one-bifolio-out restricted to the same hand's lines (training pool = all retained lines of that hand outside the exclusions).

### 5.2 M1: within-line neighbour dependence (primary)

- Script `s2_target1_swap.py`: `score_target1(records, training='published_leave_one_sheet_out')`, `cluster_stats_t1`, `t1_from_counts`.
- Within each line, both end groups fixed; every pair of distinct interior groups of equal length is swapped; each order scored by the product over changed transitions of 1 + training count. Facing key = (last character of left group, first character of right group); whole-pair key = (left group, right group). Win / loss / half tie.
- **Cell statistic M1 = facing-character score − whole-pair score (pp)**, the facing advantage. Both component scores are reported.

### 5.3 M2: two-join boundary effect (primary)

- Script `s2_target2_twojoin.py`: `score_target2(records, training='published_leave_one_sheet_out')`, `t2_from_counts`.
- Ordinary joins: within-line joins without a drawing marker. Turns: consecutive loci on the same page in the same paragraph. Pairs of same-kind joins from the same paragraph on disjoint lines; P = count(ab)·count(cd), Q = count(ad)·count(cb); partner-reciprocal weights.
- **Cell statistic M2 = ordinary score − turn score (pp)**, the boundary drop. Both component scores are reported. Drawing-marker joins are reported only.

### 5.4 M3 and M4: h2 and word-length SD (secondary)

- Script `s2_target4_entropy.py`: `score_target4(records)`, fields `h2_within_word` and `word_length_sd`.
- **M3 = h2 within-word**, plug-in H(next | current) over character pairs inside tokens, raw characters, log₂. With-space variants reported only.
- **M4 = sample SD of token length** in raw characters, divisor n − 1.

### 5.5 TTR (descriptive only, length-matched)

- `ttr_at(tokens, N)`. TTR falls as token count grows, and the cells differ in size by up to a factor of about 3. TTR is therefore **descriptive only** and **length-matched**: within each hand, N = the token count of the smaller cell, and TTR is computed on the first N tokens in reading order of each cell. Full-cell TTR is also reported, labelled unmatched. TTR takes no part in any outcome.

### 5.6 Trace table

| Measure | Bears on the frozen question? | Role |
|---|---|---|
| M1 facing − whole-pair (within-line neighbour dependence) | Yes | Primary; enters the YES/NO/UNANSWERED rule |
| M2 ordinary − turn (two-join boundary effect) | Yes | Primary; enters the YES/NO/UNANSWERED rule |
| M3 h2 within-word | Yes | Secondary; reported and adjusted in the secondary family; cannot alone make YES |
| M4 word-length SD | Yes | Secondary; same as M3 |
| TTR | Weakly (size-dependent) | Descriptive only, length-matched |
| `ch`/`sh` split (Study #2 Target 3) | **No** | Not tested (§11) |
| Currier A/B | **No, as an outcome** | Held fixed by holding the hand fixed |
| Differences between hands | **No** | Out of scope after the narrowing (§11) |

## 6. Statistics

### 6.1 Test statistic and permutation test

- For each comparison and measure, the statistic is Δ = measure(non-herbal cell) − measure(herbal cell).
- **Permutation test:** the unit is the bifolio. Within a hand, the section labels of its bifolios are permuted, keeping the number of bifolios per section fixed. For Hand 2, M-2 keeps only its biological lines, as in the observed cell.
  - Hand 1: 26 bifolios, 3 pharmaceutical. C(26,3) = **2,600** assignments. Enumerated exactly.
  - Hand 2: 9 bifolios, 4 biological. C(9,4) = **126** assignments. Enumerated exactly.
- Two-sided exact p = (number of assignments with |Δ| ≥ |Δ_observed|, including the observed) / (number of assignments).
- Ties count as "at least as extreme".

### 6.2 Confidence intervals

- Bifolio-clustered bootstrap within each cell, `s2_bootstrap.cluster_bootstrap` / `cluster_bootstrap_generic`, **10,000 replicates**, resampling the cell's bifolios with replacement. The interval for Δ combines the two cells' bootstrap draws. Training tables held fixed inside the bootstrap, as in Study #2.
- With only 3 or 4 bifolios in the smaller cells, bootstrap intervals are coarse; this is disclosed.

### 6.3 Meaningful-change thresholds

Set from Study #2's locked matching tolerances, which define differences treated as "the same" there:

| Measure | Threshold for "meaningful change" | Source |
|---|---|---|
| M1 facing advantage | \|Δ\| ≥ 5.0 pp | between Study #2's 4 pp facing tolerance and its 10 pp minimum facing gap |
| M2 boundary drop | \|Δ\| ≥ 3.0 pp | Study #2 Target 2 clause 4 tolerance on the drop |
| M3 h2 | \|Δ\| ≥ 0.15 bits | Study #2 Target 4 h2 tolerance |
| M4 word-length SD | \|Δ\| ≥ 0.20 characters | Study #2 Target 4 SD tolerance |

### 6.4 Multiplicity, alpha, resamples, seeds

- **Alpha:** 0.05, two-sided, family-wise.
- **Primary family:** M1 and M2 × 2 hands = **4 tests**, Holm-adjusted.
- **Secondary family:** M3 and M4 × 2 hands = 4 tests, Holm-adjusted separately; cannot produce YES.
- **Permutation:** exact enumeration (2,600 and 126 assignments), so no Monte Carlo error. If an implementation instead samples permutations, it must use 99,999 permutations.
- **Seeds:** bootstrap seed **20261225**; any sampled permutation uses seed **20261226**. Seeds are fixed before scoring.

## 7. Power and feasibility (cell sizes only)

### 7.1 Volume floors

A cell is adequate with at least 200 lines, at least 150 line joins and at least 3 bifolios (rule of thumb from `DATA_VOLUME.md`). All four primary cells meet it. The smallest is Hand 1 pharmaceutical: 223 lines, 179 joins, 3 bifolios.

### 7.2 Permutation floors

With few bifolios, an exact permutation p-value cannot go below 1/(number of assignments).

| Comparison | Bifolios (herbal + other) | Assignments | Floor, smallest possible p (1/N) | Typical two-sided floor if the opposite extreme is also counted (2/N) | First Holm threshold (4 tests) | Can reach significance? |
|---|---|---:|---:|---:|---:|---|
| Hand 1 herbal vs pharmaceutical | 23 + 3 | 2,600 | 0.000385 | 0.000769 | 0.0125 | Yes |
| Hand 2 herbal vs biological | 5 + 4 | 126 | 0.00794 | 0.01587 | 0.0125 | Only if the observed split is the single most extreme assignment in absolute value |

**Consequence for Hand 2.** Unadjusted, Hand 2 can reach p ≤ 0.05. Under Holm across 4 tests, the smallest p must first beat 0.0125. Hand 2 can do that only when its observed labelling is the unique most extreme of the 126 assignments; if any other assignment ties or exceeds it, p ≥ 2/126 = 0.01587 > 0.0125. So Hand 2 can be significant after Holm only for a very clean, extreme difference.

**Pre-declared handling.** Hand 2 is **not** declared UNANSWERED-by-design, because significance is attainable. Instead:
- If a Hand 2 primary test is not Holm-significant **and** its exact p is at the floor or within one assignment of it (p ≤ 2/126), it is reported as **floor-limited** and counts as inconclusive, not as evidence of no change.
- Equivalence (the NO route) does not depend on permutation p-values, so the floor does not block a NO.
- No change to the family, alpha or thresholds is allowed after scoring to get around the floor.

Alternative considered and rejected: Holm across the 2 hands within each measure (first threshold 0.025). It would ease Hand 2 but weakens multiplicity control across measures, and choosing it after seeing the floor is acceptable only if fixed now. It is not adopted.

## 8. Exit ramps

1. Stop before scoring if Kim has not approved this preregistration in writing, if any input hash does not match, or if the §12 code addendum is not frozen.
2. **Integrity ramp:** before interpreting any cell, reproduce Study #2's published pool-level values with the reused v4.1 functions on Study #2's own arms. If they do not reproduce exactly, stop and report; do not adjust code to fit.
3. **Volume ramp:** if any primary cell, after loading, falls below the §7.1 floors, that comparison is UNANSWERED ("closed for now"). Cells are not enlarged.
4. **Baseline-presence ramp:** if in a herbal cell the locked effect is absent (M1 facing advantage < 10 pp, or M2 drop < 6 pp, the Study #2 minimum clauses), a "no change" in that hand is uninformative. Report it, and that hand's comparison is UNANSWERED rather than NO.

## 9. Stopping rules

- After the single scoring run, results are final. No threshold, cell, exclusion, training scheme or family changes after results are seen.
- Sensitivity runs (IT2a, comma, same-hand training) are reported beside the primary ZL result and never override it.

## 10. Deviations and addenda

- Every deviation is logged with date, reason and effect on the result.
- **Every addendum must state explicitly whether it changes what the frozen question asks.** An addendum that changes the question needs Kim's explicit approval as a new question.
- The results report must say separately whether the question was answered (YES, NO or UNANSWERED), apart from individual test results.

## 11. Not tested (out of scope)

- **Scribe effects:** whether the measures differ between hands. Dropped by Kim's narrowing.
- **`ch`/`sh` split** (Study #2 Target 3): a different, still-open question; underpowered in Study #2.
- **Currier A/B:** already known to follow the hand; used only as a label.
- Hand 2 text-only as a tested comparison (descriptive only, §4.3); Hands 3, 4, 5 and hand @; Quire 20.
- Any photographic or spacing measurement; the wider-spacing hold is not touched.

## 12. Code addendum before execution

A code addendum must, before scoring, freeze and hash: a thin driver that selects cells by `lfd_hand` × `illustration_code` after the exclusions, calls the v4.1 functions named in §5, runs the exact bifolio-label permutation, the bootstrap and Holm, and writes the verdict by §0.1. The v4.1 loader is gated by `require_authorization`; the driver must respect that gate. Reused files and SHA-256:

| File (scripts_v4_1) | SHA-256 |
|---|---|
| `s2_target1_swap.py` | `f0d136f3f90cbd859b58bb91c3fbf5a84b2df238e17fed79d8250c8e0136d45c` |
| `s2_target2_twojoin.py` | `77135b5c6bfaaa7d0f4d419472accbf0069deeb63a738b23043513bfc01dcdc9` |
| `s2_target4_entropy.py` | `50c8bdceb080eee554539d1f3c459acc93442e22fb8c9552132a7754c7c1a116` |
| `s2_bootstrap.py` | `1e2e313763054cdb6d8102d352a3be18ac87f9498671051a4ba9dfc660b53304` |
| `s2_score_common.py` | `c6cd0ef3cc4e911d9f1977240c33e176dd4d55953b8f96ea721f67fa57730a93` |

## 13. Open items for review

1. Confirm the primary/secondary split (M1, M2 primary; M3, M4 secondary).
2. Confirm the meaningful-change thresholds in §6.3.
3. Confirm leave-one-bifolio-out training on the pooled non-excluded lines (§5.1).
4. Confirm the Hand 2 floor-limited rule (§7.2).
5. Confirm that Hand 2 text-only stays descriptive only (§4.3).

---

**Status:** `new_test_authorized: false`, pending Voynich Checker review and Kim's written sign-off.
