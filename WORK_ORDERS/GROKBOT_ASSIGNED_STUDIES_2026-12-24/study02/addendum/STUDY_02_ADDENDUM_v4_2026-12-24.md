# Study #2 — Script addendum to preregistration v2 · ADDENDUM v4

**Status:** DRAFT ADDENDUM v4 — AWAITING VOYNICH CHECKER REVIEW AND KIM'S GO-AHEAD FOR SCORING (new_test_authorized: false)

Date: 24 December 2026 (Oslo). Supersedes addendum v3 `STUDY_02_ADDENDUM_v3_2026-12-24.md`
(SHA-256 `4e3a6980b945bc128c67d09b4378e51b1bbaed8b0be5b752f5d1d0744ead4c9d`), which is left unchanged in place.
Preregistration v2 `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`; split v2
`7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`.

**Nothing has been scored for Study #2.** No target was computed on any Study #2 calibration or evaluation
arm, the Quire M stratum, any sensitivity reading, or any Study #2 comparator scoring run. v4 tests used toy
inputs, structural smoke checks, the published Passage Networks 04 (PN04) input, and two comparator corpora
written by the v3 writer tests (CREMMA diplomatic, Naibbe), used for timing only. The runner still refuses to
run unless `STUDY02_AUTHORIZED=1`, and `--nulls` is still locked at 1,999.

## Approval

Voynich Checker reviewed addendum v3 at 22:39 Oslo: **READY FOR KIM**, no blockers, two items to settle
before scoring (the "recovered" rule and null runtime). At **22:42 Oslo on 24 December 2026** Kim approved
three amendments:

1. **Lock the ch/sh "recovered" rule:** recovered if ch, sh or ch+sh is among the tied classes.
2. **Keep the p < 0.005 cut locked and disclose the Monte Carlo uncertainty.** No borderline band.
3. **Runtime:** time one arm first; the 12 transcription-sensitivity readings become report-only; run the
   nulls in parallel.

## Where the v4 code is

New folder **`addendum/scripts_v4/`** (20 scripts, copied from `scripts_v3/`). `scripts_v3/` and `scripts/`
are unchanged. Only three files differ from v3: `s2_target3_network.py`, `s2_run_study02.py`,
`s2_toy_tests.py`. The other 17 are byte-identical to v3. Diffs: `scoring_tests/v4_2026-12-24/diff_v3_v4_*.txt`.

## Changes from addendum v3

### 1. Locked "recovered" rule (amendment 1)

`s2_target3_network.py`:
- `best_digraph_split` now also records every clean (junction, class, smaller piece). After selection it
  stores `selected['tied_marker_classes']`: the sorted classes that give a clean split at the **same
  junction** and with the **same smaller piece** as the selected split. Selection itself is untouched: the
  key `(-m, p, c)` and the lexicographic tie-break still choose the reported label `selected_digraph`.
- `score_target3`: **`marker_rule_ch_sh` (recovered) is TRUE iff `ch+sh`, `ch` or `sh` is among
  `tied_marker_classes`.** The v3 label-based result is kept as `marker_rule_selected_label_ch_sh` for
  disclosure. `tied_marker_classes` is also reported.
- S is unaffected: S is the smaller piece of the selected split (or 0 if the joint thresholds fail), and the
  label never enters it.
- Disclosure: on PN04 the selected label `ch+sh` is decided only by the lexicographic tie-break against
  `hd+he`, which marks exactly the same 59 passages. The tie-break stays as it is for the label.

`s2_run_study02.py`: `marker_rule` now also lists `tied_marker_classes` and the v3 label-based value, and a
new `marker_rule_definition` states the v4 rule.

Checks:
- PN04 (published input): selected `ch+sh`, pieces 59/138, S 59, **tied classes {ch+sh, hd+he}, recovered =
  TRUE**. Network 198/325/341, single-digraph diagnostic `dc` 1, as in v3.
- New toy: B lines `aachedy`/`aashedy`, so `aa` is a clean marker that sorts before `ch`. The label
  selected is `aa`, `ch+sh` is tied with it, and **recovered = TRUE**, while the v3 label rule gives FALSE.
- Planted v3 toy: selected `ch+he`; tied classes include `ch+sh`, so recovered = TRUE.

### 2. p < 0.005 cut kept (amendment 2)

