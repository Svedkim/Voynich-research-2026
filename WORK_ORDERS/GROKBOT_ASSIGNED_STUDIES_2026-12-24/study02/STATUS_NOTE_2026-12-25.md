# Study #2 · status note · 25 December 2026

This note sits beside the completed Study #2 filing. It does not edit hashed records.

## Addendum v4.1

The hashed addendum [`addendum/STUDY_02_ADDENDUM_v4_1_2026-12-24.md`](addendum/STUDY_02_ADDENDUM_v4_1_2026-12-24.md) still carries the pre-review line “AWAITING VOYNICH CHECKER REVIEW”. That line is historical. The addendum file is unchanged.

Voynich Checker reviewed addendum v4.1 as **READY FOR KIM**. Kim authorized Phase A and Phase B. The study is completed. The filed verdict is **H2-joint NOT SUPPORTED**; Target 3 is underpowered and closed for now. Results: [`RESULTS_README.md`](RESULTS_README.md) · [`run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md`](run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md).

## Known store drift against `SHA256SUMS_v4_1`

A check of the included files against [`addendum/SHA256SUMS_v4_1_2026-12-24`](addendum/SHA256SUMS_v4_1_2026-12-24) finds 168 of 175 included entries matching. The other 7 included entries fail. This is known store drift, already disclosed in the results README. The failing included entries are:

- `scripts/s2_run_study02.py`
- `scripts/s2_score_common.py`
- `scripts/s2_target3_network.py`
- `scripts/s2_target4_entropy.py`
- `scripts/s2_toy_tests.py`
- `scoring_tests/toy_test_results.json`
- `smoke/smoke_results.json`

Five of those seven sit in the older unversioned `scripts/` folder. The governing code that actually ran is [`addendum/scripts_v4_1/`](addendum/scripts_v4_1/). All 20 scripts in that folder verify against `SHA256SUMS_v4_1_2026-12-24`.

Held-off paths (`_superseded/`, `timm/`) are absent from this GitHub filing and are outside the 175 included entries.

This note authorizes no new test. `new_test_authorized` remains false.
