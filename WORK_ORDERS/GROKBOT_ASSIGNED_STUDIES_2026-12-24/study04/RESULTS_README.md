# Study #4 results · CAR-R1D1R robustness and specificity

**Public replay.** See the [comparison input guide](../study02/addendum/inputs/README.md) for the source of the CREMMA mapping and how to reconstruct the exact Goethe text used here.

This folder records one locked scoring run of Study #4. Kim Svedberg authorized that run. The original preregistration, addendum, scripts and deviations log filed in PR #12 are unchanged.

**Overall result: NOT REPRODUCED. Gate: FAIL.**

The CAR-R1D1R parent signal did not survive the six-arm robustness protocol. Specificity came out SPECIFIC. That specificity result is descriptive only. Under preregistration §9.3 it does not rescue the overall result.

## Run

The final run is `run_2026-12-24d`. It ran on 24 December 2026 from 21:32:19 to 21:49:29 Oslo. The runner recorded status `OK` in [`study04_result.json`](results_2026-12-24/run_2026-12-24d/study04_result.json) (SHA-256 `201a85f8a07679b81909d4973c6c6d2dc30fd42c0e8297b0b65a4921c42d9368`). The governing code manifest is [`SHA256SUMS_v3_2026-12-24`](results_2026-12-24/addendum_fixed/SHA256SUMS_v3_2026-12-24) (SHA-256 `250b7967965164c257c0f01252d64c7e5215b27e2ecd1d1fe71ffaf29fed014d`).

The published parent value, reproduced in [`sanity.json`](results_2026-12-24/run_2026-12-24d/sanity.json), is Δ 0.014475086367733125 (lower bound 0.008430004866682158, N 18,983, B 50).

A longer write-up is in [`STUDY_04_RESULTS_SUMMARY_v2_2026-12-24.md`](results_2026-12-24/STUDY_04_RESULTS_SUMMARY_v2_2026-12-24.md) (SHA-256 `77284bb7c2f92e7e078b30319d0b32e7baeb364a9ac55f154ba4435c5ca311f4`). The numbers below were checked against the JSON files from run d.

## Robustness arms

Values are from [`robustness_arms.json`](results_2026-12-24/run_2026-12-24d/robustness_arms.json) and the decision block in [`study04_result.json`](results_2026-12-24/run_2026-12-24d/study04_result.json). Δ and the lower bound are rounded to four decimals. Holm used m = 6.

| Arm | Δ | Lower bound | p_boot | Decision |
| --- | --- | --- | --- | --- |
| T_IT | 0.0020 | −0.0051 | 0.316 | DIR |
| T_RF | 0.0083 | 0.0009 | 0.034 | DIR, not Holm-rejected |
| L_A | −0.0178 | −0.0313 | 0.987 | NEG |
| L_B | −0.0029 | −0.0129 | 0.655 | NEG |
| S_H | −0.0029 | −0.0125 | 0.697 | NEG |
| S_NONH | −0.0134 | −0.0222 | 0.989 | NEG |
| REF_INCL (reference, descriptive) | 0.0050 | −0.0017 | 0.108 | — |

There were no Holm rejections. All three axes were NOT_REPRODUCED: transcription, Currier and section. The overall robustness verdict is NOT REPRODUCED, and the gate is FAIL.

## Specificity

Specificity status is SPECIFIC. On the primary included-all stratum, the generic Voynich family Δ is 0.0872 with lower bound 0.0763 ([`voynich_generic_references.json`](results_2026-12-24/run_2026-12-24d/voynich_generic_references.json)). The controls' median Δ ran from −0.029 to −0.060 ([`controls.json`](results_2026-12-24/run_2026-12-24d/controls.json)). No control was comparable. This is descriptive context. It does not change FAIL under the preregistered rule.

## Deviations

Two code deviations were recorded, fixed with Kim's approval, and confirmed by Voynich Checker.

- Deviation 001: `s4_prescoring.py` looked up a top-level `stream_len` that generator controls do not record. After the fix, `s4_prescoring.py` hashes to `fe1dfa66554023bff1235c07e15b486ac7d0928a6da9c75c12b1cc2316caafc2`.
- Deviation 002: `s4_arms.py` used `ARM_LINE_FILTER.get(stratum)` and crashed on `included_all`. The fix is `ARM_LINE_FILTER.get(stratum, lambda d: True)`. After the fix, `s4_arms.py` hashes to `c3930d9bac757de3291c8dc6abe39b192b7bbe9d2e984ae5839f581686d5ea19`.

