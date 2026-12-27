# Studies 2 and 4 · Completed, and Hands · Closed

**26 December 2026 · Final disposition.** [Study 2](study02/RESULTS_README.md) completed unsupported at the tested settings. Target 3 closed unanswered. See the [verification note](study02/STATUS_NOTE_2026-12-25.md). [Study 4](study04/RESULTS_README.md) completed unsupported with the original verdict NOT REPRODUCED. [Both Hands comparisons](study_hands/RESULTS_README.md) closed unanswered.

[Current decisions](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) · [Original work order](README.md)

## Historical assignment

The original terms below document the assignment and its conditions at the time. They confer no current authority.

<details>
<summary>Show the original assignment and supporting links</summary>

**Work-order registration · Kim Svedberg · 24 December 2026 · Voynich Senior**

**Status:** assigned to Grok Bot (with Voynich Checker verification) · Study #2 Completed 25 Dec 2026: H2-joint NOT SUPPORTED; T3 underpowered; Study #4 Completed 24 Dec 2026: NOT REPRODUCED (gate FAIL); Hands study: Completed 25 Dec 2026: UNANSWERED (closed for now); new_test_authorized remains false

**Assignment.** On 24 December 2026 Kim Svedberg assigned two upcoming Senior studies from the post-baseline brainstorm to Grok Bot, with independent verification by Voynich Checker. This record registers that assignment. It contains no new finding, authorizes no manuscript test, and does not lift any hold. Grok Bot may prepare written preregistrations. No script or test may run until each study’s preregistration meets the adopted three-part gate in `AGENTS.md` and Kim explicitly approves it.

Starting revision: `main` at `08c2480e85ce739373d5cf317c289c32079288a9`. Authority v2.3. Senior v9.3 remains active. Junior remains independent.

## Mandatory gate before execution (both studies)

Before any script or test runs, each study requires a written preregistration that satisfies **all three** conditions in [`AGENTS.md`](../../AGENTS.md):

1. Fix the observable unit, eligibility criteria, spacing, spelling and matching tolerances before inspecting outcomes. Do not widen them after seeing results.
2. Reserve whole sheets unused for tuning and stratify by hand, section and Currier A/B. Record prior exposure, freeze and hash the definitions and split before scoring. If independent material is insufficient, report that limitation and stop.
3. Define pass, fail, mixed and split-arm outcomes and a stopping rule in advance. Retire the tested hypothesis on a null under the agreed rule. If power is inadequate, mark it closed for now and record the limitation.

Each written preregistration must also fix, in advance:

- the exact hypothesis and falsification criterion;
- the exact sample, exclusion, metric and multiple-testing rules;
- the named non-Voynich comparators.

Kim’s explicit approval of that written preregistration is required before execution. Authorization of this assignment does not satisfy the gate. `new_test_authorized` remains `false`. Overlap mining on `f75v`, `f84r`, `f108` and Quire 20 remains strictly frozen. All eight Senior holds remain in force: Study 17, another reconstruction investigation, the successive-line investigation, the separate olchedy census, the wider spacing design, Option A, Experiment 01 and the 25,140-pair design. Physical Boundary stays closed.

## Study #2 — 4-Target Joint Benchmark on Non-Q20 Quires

**Status:** Completed 25 Dec 2026: H2-joint NOT SUPPORTED; T3 underpowered