No code change. The cut stays at p ≤ 0.005 for both null types (`shows_split`). No borderline band.
Disclosure, for the addendum and the report (template below): with 1,999 nulls the smallest attainable p is
1/2000 = 0.0005, and p ≤ 0.005 requires k = #{S_null ≥ S_obs} ≤ 9. The Monte Carlo standard error of p near
the cut is about sqrt(0.005 × 0.995 / 1999) ≈ **0.0016**. A p close to 0.005 could fall on either side of the
cut if the nulls were redrawn; it is reported as computed, with this uncertainty stated.

### 3. Runtime (amendment 3)

**3a. Sensitivity readings are report-only.** In `phase_a`, the 12 transcription-sensitivity readings
(IT2a, RF1b expanded, RF1b reduced, raw STA1 × 3 strata) call `score_voynich_arm(..., run_nulls=False)`.
They still compute the observed T1, T2, T3 and T4 descriptives, but run **no** Target 3 nulls. Each is
labelled `descriptive_only: true` with a `nulls_note`; its T3 has `shows_split: null` and, unless
UNDERPOWERED, `status: 'descriptive only: nulls not run ...'`.
Confirmed from the code: `res['decision'] = VD.phase_a_decision(...)` is computed before the sensitivity
loop, from the ZL primary and Currier A evaluation T1 values and the ZL evaluation T3 status of the three
strata. `phase_a_decision` takes only those three arguments. A toy check confirms the order in the source.
The comma sensitivity and the full-pool descriptive are not transcription readings and still run nulls if
powered, as in v3.

**3b. Parallel null loop.** `s2_target3_network.py` adds `null_S_lists(frags, n_null, stratum_key, workers)`.
- `workers <= 1` runs the original serial loop unchanged.
- `workers > 1` uses a forked `multiprocessing` pool. Each task is one (kind, i). A variable null i is drawn
  with `random.Random(BASE_SEED + 1000000 + i)`; a fixed null i starts from the hub built with
  `BASE_SEED` and uses `random.Random(BASE_SEED + 2000000 + i)`. This is exactly what `null_documents`
  does. Results are placed by (kind, i), so the S lists are in serial order whatever the scheduling.
- `score_target3(..., workers=1)`; the runner passes its worker count to every T3 call that runs nulls.
- Runner option `--workers N` (1 = serial). The default is the safe cap, or `STUDY02_WORKERS` if set.
  A value above the cap is refused. The worker count is recorded as `t3_workers` in the output. It does not
  affect any result.
- **Worker cap = min(nproc − 1, floor(10 GB / 1.6 GB)) = min(7, 6) = 6** on this box (8 CPUs). The 10 GB
  budget keeps memory well under 15 GB. Measured: PN04 peak RSS 1.64 GB per analysis (child peak 1.635 GB
  in the parallel run), so 6 workers ≈ 9.8 GB plus a small parent. The comparator runs peaked at about
  0.23 GB per process.

**3c. Timing** (details below). No result-preserving speed-up was implemented. Profiling one PN04 null
analysis shows about 99.9% of the time in the pairwise link search (`links` → `cost` → `lev`). The class
search takes 0.16 s. Null reconstructions change the tokens, so there is no invariant structure to cache
across nulls. The `lev` cache already persists within each process.

## Serial / parallel identity

| Test | Serial | Parallel | Identical |
|---|---|---|---|
| Toy planted network, 12 variable + 12 fixed nulls, workers 1 vs 2 (`null_S_lists` and full `score_target3`) | — | — | yes (toy suite) |
| PN04, 3 variable + 3 fixed nulls, v4 serial vs v4 6 workers | variable [14, 1, 0], fixed [0, 0, 0] | variable [14, 1, 0], fixed [0, 0, 0] | yes |
| PN04, same nulls, **v3** serial loop | variable [14, 1, 0], fixed [0, 0, 0] | — | yes, v4 = v3 |
| CREMMA diplomatic comparator, primary pool, evaluation scope, 3 + 3 nulls, 1 vs 6 workers | variable [2, 2, 5], fixed [2, 5, 4] | same | yes |
| Naibbe comparator, strict holdout, evaluation scope, 3 + 3 nulls, 1 vs 6 workers | all 0 | all 0 | yes |

Files: `scoring_tests/v4_2026-12-24/`.

## Timing (no Study #2 evaluation data used)

| Data | Observed T3 analysis | 3 + 3 nulls, serial | 3 + 3 nulls, 6 workers | Peak RSS |
|---|---|---|---|---|
| PN04 published input (manuscript-wide, component 198) | 160.7 s | 575.5 s (≈ 95.9 s/null) | 167.6 s (≈ 27.9 s/null wall) | 1.64 GB |
| CREMMA diplomatic comparator, primary pool, evaluation scope (568 lines, component 407, UNDERPOWERED: smaller piece 3) | 8.5 s | 27.4 s (≈ 4.6 s/null) | 5.1 s (≈ 0.85 s/null wall) | 0.23 GB |
| Naibbe comparator, strict holdout, evaluation scope (283 lines, component 2, UNDERPOWERED) | 3.4 s | 6.0 s | 0.8 s | 0.23 GB |

