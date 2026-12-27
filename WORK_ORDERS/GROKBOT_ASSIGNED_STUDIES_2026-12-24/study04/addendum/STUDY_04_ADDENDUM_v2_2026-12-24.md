# Study #4 — code addendum v2 (CAR-R1D1R six-arm robustness + specificity control)

**Status:** DRAFT ADDENDUM — AWAITING VOYNICH CHECKER REVIEW AND KIM'S SIGN-OFF (new_test_authorized: false)

Date: 24 December 2026 (Oslo). Prepared for Kim Svedberg by Grok Bot.

Implements the Study #4 preregistration **draft v3** (`STUDY_04_PREREGISTRATION_v3_2026-12-24.md`, SHA-256 `08438f291f3a83c01a4d3e5c365ceca22de2ce977cdc24d6ce2aefe4eba134b8`), which supersedes draft v2 (`c679c5ac9d0b44251bef9050fd57b4f75aba99bb6616074f5a58c944b45ca3c9`, moved to `../_superseded/`) and draft v1 (`80360085e9c2b4038520d451911329ce040ecf10029fdd141e9fd334fa99e7ad`). Addendum v1 (`466f209941bfa58b6011301c5c8bf0eb80030bed33a1b772ac990a3c289ec7f9`) is kept unchanged in `_superseded/`.

**Changes in addendum v2 (Voynich Checker review of prereg v2 / addendum v1):**
1. Corrected axis rule (prereg v3 §9.2, Kim-approved 24 December 2026, 19:30 Oslo, t3549u "ok") in `s4_decisions.py`: an axis with exactly one NOT_EVALUABLE arm is WEAKENED if the evaluable arm is POS or POS_ATTENUATED, and NOT_EVALUABLE otherwise; never CONFIRMED, never NOT_REPRODUCED. An axis is CONFIRMED only when both arms are POS.
2. `overall_from_axes` returns UNDERPOWERED when any axis is NOT_EVALUABLE and no actual NOT REPRODUCED verdict applies; a NOT_EVALUABLE axis is never counted as NOT_REPRODUCED. The gate maps overall UNDERPOWERED / a NOT_EVALUABLE axis to UNDERPOWERED. Holm stays at m = 6 (unchanged; the NOT_EVALUABLE arm stays in the family).
3. `s4_common.py`: `PREREG` points at prereg v3 and is pinned to its hash; v2 and v1 are pinned at their `_superseded/` paths. New `pin_report()` returns the pin check result without exiting.
4. Runner: `hashes_ok` is computed from the actual pin check (`pin_report()` at the start, which writes INVALID and stops on mismatch, and again at the end), no longer passed as `True`.
5. New `scripts/s4_prescoring.py`: the first authorized run builds all control corpora before any scoring and checks generator lengths, the written corpus files and the Timm/Naibbe output; any failure writes `prescoring_check.json` and stops the run (`STOPPED_PRESCORING_CHECK`) before anything is scored or interpreted. The corpora built here are reused for scoring, so generators are not regenerated for scoring.
6. Descriptive upper bound defined (section 4).
7. Toy tests extended (110 tests). Previous `toy_results.json` and `sanity/S1b_S2_reproduction.json` moved to `_superseded/`; new records written. The S1b record now cites the prereg v3 hash.
8. Kim-approved (24 December 2026, 19:30 Oslo, t3549u "ok"): Naibbe as a gating control, the minimum of 20 blocks for a control to gate, and the corrected axis rule.

**What was run.** No Study #4 arm, stratum, paired analysis, coverage table or control was scored. The only real-data computations were:
- **S1b and S2**, reproductions of the published parent result on exactly the published inputs;
- **metadata-only checks**: input hashes, stratum template line counts, median eligible events per bifolio (to confirm the frozen M values and compute M for the remaining-bifolio layout), fitting-scope bifolio membership, and natural-control stream lengths (token counts only).