**Filed draft.** [Study #2 draft preregistration](STUDY_02_PREREGISTRATION_2026-12-24.md) · [frozen bifolio split](STUDY_02_BIFOLIO_SPLIT_2026-12-24.json) · [split script](make_split_v2.py). Filing these records authorizes no manuscript test.

**Completed study folder.** [study02/](study02/RESULTS_README.md) · [results README](study02/RESULTS_README.md) · [status note](study02/STATUS_NOTE_2026-12-25.md) · [results summary](study02/run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md) · [combined verdict](study02/run_phaseB_2026-12-25/combined_verdict.json).

**Goal.** Test whether any single mechanism family (abbreviated/variably spelled medieval prose, message-free local scribal copying/Cardan grille, positional slot-grammar/notation, or verbose/positional cipher) can simultaneously reproduce all four surviving Voynich constraints on non-Q20 quires under one frozen parameter set, without per-target retuning.

**Design outline.** Exclude all of Quire 20 and focal mined pages (`f75v`, `f84r`, `f108r/v`, `f8v`), holding out Quire M from the primary confirmatory pool (non-focal Quire M as sensitivity). Stratify by Currier A/B (non-Q20 Currier B primary, Currier A secondary), Davis Scribe/Hand, and Section, with a 50/50 calibration/evaluation bifolio split and ZL primary + IT/RF sensitivity. Run Phase A before Phase B:

- **Phase A.** Out-of-sample empirical confirmation of all 4 targets on non-Q20 quires with bifolio-clustered CIs and an explicit exit ramp if any target is Q20-specific.
- **Phase B.** Score all comparator families on the 4 simultaneous targets: (1) ~55% whole-pair floor + facing-vs-whole-pair gap, (2) 62%→51% two-join boundary drop, (3) Study 04 `ch`/`sh` split with a frozen transcription-agnostic comparator rule, (4) low `h2` & word-length variance.

**Falsification / stopping rule.** JOINT PASS requires all 4 targets simultaneously under one frozen parameter set; PARTIAL (2–3) logs the breaking target; FAIL (0–1) retires that family in that parameterization.

Study #2 ran with Kim's written authorization and is complete. The overlap freeze on `f75v`, `f84r`, `f108` and Quire 20 applies. This assignment does not reopen any retired Section 3 branch.

## Study #4 — CAR-R1D1R 6-Arm Robustness + Specificity Control

**Status:** Completed 24 Dec 2026: NOT REPRODUCED (gate FAIL)

**Filed records.** [Study #4 preregistration v3](study04/STUDY_04_PREREGISTRATION_v3_2026-12-24.md) · [Study #4 addendum v2](study04/addendum/STUDY_04_ADDENDUM_v2_2026-12-24.md) · [deviations log](study04/DEVIATIONS_LOG.md). Filing these records authorizes no manuscript test.

**Completed study folder.** [study04/RESULTS_README.md](study04/RESULTS_README.md) · [results summary](study04/results_2026-12-24/STUDY_04_RESULTS_SUMMARY_v2_2026-12-24.md) · [study04_result.json](study04/results_2026-12-24/run_2026-12-24d/study04_result.json).

**Goal.** Test whether the previously observed CAR-R1D1R signal survives its 6-arm robustness protocol (`RUNBOOK_CAR_ROBUSTNESS_2026-10-29.md`) and is genuinely specific to Voynich rather than a general artefact of abbreviated medieval text or local copying.

**Runbook location.** `RUNBOOK_CAR_ROBUSTNESS_2026-10-29.md` is not present in this GitHub repository. The native file is held in Dropbox at `/Voynich Manuscript/Grokbot archive/runbooks/RUNBOOK_CAR_ROBUSTNESS_2026-10-29.md`. The six Holm family arms named there are `T_IT`, `T_RF`, `L_A`, `L_B`, `S_H` and `S_NONH`. That runbook records design only; this registration does not execute it.

**Design outline.** Execute the 6-arm robustness protocol on non-mined strata with locked definitions and add mandatory negative/specificity controls: abbreviated medieval Latin (e.g. CREMMA), plain Latin / Middle English, and calibrated message-free local-copying generators.

**Falsification / stopping rule.** If the signal collapses across the robustness arms or appears at comparable strength in abbreviated-prose or message-free negative controls, retire CAR-R1D1R as a Voynich-specific discriminator.

Study #4 ran as one locked scoring run authorized by Kim and is complete: NOT REPRODUCED (gate FAIL). The overlap freeze on `f75v`, `f84r`, `f108` and Quire 20 applies. This assignment does not reopen any retired Section 3 branch.

## Hands study — locked line-bound measures by section within a hand

**Status:** Completed 25 Dec 2026: UNANSWERED (closed for now)

**Filed records.** [Hands study folder](study_hands/README.md) · [results README](study_hands/RESULTS_README.md) · [preregistration v3](study_hands/STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md) · [SHA256SUMS_v3](study_hands/SHA256SUMS_v3) · [addendum v2](study_hands/addendum/STUDY_HANDS_ADDENDUM_v2_2026-12-25.md) · [results summary v2](study_hands/run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_v2_2026-12-25.md). Kim signed off preregistration v3 on 25 December 2026 at 11:06 Oslo. Voynich Checker judged v3 FIT TO LOCK. The frozen question is: Do the locked line-bound measures change with section (subject) when the scribal hand is held fixed? Kim authorized the single locked run at 11:41 Oslo on 25 December 2026. The overall verdict is UNANSWERED (closed for now). Hand 1 UNANSWERED. Hand 2 UNANSWERED.

## What this registration does not do

- It does not authorize a new Senior test. `new_test_authorized` stays `false`.
- It does not change Senior v9.3, the approved corpus, historical study files, archived memo text, adopted Sections 2–5 in `AGENTS.md`, the overlap freeze, the retired Section 3 branches, Physical Boundary’s closure, Junior, or `_support`.
- It does not alter the GPT assignment of Study #1 and Study #3, and it does not commission any other unassigned design from the post-baseline brainstorm.
- It does not start scans, calibrations, generator fits or manuscript scoring.

Discussion, source review, archival maintenance and publication checks can continue under the existing rules. None of those activities authorizes a new manuscript test.

## Related records

- [Study #2 draft preregistration](STUDY_02_PREREGISTRATION_2026-12-24.md)
- [Study #2 frozen bifolio split](STUDY_02_BIFOLIO_SPLIT_2026-12-24.json)
- [Study #2 split script](make_split_v2.py)
- [Study #2 results folder](study02/RESULTS_README.md)
- [Study #2 results README](study02/RESULTS_README.md)
- [Study #2 status note · 25 December 2026](study02/STATUS_NOTE_2026-12-25.md)
- [Study #4 preregistration v3](study04/STUDY_04_PREREGISTRATION_v3_2026-12-24.md)
- [Study #4 addendum v2](study04/addendum/STUDY_04_ADDENDUM_v2_2026-12-24.md)
- [Study #4 deviations log](study04/DEVIATIONS_LOG.md)
- [Study #4 results README](study04/RESULTS_README.md)
- [Study #4 results summary](study04/results_2026-12-24/STUDY_04_RESULTS_SUMMARY_v2_2026-12-24.md)
- [Hands study README](study_hands/README.md)
- [Hands study results README](study_hands/RESULTS_README.md)
- [Hands study preregistration v3](study_hands/STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md)
- [Hands study results summary v2](study_hands/run_2026-12-25/STUDY_HANDS_RESULTS_SUMMARY_v2_2026-12-25.md)
- [Adopted freeze, retired branches and three-part gate](../../AGENTS.md)
- [Freeze and Consolidate memo](../../SCIENTIFIC_REASSESSMENT/EXTERNAL_REVIEWS/VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_2026-12-24.md)
- [GPT-assigned studies #1 and #3](../GPT_ASSIGNED_STUDIES_2026-12-24/README.md)
- [Gregorian composition work order](../GREGORIAN_COMPOSITION_2026-12-24/GROKBOT_WORK_ORDER.md)
- [Gregorian composition review](../../SCIENTIFIC_REASSESSMENT/GREGORIAN_COMPOSITION_HYPOTHESIS/README.md)
- [Q20 within-line swap test](../../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/README.md)
- [Two-join boundary test](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md)
- [Study 04 · Adjacent pairs and the 198-passage network](../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_04/README.md)
- [Publication procedure](../../00_AI_NAVIGATION/PUBLICATION.md)

</details>