Parallel speed-up on PN04: 575.5 / 167.6 ≈ **3.4×** with 6 workers (uneven null costs and pool overhead).

Per **powered** T3 analysis (observed + 2 × 1,999 nulls) at 6 workers: PN04-like ≈ 31.1 h; CREMMA-like
≈ 0.94 h; Naibbe-like ≈ 0.15 h. Serial, the same analyses would take ≈ 107 h (PN04-like) or ≈ 5.1 h
(CREMMA-like).

Phase A counts: up to 7 T3 analyses with nulls (3 evaluation arms, 3 comma-sensitivity arms, 1 full-pool
descriptive), plus 12 sensitivity readings with observed analysis only.

| Phase A scenario | CREMMA-like | PN04-like (upper bound) |
|---|---|---|
| Worst case, all 7 powered | ≈ 6.6 h | ≈ 218 h (≈ 9 days) |
| Only the 3 evaluation arms powered (others observed only) | ≈ 2.9 h | — |

Phase B counts, from the writer-test K_eff values: 7 generator families × 3 pools × 20 = 420; prose and
CREMMA families on evaluation scope = 111; §5.5 full-pool descriptive (zero-shot families, primary pool) = 46;
**total 577 T3 analyses**.

| Phase B scenario | Estimate |
|---|---|
| All 577 UNDERPOWERED (observed only) | ≈ 0.8 h |
| All 577 powered, CREMMA-like | ≈ 543 h (≈ 23 days) |
| All 577 powered, PN04-like | ≈ 750 days (not realistic for Study #2-sized layouts) |

Blunt reading: the Study #2 arms are much smaller than PN04, so the CREMMA-like figures are the realistic
ones, and the two comparator corpora timed were both UNDERPOWERED, which would skip their nulls. Whether the
Voynich arms are powered is unknown until scoring. If many Phase B corpora are powered, Phase B takes days
to weeks at 6 workers. "Time one arm first" means: once Kim authorizes scoring, run the primary evaluation
arm's observed T3 analysis and read its floor before committing to the full null runs. That observed analysis
is itself a scored result, so it waits for Kim's go-ahead.

## Tests

| Suite | Result | File |
|---|---|---|
| Toy tests | **101 / 101 passed**: all 90 v3 tests unchanged and passing, plus 11 new v4 checks (tie toy ×3, planted toy tied classes, no-bridge toy, serial/parallel identity ×2, worker cap ×2, sensitivity `run_nulls=False`, decision order) | `scoring_tests/v4_2026-12-24/toy_test_results_v4_2026-12-24.json` |
| Structural smoke tests | **100 / 100 passed**; `smoke_results.json` byte-identical to the v3 result; Timm K=20 manifest and all 40 raw/conf files identical | `scoring_tests/v4_2026-12-24/smoke_results_v4_2026-12-24.json` |

Both suites write fixed output names, so they were run in scratch copies (`/workspace/s2v4_work/toy_copy`,
`/workspace/s2v4_work/smoke_copy`). No existing file was overwritten.

## Report template: disclosures to include

- Recovered rule (v4, Kim-approved 24 December 2026, 22:42 Oslo): recovered iff ch+sh, ch or sh is among the
  classes tied at the selected split (same junction, same smaller piece). Report `selected_digraph`,
  `tied_marker_classes`, and the v3 label-based value. State that the lexicographic tie-break selects the
  label; on PN04 `ch+sh` ties `hd+he`.
- p-value cut: p ≤ 0.005 for both null types, locked. With 1,999 nulls the minimum p is 0.0005 and k ≤ 9 is
  needed; the Monte Carlo SE near the cut is ≈ 0.0016. No borderline band.
- Sensitivity readings: descriptive only, no Target 3 nulls, never used in the Phase A decision.
- Runtime: worker count used (`t3_workers`), and that results are independent of it.
- Carry forward all v3 disclosures (amendment 4 is post-review; ZL only; Target 3 power unknown; §5.5
  descriptive).

## Manifest

`addendum/SHA256SUMS_v4_2026-12-24` is the governing manifest for v4. `SHA256SUMS_v3` still verifies.

## Remaining before scoring

Voynich Checker review of v4, then Kim's separate go-ahead for scoring.
