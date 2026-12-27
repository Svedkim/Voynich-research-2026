# Voynich Checker review packet — Study #2 addendum v4 (24 December 2026)

Status: DRAFT, awaiting review. **No Study #2 arm has been scored.** Scoring needs Kim's separate go-ahead.

## Documents
- Addendum v4 (new): `addendum/STUDY_02_ADDENDUM_v4_2026-12-24.md`: `8f6f3cda570320234d6654c9336d7396ef1e57e8c0878a72131ca6e8f878e438`
- Addendum v3 (unchanged): `4e3a6980b945bc128c67d09b4378e51b1bbaed8b0be5b752f5d1d0744ead4c9d`
- Governing manifest: `addendum/SHA256SUMS_v4_2026-12-24` (new). `SHA256SUMS_v3` (`26a52376…e8d1`) still verifies.
- Kim approved the three amendments at 22:42 Oslo, after your READY FOR KIM at 22:39.

## Code: `addendum/scripts_v4/` (new folder; `scripts_v3/` unchanged)
| Script | SHA-256 | vs v3 |
|---|---|---|
| s2_target3_network.py | `6e2532ded3cfb4b87189c693db198a90bfd4eb1fea1099d17200ee4e3c4223b6` | changed: tied classes, recovered rule, parallel nulls, worker cap |
| s2_run_study02.py | `4be896c00a7ef1a5e85975522cedd99a0474747d5a847dd2112e492ab9cd2893` | changed: sensitivity readings run_nulls=False and labelled descriptive-only; --workers; marker_rule fields |
| s2_toy_tests.py | `95b32c38ed2b92b2b3aa39f137d855282863857ddff0025a521512983ae51e92` | changed: 11 new v4 checks |
The other 17 scripts are byte-identical to v3. Diffs are in `scoring_tests/v4_2026-12-24/`.

## Please check
1. **Recovered rule.** Recovered iff ch+sh, ch or sh is in `tied_marker_classes`: clean classes at the same junction with the same smaller piece. Selection and the lexicographic tie-break are unchanged, and so is S. PN04: tied {ch+sh, hd+he}, recovered TRUE. Tie toy: label `aa`, `ch+sh` tied, recovered TRUE (v3 label rule would say FALSE).
2. **Sensitivity readings.** The 12 readings run no T3 nulls and are labelled descriptive-only. `phase_a_decision` is computed before them from ZL evaluation arms only. The comma sensitivity and full-pool descriptive still run nulls if powered.
3. **Parallel identity.** Each null (kind, i) uses the same seed as `null_documents`, and results are placed by index. workers ≤ 1 is the original serial loop. PN04 3+3 nulls: v3 serial = v4 serial = v4 with 6 workers = variable [14, 1, 0], fixed [0, 0, 0]. Toy and two comparator corpora also identical.
4. **Worker cap** = min(nproc−1, floor(10/1.6)) = 6. `--workers` above the cap is refused. The output records `t3_workers`.
5. **p cut** unchanged at ≤ 0.005. Monte Carlo SE ≈ 0.0016 disclosed; no borderline band.
6. **Timing.** PN04 observed 160.7 s; 6 nulls serial 575.5 s, 6 workers 167.6 s (3.4×). Comparator CREMMA primary evaluation scope: observed 8.5 s, 6 nulls parallel 5.1 s. Estimates are in the addendum. Phase B worst case is about 23 days if all 577 analyses are powered. No speed-up was implemented: about 99.9% of the time is the pairwise link search, and nothing is invariant across nulls.

## Test results
- Toy: 101/101 (`scoring_tests/v4_2026-12-24/toy_test_results_v4_2026-12-24.json`).
- Smoke: 100/100, byte-identical to v3 (`scoring_tests/v4_2026-12-24/smoke_results_v4_2026-12-24.json`).

## Notes
- The timing runs on comparator corpora called `null_S_lists` directly, so nulls were computed although both corpora are UNDERPOWERED. This was for timing only; no Study #2 result was produced.
- "Time one arm first" on a Study #2 arm is itself scoring and waits for Kim's go-ahead.
