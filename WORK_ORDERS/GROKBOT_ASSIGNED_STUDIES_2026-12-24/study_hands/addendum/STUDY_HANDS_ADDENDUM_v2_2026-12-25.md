# Study "Hands": code addendum v2

**Date:** 25 December 2026.
**Preregistration:** `../STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md`, SHA-256 `a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2` (unchanged; verified).
**Supersedes:** code addendum v1 (`STUDY_HANDS_ADDENDUM_v1_2026-12-25.md`, SHA-256 `974899ec…4aa5`; `SHA256SUMS_addendum_v1`, `cff90c18…c5ed`), kept unchanged in place. The v1 driver and toy tests were copied to `_superseded/` before editing (nothing deleted).
**Status:** built on the box only. Not frozen, not re-reviewed by Voynich Checker, not filed to GitHub or Dropbox. **No scoring has been done.** `new_test_authorized: false` for scoring.

**Question-drift statement (§10):** this addendum does **not** change what the frozen question asks: "Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?" It only makes the code follow the signed-off preregistration v3 more exactly (Hand 2 rule, §0.2 and §7.2) and widens an exit-ramp check (§8.2). No question, outcome, threshold, cell, family, measure or training scheme changes.

**Blindness statement.** No outcome measure was computed on any real Voynich hand × section cell, pool or arm. The scoring functions ran only on synthetic toy records. The integrity ramp (§8.2) was **not** run on real data; its comparison logic was tested only with mocked values. The dry run was not repeated. No real Voynich record was read in this revision.

## 1. Changes from v1

### 1.1 Blocker: Hand 2 YES requires the unique most extreme labelling

**Problem (Voynich Checker, code addendum v1 review).** Prereg §0.2 and §7.2 allow Hand 2 YES only if its observed labelling is the single most extreme of the 126 assignments. The v1 driver recorded `unique_most_extreme` but never used it in `classify_test` or `hand_outcome`. At later Holm steps the threshold is 0.0167 or higher, so p = 2/126 = 0.01587 could pass. In the Checker's repro, made-up p = [0.0004, 0.0008, 2/126, 0.3] gave Hand 2 an adjusted p of 0.0317, a "meaningful section change" and a YES outcome.

**Fix.**
- `classify_test(t, thr, hand=None)` takes the hand. For `hand == 'H2'`, a primary test is a **meaningful section change** only if it meets the existing conditions (Holm ≤ 0.05 and |Δ| ≥ threshold under the primary scheme, and the same under the pooled scheme, in the same direction) **and** `unique_most_extreme` holds under **both** the same-hand (primary) and the pooled scheme.
- `decide()` now passes the hand and both unique flags (`unique_most_extreme_primary`, `unique_most_extreme_pooled`) into `classify_test`. The flags are also written to the verdict detail.
- A missing unique flag counts as not unique (conservative).
- Hand 1 is unaffected.
- `hand_outcome`, `overall_from_hands` and `overall_from_tests` are unchanged; they read `meaningful_section_change`, which now carries the Hand 2 rule.

**Pooled-only NO block kept as written.** The pooled-only section signal is still `pool_meets and not meaningful`, where `pool_meets` is the pooled Holm and threshold condition of §0.1 and §0.2. It does **not** require unique-most-extreme. One consequence of the fix: a Hand 2 test that meets the Holm and threshold conditions under both schemes but is not unique most extreme under both is no longer "meaningful", so it is now classed as a pooled-only section signal and blocks NO. That is consistent with §0.1 ("NO is blocked … if any primary test meets the Holm and threshold conditions under the pooled scheme alone"), and it can only turn a would-be NO into UNANSWERED. See flag F1.

### 1.2 Minor (A8): integrity ramp extended

**Problem.** v1 checked only Study #2's primary Currier B evaluation arm, while §8.2 says "Study #2's published pool-level values".