The original scripts on main remain the pre-fix files. The fixed scripts used for run d are in [`results_2026-12-24/addendum_fixed/`](results_2026-12-24/addendum_fixed/scripts/s4_prescoring.py). The store copies named `s4_prescoring.py` and `s4_arms.py` were still the pre-fix bytes; the filed `addendum_fixed` copies of those two names are the fixed files `s4_prescoring_fixed_2026-12-24.py` and `s4_arms_dev002_fixed.py`.

Deviation records:

- [`DEVIATIONS_LOG.md`](DEVIATIONS_LOG.md) on main is the original filing log and was left unchanged.
- [`DEVIATIONS_LOG_001_002_2026-12-24.md`](results_2026-12-24/DEVIATIONS_LOG_001_002_2026-12-24.md) is the store's top-level `DEVIATIONS_LOG.md`. Its bytes differ from main. That store file records deviation 001.
- [`DEVIATIONS_LOG_with_dev002_2026-12-24.md`](results_2026-12-24/DEVIATIONS_LOG_with_dev002_2026-12-24.md) records deviations 001 and 002. SHA-256 `c77c89155f01e907957cd357cbaee7d4c318e491bd9c2a6bcefa50ee4c2c6408`, matching the v3 manifest entry for `DEVIATIONS_LOG.md`.

Fix packets: [`FIX_REVIEW_PACKET_2026-12-24.md`](results_2026-12-24/FIX_REVIEW_PACKET_2026-12-24.md) and [`FIX_REVIEW_PACKET_DEV002_2026-12-24.md`](results_2026-12-24/FIX_REVIEW_PACKET_DEV002_2026-12-24.md).

## Earlier attempts and blinding

Attempt 1 (`run_2026-12-24`) died before scoring. Only [`run_2026-12-24.log`](results_2026-12-24/run_2026-12-24.log) is filed; that log is empty.

Attempt 2 (`run_2026-12-24b`) stopped at the pre-scoring check. Filed: [`run_2026-12-24b.log`](results_2026-12-24/run_2026-12-24b.log) and [`run_2026-12-24b/study04_result.json`](results_2026-12-24/run_2026-12-24b/study04_result.json) (status `STOPPED_PRESCORING_CHECK`, gate `NOT_RUN`).

Attempt 3 (`run_2026-12-24c`) scored the robustness arms, then crashed in `generic_voynich` on `included_all`. Filed: [`run_2026-12-24c.log`](results_2026-12-24/run_2026-12-24c.log). Run c wrote no `study04_result.json`.

Because of the run c crash, the robustness results were already known before run d. The specificity, gate and overall results of run d were therefore no longer blind. The robustness-arm file `robustness_arms.json` was byte-identical between runs c and d. `sanity.json`, `prescoring_check.json`, `coverage_tables.json` and `paired_descriptive.json` were also byte-identical between those two runs.

The attempt log is [`RUN_LOG_attempts_2026-12-24.txt`](results_2026-12-24/RUN_LOG_attempts_2026-12-24.txt).

## What is filed, and what is not

Filed under [`results_2026-12-24/`](results_2026-12-24/STUDY_04_RESULTS_SUMMARY_v2_2026-12-24.md):

- the v2 results summary, deviation logs, fix packets, attempt log and fix folders;
- the fixed code in `addendum_fixed/`;
- run d outputs except `control_corpora/`;
- earlier-attempt logs, and run b's `study04_result.json`.

Not filed: every `control_corpora/` folder, including the 59 MB of generated control texts from run d. Those files are generated outputs. The run d checksum file [`SHA256SUMS_run`](results_2026-12-24/run_2026-12-24d/SHA256SUMS_run) (SHA-256 `76b6ee5b86a197f1a3c3524437e32d5c807b608d2aec4e398ada9dadd92f58f1`) still lists them. Also not filed: `_superseded/` trees, unused preregistration drafts, and the first results summary that v2 replaced.

This filing does not change Senior v9.3, `new_test_authorized`, the overlap freeze, or any hold.

## Locked records already on main

- [Preregistration v3](STUDY_04_PREREGISTRATION_v3_2026-12-24.md)
- [Addendum v2](addendum/STUDY_04_ADDENDUM_v2_2026-12-24.md)
- [Original deviations log](DEVIATIONS_LOG.md)
- [Original scripts](addendum/scripts/s4_run_study04.py)
