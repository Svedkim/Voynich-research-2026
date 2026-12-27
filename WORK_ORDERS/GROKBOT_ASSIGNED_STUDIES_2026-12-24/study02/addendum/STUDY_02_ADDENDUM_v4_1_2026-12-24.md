# Study #2 — Script addendum to preregistration v2 · ADDENDUM v4.1

**Status:** DRAFT ADDENDUM v4.1 — bug fix only, AWAITING VOYNICH CHECKER REVIEW (new_test_authorized: false)

Date: 24 December 2026 (Oslo). Follows addendum v4 `STUDY_02_ADDENDUM_v4_2026-12-24.md`
(SHA-256 `8f6f3cda570320234d6654c9336d7396ef1e57e8c0878a72131ca6e8f878e438`), which is left unchanged in place.
Governing manifest until v4.1 is accepted: `SHA256SUMS_v4_2026-12-24`
(`6c975a31b025f1646f5aabb8e098496c32bbc43fa26beb98ebe43511d52c24f5`, 272 entries, all verify).

**Nothing has been scored for Study #2.** No target was computed on any Study #2 calibration or evaluation
arm, the Quire M stratum, any sensitivity reading, or any real comparator corpus. The v4.1 checks used only
tiny synthetic toy inputs and the structural smoke suite. The runner still refuses to run unless
`STUDY02_AUTHORIZED=1`, and `--nulls` is still locked at 1,999.

## The bug

Voynich Checker reviewed addendum v4 at 23:49 Oslo on 24 December 2026 and returned **FIX FIRST** for one
code bug. In `scripts_v4/s2_run_study02.py` line 168, `score_comparator` calls

```
r3 = T3.score_target3(ev, n_null=n_null, workers=workers)
```

`workers` is not a parameter of `score_comparator` and not a module global. `phase_b` sets
`workers = _WORKERS` at line 206, but that is local to `phase_b`. The first Phase B comparator would
therefore raise `NameError: name 'workers' is not defined`. The §5.5 path (line 191) already uses
`_WORKERS` and is correct. The v4 toy suite (101/101) did not catch this because no toy called
`score_comparator`.

## The fix

New folder **`addendum/scripts_v4_1/`**, a full copy of `scripts_v4/` (20 scripts). `scripts_v4/`,
`scripts_v3/` and `scripts/` are unchanged. One line changed in `s2_run_study02.py`:

```
-    r3 = T3.score_target3(ev, n_null=n_null, workers=workers)
+    r3 = T3.score_target3(ev, n_null=n_null, workers=_WORKERS)
```

`_WORKERS` is the module global set in `main()` from `--workers` (default: the safe cap), the same value
`phase_b` copies into its unused local `workers` and the same value the §5.5 path uses. So Phase B
comparators now use the same worker count as the rest of the run, and results do not depend on the worker
count (v4 parallel-identity checks).

| File | v4 SHA-256 | v4.1 SHA-256 |
|---|---|---|
| `s2_run_study02.py` | `4be896c00a7ef1a5e85975522cedd99a0474747d5a847dd2112e492ab9cd2893` | `76ffb0196729b248ea70daa80c1a0fccff97c2402c07e4a6a2ebe7e64afe008d` |
| `s2_toy_tests.py` | `95b32c38ed2b92b2b3aa39f137d855282863857ddff0025a521512983ae51e92` | `5a145582956866f17502643762578dc0a3d2fde868152a833b66e68624e04b2b` |

The other 18 scripts in `scripts_v4_1/` are byte-identical to `scripts_v4/`.

## The new test

Five checks were appended to `s2_toy_tests.py` (lines 445–551), all on toy inputs only:

1. `score_comparator` runs end to end on an underpowered toy comparator (n_null = 0, as in the 5.5 toy)
   and returns T1–T4, with T4 over the evaluation lines only.
2. `score_comparator` on the powered planted toy with 3 Target 3 nulls: its T3 summary equals a direct
   `score_target3` call on the same evaluation lines.
3. `score_comparator` output is identical with `_WORKERS` = 1 and 2.
4. `phase_b` runs end to end on a temporary directory of toy comparator JSONL files (two toy families,
   `kalevala` and `timm`, two k each, primary pool only) against a toy stand-in for the Phase A result,
   including the §5.5 descriptive path. The comparator loader gate labels its source
   `study02_comparator_<family>`, so the test sets `STUDY02_AUTHORIZED=1` for that one call and restores
   the previous value; only the toy files written by the test are read.
5. `STUDY02_AUTHORIZED` is restored after the `phase_b` toy.

Each call is wrapped so that a crash is recorded as a failed check rather than stopping the suite.

**Negative control:** the v4.1 toy suite run against the unfixed v4 `s2_run_study02.py` gives 102/106;
the four `score_comparator` / `phase_b` checks fail with `NameError: name 'workers' is not defined`
(`scoring_tests/v4_1_2026-12-24/toy_negative_control_v4_runner_with_v4_1_toys.log`).

## Static check

pyflakes 4.1.0 over every script (`scoring_tests/v4_1_2026-12-24/static_check_pyflakes_v4_v4_1.txt`):

- v4: `s2_run_study02.py:168:54: undefined name 'workers'` — the bug — plus
  `s2_run_study02.py:206:5: local variable 'workers' is assigned to but never used`.
- v4.1: the undefined-name report is gone. The unused local at line 206 remains: `phase_b` still copies
  `_WORKERS` into `workers`, which nothing reads now. It is harmless and was left unchanged so the fix
  stays one line.
- Other reports, identical in v3, v4 and v4.1, none a scoping error: unused imports (`s2_common.py` `os`,
  `random`; `s2_reproduce_published.py` `re`; `s2_score_common.py` `hashlib as _h`; `s2_smoke_tests.py`
  `random`; `s2_timm_wrapper.py` `os`) and unused locals (`s2_comparators_f1.py` `t`,
  `s2_target3_network.py` `full`). No other undefined name anywhere, including the Phase B and
  comparator paths.

## Test results

Both suites write fixed output names, so they were run in fresh scratch copies
(`/workspace/s2v41_work/toy_copy`, `/workspace/s2v41_work/smoke_copy`). No existing file was overwritten.

| Suite | Result | File |
|---|---|---|
| Toy tests | **106 / 106 passed**: the 101 v4 tests unchanged and passing, plus 5 new v4.1 checks | `scoring_tests/v4_1_2026-12-24/toy_test_results_v4_1_2026-12-24.json` |
| Structural smoke tests | **100 / 100 passed**; `smoke_results.json` byte-identical to the v4 and v3 results; Timm K=20 manifest and raw/conf files identical | `scoring_tests/v4_1_2026-12-24/smoke_results_v4_1_2026-12-24.json` |

## Approval

No locked rule, threshold, seed, null count, worker rule or decision rule changed. The fix only makes
Phase B use the worker count the run already resolved, which is what v4 intended. As Voynich Checker
noted, no new approval from Kim is needed beyond Checker review. Scoring still waits for Checker's
review and Kim's go-ahead.

Diffs: `scoring_tests/v4_1_2026-12-24/diff_v4_v4_1_s2_run_study02.txt`,
`scoring_tests/v4_1_2026-12-24/diff_v4_v4_1_s2_toy_tests.txt`. New manifest: `SHA256SUMS_v4_1_2026-12-24`.