**Fix.** `integrity_ramp()` (still called only inside `--score`, after both gates) now compares against published constants for:
- **Study #2 pool-level arms, ZL evaluation scope:** primary Currier B (as before), strict-holdout Currier B and Currier A. Values: T1 whole-pair and facing %, T2 ordinary and turn %, T4 h2, word-length SD and TTR, rounded as published (2 dp for percentages, 3 dp for h2, SD and TTR). Exact integer counts: evaluation and calibration lines, swaps, facing and whole wins/ties/losses, ordinary and turn available/eligible joins and choices, tokens and V.
- **Locked baseline quoted in prereg §1:** Q20 swap test (4,901 swaps; facing 71.88% = 3,015/1,016/870; whole 54.94% = 1,142/3,101/658) and the manuscript-wide two-join test (ordinary 62.29%, turns 51.07%; ordinary 27,314/27,314/714,960 and turn 3,240/2,720/8,669 available/eligible/choices). These are reproduced with the unmodified v4.1 script `s2_reproduce_published.py` (`q20_swap()`, `manuscript_twojoin()`), copied byte-exact into `scripts_v4_1/` (SHA-256 `4b06d385…8f3a`, matching Study #2 `SHA256SUMS_v4_1_2026-12-24`) and added to `check_pins()`.

Sources of the constants: `run_phaseA_2026-12-25/results_phaseA.json` (SHA-256 `1562a34d…7d5a`), the Study #2 results summary `run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md` (SHA-256 `edf04774…a55e`, published rounding), prereg §1, and Study #2 addendum v2 §II.4 with `scoring_tests/reproduction_results.json` for the baseline counts. The constants were checked against these files by reading them only.

If any check fails, `--score` stops before any cell is scored, as in v1 (`all(v['reproduced'] …)`). `integrity_ramp(arm_scorer=None, baseline_fns=None)` accepts injected functions only so toy tests can pass mocked values.

## 2. Files

| File | Role | Changed in v2 |
|---|---|---|
| `hands_driver.py` | Thin driver | yes (1.1, 1.2) |
| `hands_toy_tests.py` | Toy tests | yes (groups h, i added; writes v2 results) |
| `toy_test_results_v2.json` | Toy results | new |
| `scripts_v4_1/s2_reproduce_published.py` | v4.1 baseline reproduction, unmodified | new copy |
| `STUDY_HANDS_ADDENDUM_v1_2026-12-25.md`, `toy_test_results_v1.json`, `dry_run_counts_v1.json`, `SHA256SUMS_addendum_v1` | v1 record | unchanged |
| `_superseded/hands_driver_v1_before_hand2_unique_extreme_and_A8_fix.py` | v1 driver (`04f6e61b…0957`) | new copy |
| `_superseded/hands_toy_tests_v1_before_hand2_and_A8_tests.py` | v1 toy tests (`7b4a633d…2e8b`) | new copy |
| `SHA256SUMS_addendum_v2` | hashes | new |

## 3. Toy tests (synthetic records and mocked values only)

`python3 hands_toy_tests.py` → `toy_test_results_v2.json`: **125 of 125 passed** (v1: 96 of 96; the 96 v1 tests all still pass).

| Group | Passed |
|---|---|
| (a) route equivalence | 3/3 |
| (b) decision tables | 29/29 |
| (c) permutation floors | 21/21 |
| (d) pooled-only NO block | 5/5 |
| (e) exclusions and M-2/N-1 | 21/21 |
| (f) seed determinism | 11/11 |
| end-to-end toy pipeline | 1/1 |
| (g) refusal | 5/5 |
| (h) Hand 2 unique-most-extreme rule (new) | 17/17 |
| (i) integrity ramp A8, mocked values (new) | 12/12 |

Group (h) covers: the Checker's repro gives adjusted 0.0317 but Hand 2 is not meaningful and not YES (UNANSWERED); unique most extreme under both schemes with both passing gives Hand 2 YES, and overall YES with a MIXED note when Hand 1 is NO; unique under only the primary scheme, or only the pooled scheme, gives not YES; missing unique flags for Hand 2 give not meaningful; Hand 1 is unaffected; a Hand 2 pooled-only signal that is not unique still blocks NO; and the same four cases through `decide()` on synthetic inputs, with Hand 1 p-values 0.0004 and 0.0008 so the Holm family matches the Checker's repro.

Group (i) covers: mocked published values pass all four checks; all three arms are visited; for each arm, a rounded value off by 0.02 and an integer count off by 1 are detected; h2 is compared at 3 dp; and baseline mismatches (Q20 facing wins, manuscript turn %, ordinary choices) are detected.

Gate check: `--score` without `HANDS_STUDY_AUTHORIZED` is still refused.

## 4. Flags (not decided here)

- **F1. Hand 2 pooled-only NO block and unique-most-extreme.** As instructed, the pooled-only signal keeps the Holm and threshold conditions as written in §0.1 and §0.2, without a unique-most-extreme requirement. Because of the permutation floor, a Hand 2 test that is not unique most extreme can still reach pooled Holm ≤ 0.05 at a later Holm step (p = 2/126, adjusted 0.0317). Such a test would block Hand NO and give UNANSWERED, although §0.2 says Hand 2 "can effectively support only NO or UNANSWERED". Whether the Hand 2 pooled-only block should also require unique-most-extreme is left for Kim and Voynich Checker. Requiring it would make NO easier to reach for Hand 2, so the current choice is the conservative one.
- **F2. Scope of "pool-level values".** The ramp checks the three ZL evaluation arms. It does not check the comma-reading or IT2a sensitivity arms, or the Currier B full-pool descriptive values, which are also published. Adding them is possible if the Checker wants them.
- **F3. Baseline extras.** The manuscript-wide marked-join value (51.78%) and the Q20 two-join values (64.72 / 50.08) are published but not quoted in prereg §1, so they are not checked.
- **F4. Baseline reproduction gate.** `s2_score_common.require_authorization` lets the two published-reproduction sources through without `STUDY02_AUTHORIZED`. They are still reached only from `--score`, behind `HANDS_STUDY_AUTHORIZED` and `HANDS_STUDY_SCORING_APPROVED`. The baseline check reads Quire 20 and all manuscript lines, which are published inputs for a reproduction, not hands-study cells.
- **F5. "Both schemes".** The fix requires unique-most-extreme under both schemes, as specified. The prereg text (§0.2, §7.2) says "the single most extreme of the 126" without naming a scheme. Requiring both is the stricter reading.

The v1 flags D1, D2 and A1–A7, A9 stand as ruled by Voynich Checker.

## 5. Next steps (not done)

Voynich Checker re-review of this addendum v2, freezing and hashing, then Kim's separate written go-ahead before the single scoring run.