The toy tests use hand-built inputs, plus generator streams fitted on toy lines. The runner was invoked once without `STUDY04_AUTHORIZED` and refused, creating no output. Nothing in `/workspace/voynich-study2-prep/` was modified (Study #2 scripts were copied into `reused_s2/`), and the running `repro_study04_nulls.py` / `repro_study04_classes.py` processes were not touched. All runs used `PYTHONDONTWRITEBYTECODE=1`.

## 1. Files and SHA-256

| File | Role | SHA-256 |
|---|---|---|
| `scripts/car_core.py` | CAR estimator, byte-identical copy of the runbook `car_core.py` | `db7a489ab304d6074ef4df9a214af4fde0c29d3fe3542e3a8f230c3f71bdd01d` |
| `scripts/ivtff_parse.py` | IVTFF parser, byte-identical copy of the runbook `ivtff_parse.py` | `12ca460527b3255b7b5b643198038d674abb64d08fd73b38b6304c892e3a5f4c` |
| `scripts/s4_common.py` | pins, exclusions, strata, loaders, runbook retokenisation | `96c00b89cbd24195de5ef4a5b4e81687b8bcbe587952530c41531798f97a9882` |
| `scripts/s4_estimator.py` | calls `car_core.car` unchanged; descriptive training-support share and interval width, with a replay check | `b7c9816c5429395cd350e8149867d6cc6acdebc65400bd0fcd1df401f0dec0b5` |
| `scripts/s4_sanity.py` | S1b and S2 | `49b1fb8ed5117817847386bd93fdd756c59e8bf113b8df66ad93bbc639607e20` |
| `scripts/s4_arms.py` | six arms on included bifolios, REF_INCL, sensitivity strata, generic/R1 Voynich references | `28d8bbccd5d871b6cd9431605ececbfe45e1e99fa719c745d82ba63a7e5f3a66` |
| `scripts/s4_decisions.py` | Holm, arm classes, axes, overall, gate mapping | `a7970f7a4f49a1e1956f32ddcaa8c765019aea06521f7098dca974d928b27a79` |
| `scripts/s4_coverage_paired.py` | IT/RF coverage counts (§8.1), paired common-eligibility (§8.2, descriptive) | `cfa0b87477ab5a2ddd50d826d319ff38956c58ea3d309bb81c6630b94bb1ee94` |
| `scripts/s4_generic_family.py` | generic family classifier, frozen primary and sensitivity class tables | `36e10e379ba6e2946f0cdb7cc87bae220e5b6cfb360858a909641306adb55b44` |
| `scripts/s4_caesar.py` | Caesar, De bello Gallico I–III loader | `6c6925121b36854ca2dbd6ed098d66c5aba4bde62554dd486287178803539327` |
| `scripts/s4_layout_chunks.py` | stratum layout templates, block cutting, stretches, generator corpora, upper median | `18352658d057e160e2e653e09c9a9af8b75f9e037e9ff511bbe087cb927ecfa2` |
| `scripts/s4_fitting_scope.py` | Study #4 fitting scope (Study #2 calibration-half included bifolios) and remaining bifolios | `5dd57ee63b2faffe25e983c79cdc6bfb4a8a4da4a1c91b8a2628d78fb4de9edc` |
| `scripts/s4_control_corpora.py` | control streams and control-corpus writer | `66f541fb561b27026b4d0f65a76d6c7c5bd304e2c253e37de3b5d1b198fa4055` |
| `scripts/s4_comparable.py` | control summaries, comparable-strength rule, specificity verdict | `6b19b59cf962e117d709757282d3b8012524069118cebd1aee4c286a81debb5b` |
| `scripts/s4_prescoring.py` | pre-scoring check of the first authorized run (generator lengths, corpus files, Timm/Naibbe output) | `621b5bf1952a79f638d6a64ad479ca3d809d2542014fbcb363b8f35099e8240f` |
| `scripts/s4_run_study04.py` | single runner; refuses unless `STUDY04_AUTHORIZED=1`; pin check, pre-scoring check before scoring | `9dfd26da91418c3740d2a5067bc46632c0c5f19cb5ccd4e7b91e914dbc27459c` |
| `scripts/s4_toy_tests.py` | toy tests | `77d6a670f2cab55acd7d5dd2c36a4bcd7d3b7703f9aca59aae3ffa919d03e214` |
| `toy_results.json` | toy test output (v2 rerun) | `cdf81729180271a9d511a1feb31a7502551c8e5ff3e60c60d88b820f281718d5` |
| `sanity/S1b_S2_reproduction.json` | S1b/S2 output (re-issued, cites prereg v3) | `0874ac24c9262d4fdc26080477e472758e4b8834520774329eb7deedd5ee9f8c` |

Reused Study #2 addendum scripts, byte-identical copies in `reused_s2/` (originals untouched):

| File | SHA-256 |
|---|---|
| `s2_common.py` | `944dc4d6db4caf47a1c7aae4043ceab55ce957e778b53c4ddae8d6d5bd821c15` |
| `s2_comparators_f1.py` (CREMMA diplomatic, prose loaders) | `dd5ea906f4ae4783da8b9e75ea165e2b52e819696c501f060a72153d84d54a2d` |
| `s2_timm_wrapper.py` | `913f074e85b1b6df2d5470866d0ebf24c4856ff107382b43cc3c4f49b63f7b1b` |
| `s2_cardan_rugg.py` | `377e1bca3f688becedb717baf825775a13f8156f533b31dcf48506726656dec8` |
| `s2_markov_baselines.py` | `8baf1c78484150c54c827e0513e505c74aea8ba6334d008f70d3529b640b96c1` |
| `s2_naibbe_wrapper.py` | `d5f68aa320be941594383dd44cafad7c5f8b91122656516ac2a3f82712cbccdf` |
| `s2_voynich_calibration.py` (copied for reference; Study #4 uses its own `s4_fitting_scope.py`) | `1fbdbe0ef532396c51849096e63ac11a1b6226182c11e46c316b5dc2de0fd684` |
| `car_robust_runbook_reference.py` (runbook driver, reference only) | `1d4a988b0fdef313777a8f8a763f87152e70edc185856135716e395ea08d962d` |

`addendum/timm` is a symbolic link to `/workspace/voynich-study2-prep/addendum/timm`, because the copied Timm wrapper looks for the jar, `conf.properties` and Java runtime beside its own addendum folder. The jar is pinned by the wrapper (`dc9b2f3c…fef8`).

## 2. S1b and S2 reproduction (published inputs only)

| Check | Result | Published | Match |
|---|---|---|---|
| S1b N | 18983 | 18983 | exact |
| S1b B | 50 | 50 | exact |
| S1b Δ | 0.014475086367733125 | 0.014475086367733125 | exact (bitwise) |
| S1b LB | 0.008430004866682158 | 0.008430004866682158 | exact (bitwise) |
| S1b eligible family events | 19197 | 19197 (runbook) | exact |
| S2 token lists identical to Step 4A | 3986 / 3986 lines, 0 missing loci | 3986/3986 | exact |
| S2 rebuilt result | N 18983, B 50, Δ 0.014475086367733125, LB 0.008430004866682158 | same | exact |

Status: **PASS**, identical to the previous record. The record now cites prereg v3 (`08438f29…34b8`) and the superseded v2 and v1 pins. S1a (official executor) was skipped; it is optional, and the runbook allows relying on S1b. Runtime: Python 3.13.5, NumPy 2.5.5 (the published run used NumPy 2.3.5; the runbook notes bit-identical reproduction with 2.5.4). All input pins matched.

## 3. Toy tests

**110 / 110 passed** (`toy_results.json`; 85 previous tests, one of which encoded the old one-NOT_EVALUABLE-arm reading and was replaced, plus 26 new tests). Coverage:
- **Estimator:** `car()` equals an independent brute-force implementation on random toy events; a hand-computed 2-bifolio case gives Δ = log(7.5/4.5); rare/unseen pooling matches brute force; the diagnostic replay equals `car()`; event positions and paragraph-start/non-P0 dropping are as defined.
- **Holm:** step-down stop; strict `<` at 0.05/6; second threshold 0.05/5.
- **Classes:** attenuation bar = 0.0072375431838665625; POS, POS at the bar, POS_ATTENUATED, DIR, NEG, NEG at 0, NOT_EVALUABLE at B = 7.
- **Axes / overall / gate:** all axis and overall rules; PASS, FAIL (non-specific), INVALID (sanity and hash), SPLIT (axes disagree; within-axis POS vs NEG), MIXED, UNDERPOWERED (arm NE; specificity NOT_EVALUABLE under the v2 edge case), FAIL overriding UNDERPOWERED.
- **Generic family:** nine hand-built tokens for the primary tables; 36 families; sensitivity table moves EVA `u` to V and U+E000 to K.
- **Coverage and paired:** hand-built ZL/alternative lines with a missing locus, a line with a different token count and a token without a family; paired positions identical on both sides.
- **Caesar cleaner:** hand-built HTML; headings, navigation, chapter/section markers, bracketed editorial text and footer removed; ligature and accent normalized.
- **Layout/blocks:** cyclic template repetition, partial tail discarded, blocks closed once ≥ M, disjoint stretches, fallback single corpus, generator corpus of exactly B_s blocks, upper median for odd and even counts, block ids as resampling units.
- **Metadata-only on real Step 4A:** frozen M reproduced for all six strata (included 224.5 → 225, L_A 171, L_B 312, strict 9 281, S_H 175.5 → 176, S_NONH 515); remaining-bifolio layout: 21 bifolios, median 220 → M = 220; fitting scope 21 fitting + 21 remaining = 42, no excluded bifolio, I-1/J-1 in remaining.
- **Comparable/specificity:** comparable yes/no cases, short control not gating, SPECIFIC, NON_SPECIFIC, NOT_EVALUABLE when Voynich LB ≤ 0 or Δ ≤ 0, UNDERPOWERED when no natural control gates, even-K upper median.
- **Generators:** Cardan/Rugg flat stream and the three Markov baselines give 500 tokens, deterministic in seed; Cardan differs across seeds (toy fitting lines).
- **Corrected axis rule (v3):** one NE + POS and one NE + POS_ATTENUATED → WEAKENED; one NE + DIR and one NE + NEG → NOT_EVALUABLE; one NE arm never gives CONFIRMED or NOT_REPRODUCED; CONFIRMED only when both arms POS; NOT_EVALUABLE axis → overall UNDERPOWERED (also with one NOT_REPRODUCED axis); actual NOT REPRODUCED takes precedence; Holm m = 6 kept with a NOT_EVALUABLE arm; gate UNDERPOWERED for a NOT_EVALUABLE axis.
- **Pins:** `pin_report` ok on real pins; wrong expected hash and missing file → not ok; `PREREG` is prereg v3.
- **Pre-scoring check (hand-built toy corpora):** valid corpora pass; short generator, missing corpus file, altered corpus file, non-reproducible Timm output, non-deterministic Naibbe output and unexpected file each fail.
- **Guards:** exclusions remove T-1 and M-1 as whole bifolios; runner refuses without `STUDY04_AUTHORIZED=1`; reused copies and input pins match.

## 4. Design choices implemented (details for review)

- **Estimator:** reused unchanged (`car_core.car`). Training-support share (share of scored events whose token was `<RARE_OR_UNSEEN>`) and a descriptive upper bound (9500th ascending replicate) with interval width are computed by replaying the same fold arithmetic; the replay must equal `car()`'s Δ bitwise or the run stops.
- **Axis with one NOT_EVALUABLE arm:** replaced by the corrected axis rule (prereg v3 §9.2, Kim-approved 24 December 2026, 19:30 Oslo, t3549u).
- **Paired analysis (§8.2):** paired positions are scored with the unchanged estimator, training on the paired events of the other bifolios (subset of the population). Voynich Checker accepted this; prereg v3 §8.2 states that the paired analysis is reported beside the arms, not as a numeric check on them, because its training support differs.
- **Descriptive upper bound** (definition, matching `s4_estimator.py` `bootstrap_upper`, l.55–56): the **9,500th** bootstrap replicate in ascending order (1-based), i.e. the upper one-sided 95% bound, taken from the same replicate sequence that `car()` uses for the lower bound (10,000 replicates, PCG64 seed 20260813). The descriptive interval width is this upper bound minus the lower bound. It is **never used in any decision rule**.
- **Coverage "whole lines token-identical to ZL"** counts eligible lines (P0, not paragraph-start) whose tokens equal the Step 4A tokens.
- **Layout templates:** Step 4A P0 lines in file order (manuscript reading order), including paragraph-start lines, which are dropped from events; L_A/L_B by line-level Currier; strict-holdout = Currier B lines of the 9 strict bifolios. The template repeats cyclically as a layout pattern; the token stream is never wrapped.
- **Caesar:** only body `<p>` elements; chapter markers, section numbers and all square-bracketed spans (including editorial deletions such as `[et P.]` and bracketed text) removed; Study #2 normalization. Stream length 15,770 tokens (count only).
- **Natural streams (token counts only):** CREMMA diplomatic 57,887; Forme of Cury 10,921; Viandier 12,905; Kalevala 68,287; Faust trimmed 30,892; Caesar 15,770. Primary template 19,806 tokens. So on the primary layout Forme of Cury and Viandier give no complete 42-block stretch and fall back to a single corpus of all complete blocks; whether they reach 20 blocks is known only when controls are built (authorized run).
- **Cardan/Rugg:** Study #4 emits a flat token stream with the same table, inventories, parameters and refill rule as Study #2, but without the line-edge slot rules, because the generator's own lines are discarded and the stratum layout is imposed afterwards.
- **Timm:** `text.lines_to_create` raised to 12,000 so the stream covers the largest budget; otherwise as shipped.
- **Fitted controls** (Cardan/Rugg, three Markov baselines) are fitted on the 21 fitting bifolios, laid out on the remaining 21 bifolios' layout (M = 220, 21 blocks per corpus) and compared with the Voynich generic result on the remaining bifolios. If that remaining-bifolio Voynich generic Δ ≤ 0 or LB ≤ 0, specificity cannot pass.
- **Naibbe** is treated as a generator (K = 20, seeds 20261224 + k, exactly B_s blocks) and gates.

## 5. Parameter counts

| Component | Free/fitted parameters | Fixed settings |
|---|---|---|
| CAR estimator | 0 | Jeffreys +1/2, rare threshold < 2, seed 20260813, 10,000 replicates, LB = 500th |
| Generic family | 0 | 4 length bins × 3 × 3 classes; two frozen class tables |
| Decisions | 0 | FWER 0.05, MIN_B 8, attenuation bar 0.5 × parent Δ, comparable factor 0.5, ≥ 20 blocks |
| Blocks | 0 | frozen M per stratum; remaining layout M = 220 |
| Caesar / prose / CREMMA loaders | 0 | normalization rules |
| Cardan/Rugg | tables from fitting lines | rows 36, offsets (0,1,2), blank 0.25, refill 0.5 (edge probabilities unused in the flat stream) |
| Markov char 2/3-gram, word bigram | count tables from fitting lines; no free scalars | add-one smoothing |
| Timm | about 20 shipped settings | seed; lines_to_create 12,000 |
| Naibbe | shipped tables | shipped settings, seed |

## 6. Gaps and open points

1. The runner's full path has never been executed, by design (not authorized). Only its refusal was tested. The first authorized run therefore starts with the pre-scoring check (`s4_prescoring.py`), which builds all control corpora and verifies generator lengths, the written corpus files and the Timm/Naibbe output before anything is scored or interpreted; it stops on failure.
2. Metadata-only block counts (Voynich Checker's review) are recorded in prereg v3 §11.3: primary stratum Cury 29 and Viandier 35 blocks (fallback corpora, both gate); secondary strata Cury does not gate on L_B (13), strict-9 (18) or S_NONH (12); Viandier and Caesar do not gate on S_NONH (12); at least one natural control stays evaluable everywhere.
3. Kim approved in writing on 24 December 2026, 19:30 Oslo (t3549u "ok"): Naibbe as a gating control, the minimum of 20 blocks for a control to gate, and the corrected axis rule. Kim's sign-off of the whole preregistration v3 and this addendum, after Voynich Checker's review, is still required before any scoring.
4. Cardan/Rugg without line-edge rules differs from the Study #2 generator; disclosed above and now also in prereg v3 §11.1.
5. Coverage tables and matched denominators are computed only inside the authorized runner; matched denominators (scorable N per arm) come from the arm results.
6. The pre-scoring repeat check regenerates each Timm and Naibbe seed once more (Naibbe twice) to test reproducibility; this adds runtime to the first authorized run.
