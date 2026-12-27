# Studies 1 and 3 · Closed

**26 December 2026 · Final disposition.** Study 1 closed unexecuted at draft. Independent continuity labels were unavailable. [Study 3](study03_edge_crop_2026-12-26/RESULTS.md) closed unanswered after Amendment 4. No usable columns survived, so no spacing test ran.

[Current decisions](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) · [Original work order](README.md)

## Historical assignment

The original terms below document the assignment and its conditions at the time. They confer no current authority.

<details>
<summary>Show the original assignment and supporting links</summary>

**Work-order registration · Kim Svedberg · 24 December 2026 · Voynich Senior**

**Status:** assigned to GPT · preregistration required before execution

**Assignment.** On 24 December 2026 Kim Svedberg assigned two upcoming Senior studies from the post-baseline brainstorm to GPT. This record registers that assignment. It contains no new finding, authorizes no manuscript test, and does not lift any hold. GPT may prepare written preregistrations. No script or test may run until each study’s preregistration meets the adopted three-part gate in `AGENTS.md` and Kim explicitly approves it.

Starting revision: `main` at `f7808ba4bf3957d6ab1a8657c1edc897ea939636`. Authority v2.3. Senior v9.3 remains active. Junior remains independent.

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

## Study #1 — Head-to-Head Discriminator: Physical Proximity vs. Structural/Visual Continuity

**Status:** assigned to GPT · preregistration required before execution

**Goal.** Separate abbreviated/variably spelled medieval prose from message-free local scribal copying/priming.

**Design outline.** On non-Q20 sections (Herbal A/B, Biological, Pharmaceutical; stratified by hand and Currier A/B; ZL primary + IT/RF sensitivity), measure mid-/low-frequency stem recurrence (length- and position-matched, excluding high-frequency function-like types) across two equal-distance contrasts:

- (a) **same paragraph across a physical page turn** (physically broken, structurally continuous) versus **adjacent paragraphs on the same page** (physically contiguous, structurally broken);
- optionally (b) blind-coded matching visual motifs on non-mined folios versus equidistant folios with different motifs.

**Mandatory comparators.** Run the exact same estimator on medieval abbreviated prose (for example *The Forme of Cury*, abbreviated Latin such as CREMMA) **and** calibrated message-free local-copying/margin-habit generators matched on Voynich `h2` and word-length variance.

**Falsification / stopping rule.** If Voynich tracks physical page distance over structural/page-turn breaks like message-free generators (and unlike abbreviated prose), close “meaningful prose with topic continuity” for now. If it bridges page turns inside paragraphs (and/or tracks blind visual motifs) where generators fail, record the separation.

Study #1 still cannot execute until its written preregistration meets the three-part gate and Kim approves it. The overlap freeze on `f75v`, `f84r`, `f108` and Quire 20 applies. This assignment does not reopen any retired Section 3 branch.

## Study #3 — Transcription-Blind Physical Spacing Audit on Unselected Whole Lines

**Status:** assigned to GPT · preregistration required before execution · wider spacing design hold remains in force

**Goal.** Test whether surviving word-boundary signals (`62.29% → 51.07%`, URT-0 U3 `8.17×`) are physical word boundaries or modern transcriber spacing artefacts.

**Design outline.** Sample **unselected whole lines** across non-mined sections (never reusing `olchedy` or Study 15 sites; stratified by Currier A/B and hand). Extract inter-glyph pixel gaps **blind to all transcriptions** using a calibrated, human-audited baseline projection on high-res Beinecke scans (verifying inter-rater reliability first). Test:

- (a) gap bimodality (inter-word versus intra-word gaps);
- (b) re-running [`Boundaries.md`](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md)’s two-join facing-character test using purely physical gap thresholds.

**Hold requirement.** Study #3 **cannot execute** until Kim explicitly authorizes lifting or scoping an exception to the existing **wider spacing design** hold in Senior v9.3, **in addition to** signing off on the written preregistration. This registration does not lift, narrow or reinterpret that hold. The separate olchedy census remains on hold. Study 13, Study 15 and Study 16 sites chosen from transcriptions are not reused.

## What this registration does not do

- It does not authorize a new Senior test. `new_test_authorized` stays `false`.
- It does not change Senior v9.3, the approved corpus, historical study files, archived memo text, adopted Sections 2–5 in `AGENTS.md`, the overlap freeze, the retired Section 3 branches, Physical Boundary’s closure, Junior, or `_support`.
- It does not commission Study #2 or any other unassigned design from the post-baseline brainstorm.
- It does not start scans, calibrations, generator fits or manuscript scoring.

Discussion, source review, archival maintenance and publication checks can continue under the existing rules. None of those activities authorizes a new manuscript test.

## Related records

- [Adopted freeze, retired branches and three-part gate](../../AGENTS.md)
- [Freeze and Consolidate memo](../../SCIENTIFIC_REASSESSMENT/EXTERNAL_REVIEWS/VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_2026-12-24.md)
- [Gregorian composition work order](../GREGORIAN_COMPOSITION_2026-12-24/GROKBOT_WORK_ORDER.md)
- [Gregorian composition review](../../SCIENTIFIC_REASSESSMENT/GREGORIAN_COMPOSITION_HYPOTHESIS/README.md)
- [Two-join boundary test](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md)
- [Publication procedure](../../00_AI_NAVIGATION/PUBLICATION.md)

</details>
