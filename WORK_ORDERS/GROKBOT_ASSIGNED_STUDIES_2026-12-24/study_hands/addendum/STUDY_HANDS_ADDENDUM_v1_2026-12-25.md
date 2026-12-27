# Study "Hands": code addendum v1

**Date:** 25 December 2026 (built after Kim's sign-off of preregistration v3 at 11:06 Oslo).
**Preregistration:** `../STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md`, SHA-256 `a1e0c589777014394c7bf56788ca0e34e5e2a55594e3667739ff268a154d2fe2` (verified by the driver before any mode runs).
**Status:** built on the box only. Not frozen, not reviewed by Voynich Checker, not filed to GitHub or Dropbox. **No scoring has been done.** `new_test_authorized: false` for scoring.

**Question-drift statement (§10):** this addendum does **not** change what the frozen question asks: "Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed?" It only implements the signed-off preregistration in code.

**Blindness statement.** No outcome measure (facing advantage M1, boundary drop M2, h2 M3, word-length SD M4, TTR) was computed on any real Voynich hand × section cell, pool or arm. The scoring functions were called only on synthetic toy records. On the real data the driver ran only in `--dry-run-counts` mode, which builds cells and training sets and prints counts. The integrity ramp (§8.2), which would score Study #2's own arms, was **not** run.

## 1. What was built

| File | Role |
|---|---|
| `hands_driver.py` | Thin driver: gates, pins, loading through the v4.1 loaders, exclusions, cells, M-2/N-1 rule, three training schemes, both scoring routes, exact permutation, bootstrap, Holm, ramps, decision tables, descriptive outputs, dry-run counts. |
| `hands_toy_tests.py` | Toy tests (a)–(g) on synthetic records only. Writes `toy_test_results_v1.json`. |
| `toy_test_results_v1.json` | Toy-test results: 96 of 96 passed. |
| `dry_run_counts_v1.json` | Dry-run counts on the real data for ZL, IT2a and comma. Counts only. |
| `scripts_v4_1/` | Byte-exact copies of Study #2 v4.1 files (see §2). |
| `_superseded/` | Earlier versions replaced during building (nothing deleted). |
| `SHA256SUMS_addendum_v1` | Hashes of all of the above. |

Outside this folder: `../STUDY_02_BIFOLIO_SPLIT_2026-12-24.json` (SHA-256 `7efa848a…953c4`), a byte-exact copy of Study #2's split file. It was added because the reused `s2_common.check_pins()` looks for it relative to its own location (`PREP = HERE.parent.parent`), which for the copied files is `/workspace/voynich-hands-study/`. Without it the gated loader stops with a missing-file error. The file is only hash-checked; the hands study does not use the split.

## 2. Reused Study #2 v4.1 code (unmodified)

All copies verified against `/workspace/voynich-study2-prep/addendum/SHA256SUMS_v4_1_2026-12-24` and, for the five named in §12, against the preregistration:

| File | SHA-256 | Why included |
|---|---|---|
| `s2_target1_swap.py` | `f0d136f3…d45c` | §12; `score_target1`, `cluster_stats_t1`, `t1_from_counts` |
| `s2_target2_twojoin.py` | `77135b5c…cdc9` | §12; `score_target2`, `t2_from_counts` |
| `s2_target4_entropy.py` | `50c8bdce…a116` | §12; `score_target4`, `ttr_at` |
| `s2_bootstrap.py` | `1e2e3137…3304` | §12; reference for the bootstrap |
| `s2_score_common.py` | `c6cd0ef3…0a93` | §12; gated loaders `voynich_records`, `voynich_reading_records` |
| `s2_common.py` | `944dc4d6…21c15` | imported by `s2_score_common` |
| `s2_run_study02.py` | `76ffb019…e008d` | integrity ramp §8.2 only (`score_voynich_arm`), inside `--score` |
| `s2_target3_network.py` | `6e2532de…23b6` | imported by `s2_run_study02` (not used for any hands measure) |
| `s2_verdicts.py` | `3f9666a1…4ac8` | imported by `s2_run_study02` |

## 3. Gates

- Every driver mode except `--toy` refuses unless `HANDS_STUDY_AUTHORIZED=1`. Checked before anything is read. Toy-tested (g).
- Real records are loaded only through the v4.1 loaders, which call `require_authorization()` and so also need `STUDY02_AUTHORIZED=1`. The driver never sets that variable. Toy-tested.
- `--score` additionally refuses unless `HANDS_STUDY_SCORING_APPROVED=1`. This is an extra guard added by this addendum (see §7, item D1). Toy-tested.
- `check_pins()` stops the run on any hash mismatch of the preregistration, Step 4A v0.6 (`1232410b…de9b`) or any reused file (exit ramp §8.1).

## 4. Preregistration → code map

| Prereg | Implementation in `hands_driver.py` |
|---|---|
| §3 input, token, line, bifolio, hand, section; single-token lines dropped; ZL primary, IT2a and comma sensitivity | `load_real('ZL' / 'IT2a' / 'comma')` via `voynich_records` / `voynich_reading_records`; `annotate()` adds `prev_locus` |
| §4.1 exclusions Q20 (T-1…T-6), M-1, A-1; frozen sites f75v, f84r, f108, Q20 | `EXCLUDED_BIFOLIOS`, `FROZEN_SITE_PAGES`, `apply_exclusions()` |
| §4.2 cells by line (`lfd_hand` × `illustration_code`); bifolio lists | `CELLS`, `in_cell()`, `EXPECTED_BIFOLIOS` (checked in dry run) |
| §4.3 / §5.5 Hand 2 text-only descriptive; TTR length-matched | `analyse_reading()`: descriptive block with bootstrap intervals, not tested; TTR at N = smaller cell's token count within each hand, plus unmatched full-cell TTR |
| §4.4 cell volumes | `cell_counts()`; dry run compares with `EXPECTED_VOLUMES` |
| §5.1 same-hand LOBO (primary), pooled LOBO (sensitivity), section-excluded same-hand (reported only); scored bifolio always excluded | `training_records(records_ex, bifolio, scheme, hand, section)` |
| §5.1 route 1 / route 2 | `score_unit_route1()` (one bifolio's cell lines, `training='calibration'`, exact training lines passed) and `score_unit_route2()` (training pool + the bifolio's cell lines, `training='published_leave_one_sheet_out'`, keep the scored bifolio). Route 1 is used for the analysis. |
| §5.1 M-2 rule | Training excludes every line of the scored bifolio (so all of M-2). Scoring uses `cell_records()`: only the cell's own lines, and `turn_ok` is set false when the previous retained line on the page is not in the cell. |
| §5.2 M1 = facing − whole-pair | `m1_value()`, `m1_components()` from `cluster_stats_t1` / `t1_from_counts` |
| §5.3 M2 = ordinary − turn; marked reported only | `m2_value()`, `m2_components()` from `_clusters` / `t2_from_counts` |
| §5.4 M3 h2 within word, M4 word-length SD | `t4_values()` from `score_target4`; with-space variants reported |
| §6.1 Δ = non-herbal − herbal; exact bifolio-label permutation; two-sided; ties count | `exact_permutation()` enumerates all C(n, k) assignments; p = (assignments with \|Δ\| ≥ \|Δ_obs\|) / N; records whether the observed labelling is the unique most extreme |
| §6.2 bifolio bootstrap, 10,000 replicates, seed 20261225, tables fixed | `bootstrap_delta()`; resampling identical to `s2_bootstrap` (toy-tested equal CIs); Δ draws = draw i of non-herbal minus draw i of herbal; 95% percentile interval |
| §6.3 thresholds 5.0 pp, 3.0 pp, 0.15 bits, 0.20 chars | `THRESHOLD` |
| §6.4 Holm: primary family of 4 (same-hand), sensitivity family of 4 (pooled), secondary family of 4 (M3, M4, same-hand) | `holm()`; section-excluded primary tests get their own reported-only Holm adjustment and enter no decision |
| §7.1 volume floors 200 lines, 150 joins, 3 bifolios | `decide()`, `VOLUME_FLOOR`; joins use the §4.4 line-join definition |
| §7.2 Hand 2 floor; floor-limited | `floor_limited()`; Hand 2 wording stored in the verdict |
| §8.2 integrity ramp | `integrity_ramp()` (inside `--score` only; not run) |
| §8.4 baseline-presence ramp, both cells of each hand, primary scheme | `decide()`: fires if M1 < 10 pp or M2 < 6 pp in either cell |
| §0.1 meaningful section change, pooled-only section signal, equivalence, NO blocks | `classify_test()` |
| §0.2 per-hand outcomes | `hand_outcome()` |
| §0.3 mapping, all 9 combinations, MIXED note, STOPPED | `MAPPING_0_3`, `overall_from_hands()`; `overall_from_tests()` recomputes the overall answer directly from §0.1 as a consistency check |
| §9 sensitivity runs never override ZL | IT2a and comma analysed under same-hand only and stored separately as reported-only |

## 5. Toy tests (synthetic records only)

`python3 hands_toy_tests.py` → `toy_test_results_v1.json`: **96 of 96 passed.**

| Group | Passed | What was checked |
|---|---|---|
| (a) route equivalence | 3/3 | Route 1 and route 2 give identical per-bifolio statistics (T1 counts; T2 space, turn, marked) for all 20 toy (cell, bifolio) units, in all three schemes, including the mixed M-2 and N-1 analogues. |
| (b) decision tables | 29/29 | Classification of meaningful / equivalent / wide / pooled-only / primary-only / opposite-direction tests; strict "entirely inside"; per-hand YES, NO, UNANSWERED; ramp and volume floor effects; **all 9 combinations of §0.3** with the MIXED notes; STOPPED; §0.1 direct cross-checks. |
| (c) permutation floors | 21/21 | Hand 1 C(26,3) = 2,600 and Hand 2 C(9,4) = 126 assignments; constructed unique-most-extreme gives p = 1/N (1/2600, 1/126); all-tied gives p = 1; 2/126 = 0.01587 > 0.0125 and 1/126 = 0.00794 ≤ 0.0125 under Holm; floor-limited flag; Holm reference values. |
| (d) pooled-only NO block | 5/5 | Both primary intervals equivalent but a pooled-only signal → hand UNANSWERED; overall NO blocked from either hand; pooled-only never gives YES; agreement of both schemes → YES. |
| (e) exclusions and M-2/N-1 | 21/21 | T-1, M-1, A-1 and frozen-site pages removed; M-2 biological cell has only biological lines, text-only cell only text-only lines; N-1 text-only only; scoring M-2 excludes all of M-2 from training; scoring M-3 includes all M-2 lines (same-hand, pooled) or only its text-only lines (section-excluded, biological scored); section-excluded training content; a join from a text-only line into a biological line on the same page is cut, within-cell joins kept. |
| (f) seed determinism | 11/11 | Same seed → identical bootstrap CIs for all 8 hand × measure combinations; driver bootstrap reproduces `s2_bootstrap.cluster_bootstrap` and `cluster_bootstrap_generic` CIs; exact permutation deterministic. |
| (g) refusal | 5/5 | `--dry-run-counts` and `--score` refused without `HANDS_STUDY_AUTHORIZED`; refused with `=0`; `--score` refused without `HANDS_STUDY_SCORING_APPROVED=1`; v4.1 loader refuses real load without `STUDY02_AUTHORIZED=1`. |
| end-to-end | 1/1 | Full pipeline (3 schemes, permutation, bootstrap, Holm, decisions) runs on the toy corpus; §0.1 and §0.3 answers agree. |

## 6. Dry run on the real data (counts only)

`HANDS_STUDY_AUTHORIZED=1 STUDY02_AUTHORIZED=1 python3 hands_driver.py --dry-run-counts`. No scoring function was called. Output: `dry_run_counts_v1.json`.

**ZL, cells (§4.4): all five match exactly** on pages, bifolios, lines, tokens, within-line pairs and line joins, and the bifolio lists match §4.2.

| Cell | Pages | Bifolios | Lines | Tokens | Pairs | Line joins (§4.4) | T2 turns (locus-consecutive) | Match |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Hand 1 herbal | 92 | 23 | 1,173 | 7,123 | 5,950 | 1,001 | 977 | yes |
| Hand 1 pharmaceutical | 16 | 3 | 223 | 2,161 | 1,938 | 179 | 179 | yes |
| Hand 2 herbal | 20 | 5 | 253 | 2,209 | 1,956 | 211 | 210 | yes |
| Hand 2 biological | 15 | 4 | 563 | 4,483 | 3,920 | 498 | 498 | yes |
| Hand 2 text-only | 4 | 2 | 166 | 1,657 | 1,491 | 144 | 135 | yes |

Pools: Hand 1 same-hand 1,396 lines / 26 bifolios (84.0% herbal); Hand 2 same-hand 995 / 10; pooled 2,675 / 42. All match §5.1.

**Training-set sizes: all 35 tabulated held-out bifolios match §5.1 exactly** for lines held out, same-hand training lines and bifolios, and pooled training lines and bifolios. Hand 1 pharmaceutical holdouts train on 1,301–1,357 lines from 25 bifolios; Hand 2 biological holdouts on 822–864 lines from 9 bifolios. N-1: same-hand 863 / 9, pooled 2,543 / 41, as tabulated. The scored bifolio is never in its own training set.

Section-excluded same-hand (reported only; not tabulated in the prereg): Hand 1 herbal holdouts train on 223 pharmaceutical lines / 3 bifolios (the "about 223" disclosed in §5.1); Hand 1 pharmaceutical holdouts on 1,173 herbal lines / 23; Hand 2 herbal holdouts on 742 lines / 5; Hand 2 biological holdouts on 432 lines / 7 (M-2: 385 / 6, since M-2's text-only lines go too).

Sensitivity readings (counts only, expected to differ from ZL): IT2a has 2,675 lines after exclusions, but Hand 1 herbal 1,172 and pharmaceutical 224 lines. Comma has 2,676 lines, pharmaceutical 224. These are reported here only.

## 7. Deviations, implementation choices and ambiguities (flagged, not resolved silently)

- **D1. Extra scoring guard.** `--score` needs `HANDS_STUDY_SCORING_APPROVED=1` in addition to `HANDS_STUDY_AUTHORIZED=1`. Not in the prereg; added so the driver cannot score by accident. It changes no rule.
- **D2. Two environment variables for real data.** Because the v4.1 loader gate is respected, real-data modes need `STUDY02_AUTHORIZED=1` as well. Setting it for the dry run was a gate pass, not a scoring authorization.
- **A1. Route 2 wording.** §5.1 route 2 says "pass the whole training pool for the scheme in LOBO mode, then keep per-bifolio statistics only for the cell's lines". Taken literally, one LOBO pass over the pool gives per-bifolio statistics that mix M-2's biological and text-only lines, and its turns and pairings could cross cell boundaries. Implemented instead per scored bifolio: the scheme's training lines for that bifolio plus that bifolio's cell lines, in LOBO mode, keeping the scored bifolio. This meets the M-2 rule and is identical to route 1 on toy records. Route 1 is the route used.
- **A2. "Entirely inside (−threshold, +threshold)".** Implemented as an open interval: a CI endpoint exactly equal to ±threshold is not equivalent. Probably immaterial, but it is a boundary convention.
- **A3. Bootstrap seeds per cell.** Each cell's bootstrap is started with seed 20261225, and Δ combines draw i of each cell. The prereg fixes the seed but not how it is applied across cells. Seed 20261226 is unused because permutations are enumerated exactly.
- **A4. Undefined permutation statistics.** If an assignment gives an undefined measure (for example no eligible swaps), it is left out of the extreme count but the denominator stays the full number of assignments. Not expected on the real cells.
- **A5. Sensitivity readings and schemes.** IT2a and comma are run under the same-hand scheme only. The prereg does not say whether they should also be run under pooled training.
- **A6. Section-excluded scheme for mixed bifolios.** For M-2 scored in the biological cell, "other sections" is taken as everything except biological; for M-2 or N-1 scored in the text-only cell, everything except text-only. The prereg says "the scored bifolio's own section", which is ambiguous for a bifolio with two sections.
- **A7. Join definitions.** The §4.4 "line joins" count consecutive retained lines in the same paragraph (line_in_paragraph), while T2 turns also require consecutive locus numbers. They differ in Hand 1 herbal (1,001 vs 977), Hand 2 herbal (211 vs 210) and text-only (144 vs 135). The volume floor (§7.1 "line joins") is checked with the §4.4 definition. All cells are far above 150 on either definition.
- **A8. Integrity ramp reference.** §8.2 says "Study #2's published pool-level values". The code checks the primary Currier B evaluation arm values quoted in §1, rounded as published. Which arms and rounding count as "exact" should be confirmed by the Checker.
- **A9. Split-file copy.** See §1. Needed only for the pin check of the copied loader.

## 8. Runtime estimate for the single scoring run

From toy timings (serial, one process):
- Per-bifolio scoring of all toy units, one scheme: about 0.05 s for 336 toy lines. The real run scores 2,378 cell lines × 3 schemes, plus the descriptive cell; scoring itself should take well under a minute per reading.
- M1/M2 bootstrap, 10,000 replicates: under 0.1 s per test.
- M3/M4 bootstrap, 10,000 replicates: about 41 s on toy Hand 1 (202 lines). It grows roughly linearly with tokens and with the number of bifolios, so real Hand 1 (1,396 lines, 26 bifolios) is estimated at roughly 5–10 minutes per measure per hand, and Hand 2 less.
- M3/M4 exact permutation recomputes the measure for every assignment: about 0.5 s for the toy Hand 1 set; real Hand 1 (2,600 assignments, more lines) is estimated at a few minutes.

Estimated total for ZL (3 schemes) plus IT2a and comma (same-hand): **about 1–2 hours, serial.** The driver is serial; the cap of 6 workers is respected because no workers are started. Memory is small (toy runs used well under 1 GB). Study #2's Phase A took about 9 minutes for its pool scoring, consistent with scoring not being the bottleneck here; the T4 bootstrap is.

## 9. Next steps (not done)

Voynich Checker review of this addendum, freezing and hashing, then Kim's separate written go-ahead before the single scoring run.
