# Study #2 results · 4-target joint benchmark on non-Q20 quires

**Completed 25 December 2026.** Verdict: **H2-joint NOT SUPPORTED for the tested parameterizations.** Target 3 is underpowered and closed for now.

This folder files the completed Study #2 run. The earlier preregistration, split and split script already on `main` under `WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/` are left unchanged. The copies here are byte-identical to those `main` files.

## Authorization and run times

Kim Svedberg gave written authorization for the run. Phase A ran on 24 December 2026 from 23:55 to 25 December 00:04 Oslo. The successful Phase A log records start `2026-12-24 23:55:07 CET` and end `2026-12-25 00:03:59 CET`. Phase B ran on 25 December 2026 from 00:23:55 to 01:52:31 Oslo. All 14 comparator families exited 0.

Governing records:

- [Preregistration v2](STUDY_02_PREREGISTRATION_2026-12-24.md) · SHA-256 `56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892`
- [Frozen bifolio split](STUDY_02_BIFOLIO_SPLIT_2026-12-24.json) · SHA-256 `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`
- [Split script](make_split_v2.py)
- [Phase B decision record](addendum/PHASE_B_DECISION_2026-12-25.md) · SHA-256 `4d2a36d02464e0496d37e53dcaa4047878b21ff97bf74b9f5c55a89f81fdb615`
- [Phase A results](run_phaseA_2026-12-25/results_phaseA.json) · SHA-256 `1562a34dd09d1fc4e4c0f9a4c5f1b1e5fc43431e0df17b0db548dfd4be5d7d5a`
- [Combined verdict](run_phaseB_2026-12-25/combined_verdict.json) · SHA-256 `12de96ace925939d8fd58ba6667198edff08bba01e4545d5ce058e41884341c1`
- [Results summary](run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md) · SHA-256 `edf047745538ac5c2f7c2faff4c208d7ff54804a2969b923f4a86361de92a55e`

## Verdict

H2-joint is not supported for the tested parameterizations. All 14 generator and comparator families FAIL on the primary Currier B arm, the strict holdout and the Currier A arm. Every family is CONSISTENT across primary Currier B and Currier A.

Naibbe passed only Target 4 on the primary arm. `markov_char3` showed a facing advantage of +23.32 percentage points on the primary arm (facing 75.11% versus whole-pair 51.78%) but overshot the Voynich facing value of 69.59%, so Target 1 still failed.

Target 3, the `ch`/`sh` split, was UNDERPOWERED on all three Voynich arms. The largest network components were 4, 2 and 3 against the floor of 30. Of 577 comparator Target 3 analyses, 0 were powered.

## Voynich Phase A primary Currier B values

These figures are the ZL evaluation-arm values in `results_phaseA.json` and `combined_verdict.json`:

- Target 1: whole-pair 54.756%, facing 69.588%
- Target 2: ordinary spaces 62.129%, line turns 51.107%
- Target 4: h2 1.934, word-length SD 1.812, TTR 0.347

Phase A decided to proceed to Phase B. The Target 1 exit ramp did not fire.

## Locked rules approved by Kim on 24 December 2026 at 22:42 Oslo

- `ch`/`sh` counts as recovered if `ch`, `sh` or `ch`+`sh` is among the tied classes.
- The p ≤ 0.005 cut stays locked. Monte Carlo uncertainty is disclosed. There is no borderline band.
- The 12 transcription-sensitivity readings are report-only.

## Code addendum v4.1

Addendum v4.1 changes one line in `s2_run_study02.py`: `workers=_WORKERS`. The filing record states that Voynich Checker confirmed this fix as READY FOR KIM. The filed addendum v4.1 text itself still carries its pre-review status line. Governing code is `addendum/scripts_v4_1/`. All 20 scripts in that folder match `SHA256SUMS_v4_1_2026-12-24`. See the [status note of 25 December 2026](STATUS_NOTE_2026-12-25.md).

## What is filed here, and what is held elsewhere

**Public inputs.** The [source and restoration guide](addendum/inputs/README.md) explains how to recover the trimmed Goethe text used by Studies 2 and 4. The counts below describe the original filing. The public edition omits one additional input, the trimmed play. Its expected hash remains in the study manifests.

Original filing included preregistration v2, split, addendum except `_superseded/` and `timm/`, Phase A outputs, Phase B logs, per-family chunk results, combined verdict and results summary.

Held off GitHub:

- `addendum/_superseded/`
- `addendum/timm/`, including the Java runtime and the Timm jar
- every `run_phaseB_2026-12-25/chunks/*/corpora/` folder
- `addendum_bundle.tar.gz`
- the top-level `run_phaseA_2026-12-25__*` duplicates
- `__pycache__`

The Phase B comparator corpora stay on Grok Bot's computer. They can be regenerated with the pinned generators in `addendum/scripts_v4_1/`. The store copy of those corpora is partial, about 16 MB across three chunk folders, and was not added.

`SHA256SUMS_run` in the Phase B folder verifies every listed file in this filing. Those lists do not include the excluded corpora. In `addendum/`, 168 of the 175 included `SHA256SUMS_v4_1_2026-12-24` entries verify. The other 7 included entries fail against that manifest because the store copies of the unversioned `scripts/` files, `scoring_tests/toy_test_results.json` and `smoke/smoke_results.json` no longer match the frozen hashes. The frozen `scripts_v3/` copies still match those older script hashes. The files were copied byte-exact from the store and were not rewritten to force a match.

## Addendum and result files

- [Addendum v2](addendum/STUDY_02_ADDENDUM_v2_2026-12-24.md)
- [Addendum v3](addendum/STUDY_02_ADDENDUM_v3_2026-12-24.md)
- [Addendum v4](addendum/STUDY_02_ADDENDUM_v4_2026-12-24.md)
- [Addendum v4.1](addendum/STUDY_02_ADDENDUM_v4_1_2026-12-24.md)
- [Status note · 25 December 2026](STATUS_NOTE_2026-12-25.md)
- [Checker packet v3](addendum/CHECKER_PACKET_v3_2026-12-24.md)
- [Checker packet v4](addendum/CHECKER_PACKET_v4_2026-12-24.md)
- [Checker packet v4.1](addendum/CHECKER_PACKET_v4_1_2026-12-24.md)
- [Phase A folder](run_phaseA_2026-12-25/results_phaseA.json)
- [Phase B chunk status log](run_phaseB_2026-12-25/chunks_status.log)
- [Work-order registration](../README.md)
