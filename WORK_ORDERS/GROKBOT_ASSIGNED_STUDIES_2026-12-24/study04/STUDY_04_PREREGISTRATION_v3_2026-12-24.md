# Study #4 — CAR-R1D1R Six-Arm Robustness and Specificity Control

## Formal preregistration · DRAFT v3

**Status:** DRAFT PREREGISTRATION — AWAITING VOYNICH CHECKER REVIEW AND KIM'S SIGN-OFF (new_test_authorized: false)

**Date:** 24 December 2026 (Oslo). Prepared for Kim Svedberg by Grok Bot, with independent review by Voynich Checker.

**Assigned to:** Grok Bot, with independent verification by Voynich Checker. Assignment registered in `WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/README.md` on `main` (PR #10, merge commit `ab20f0a`).

**This document authorizes nothing.** No arm, control, Δ, bootstrap or coverage statistic of Study #4 may be computed until (a) this preregistration meets all three `AGENTS.md` conditions, (b) Voynich Checker has reviewed it, (c) the addendum in §13 has frozen the missing code with hashes, and (d) Kim Svedberg signs off the whole document in writing. `new_test_authorized` stays `false`.

**Preparation record.** Nothing was scored while drafting. Only file reading, hash checks and metadata-only counts (eligible-event and bifolio membership counts, character inventories, median eligible events per bifolio) were done, with the scripts in `/workspace/voynich-study4-prep/prereg_work/`. Nothing in `/workspace/voynich-study2-prep/` was modified; the running `repro_study04_nulls.py` processes were not touched.

### Kim-approved design decisions (24 December 2026, 19:16 Oslo, message t3546u: "yes I approve all ur recomendations for both #4 and #2")

| # | Decision | Where |
|---|---|---|
| 1 | Exclude Quire 20 (T-1…T-6), sheet M-1 and sheet A-1 (f1/f8, containing f8v) as whole bifolios. | §5 |
| 2 | Sanity check S1b may reproduce the published parent result (Δ = 0.014475086367733125, LB = 0.008430004866682158, N = 18,983, B = 50) on the whole manuscript including frozen sites, as a reproduction of a published number only; S2 re-tokenisation check as in the runbook. INVALID stops everything. | §6 |
| 3 | Currier B primary keeps non-focal Quire M (M-2…M-5), as in Study #2; the 9-bifolio no-Quire-M stratum is reported beside it. | §5, §7 |
| 4 | Adopt all 31 Oct redesign items: IT/RF coverage tables, paired common-eligibility analysis for T_IT/T_RF, ZL Step 4B family mapping held fixed (conditional robustness), frozen effect-size criteria, preflight = Voynich Checker review + Kim sign-off. | §8, §9 |
| 5 | Voynich robustness arms keep R1. For specificity, one generic family rule applied identically to Voynich and every control: length bin {1–2, 3–4, 5–6, 7+} × first-character class × last-character class, with a frozen class rule per alphabet; Voynich Δ is also computed under the generic rule for a like-for-like comparison. | §10 |
| 6 | Controls laid out to the compared Voynich stratum's own line and paragraph lengths; paragraph-start lines dropped as in CAR; resampling block = contiguous disjoint chunks sized to the median eligible-event count per Voynich bifolio in that stratum; no wraparound; K_eff reported. | §11 |
| 7 | A control is comparable if its generic-family Δ lower bound > 0 AND Δ ≥ 0.5 × Voynich generic-family Δ. Any comparable natural-language or message-free control means the signal is not Voynich-specific. | §11.4 |
| 8 | Reuse Study #2's frozen exclusions and Currier/section strata. CAR's estimator is fixed and nothing is tuned, so leave-one-bifolio-out runs across all included bifolios. | §5 |

These are design decisions only. Kim's final sign-off of the whole document, after Voynich Checker's review and the §13 addendum, is still required before any scoring.

### Revision v2 (24 December 2026, after Voynich Checker's review of draft v1)

Voynich Checker found the robustness half sound and asked for fixes to the specificity half. v1 (SHA-256 `80360085e9c2b4038520d451911329ce040ecf10029fdd141e9fd334fa99e7ad`) is kept unchanged in `_superseded/`. Nothing was scored for this revision.

| # | Change | Where |
|---|---|---|
| 1 | Label fixed: 0.0072375… is the **attenuation bar** (half the published parent Δ 0.014475086…), not the parent Δ. REF_INCL is reported beside it. | §9.1 |
| 2 | Edge case: if the Voynich generic-family Δ ≤ 0 **or** its LB ≤ 0 on the primary stratum, specificity is NOT_EVALUABLE (never "non-specific"). "Specificity passed" requires Voynich generic LB > 0. | §11.4 |
| 3 | Short fixed texts: a control gates only if all its K_eff corpora together hold ≥ 20 complete blocks; below that it is NOT_EVALUABLE for gating and reported descriptively, labelled fallback. Gate rule when a natural-language control cannot be evaluated is stated. | §11.3, §11.5 |
| 4 | Generator corpora: each corpus is exactly the compared stratum's bifolio count in blocks (42 on the primary); K = 20 corpora. | §11.3 |
| 5 | Fitting scope: Cardan/Rugg and Markov are fitted only on Study #2's calibration-half bifolios among the included ones; they are compared with the Voynich generic Δ on the remaining included bifolios, laid out on those remaining bifolios. Study #4's own fitting-scope code is written and hashed in the addendum. | §11.1, §11.6 |
| 6 | Naibbe becomes a **gating** control, so specificity is also tested against a cipher. | §11.1 |
| 7 | Even K_eff: the median is the **upper** of the two middle values (conservative against a Voynich-specific claim). A median of lower bounds is not a confidence bound. | §11.3 |
| 8 | Class table: frozen primary table kept; one frozen sensitivity table added (EVA u in V; CREMMA abbreviation symbol U+E000 in K); distinct generic-family counts reported per control and for Voynich. Descriptive only. | §10 |
| 9 | Disclosed: uniform control block sizes vs real bifolios (19–954 eligible events); the "cut once a block reaches M" rule confirmed; the "any control comparable" rule has no multiplicity correction, which is conservative against a specificity claim. | §11.3, §11.4 |
| 10 | L_A/L_B layout templates use the same line-level Currier definition as the arms (H-2's unlabelled f65v lines are not in the L_A template). | §11.2 |

**Status of items 2–8.** They are implementation decisions made under Kim's approved defaults of 24 December 2026, 19:16 Oslo (message t3546u). Two of them were new choices at the time of v2: (6) making Naibbe a gating control, and (3) the ≥ 20-block minimum for a control to gate. **Kim approved both in writing on 24 December 2026, 19:30 Oslo (message t3549u, "ok")**; see "Revision v3" below.

### Revision v3 (24 December 2026, after Voynich Checker's review of draft v2)

Voynich Checker's review of v2 found the study fit to lock once one decision rule was corrected, plus small documentation fixes. v2 (SHA-256 `c679c5ac9d0b44251bef9050fd57b4f75aba99bb6616074f5a58c944b45ca3c9`) is kept unchanged in `_superseded/`. Nothing was scored for this revision: no arm, stratum, paired analysis, coverage table or control.

**Kim-approved decisions (24 December 2026, 19:30 Oslo, message t3549u: "ok").** Kim approved in writing all three items that Voynich Checker listed for Kim:
- **Naibbe as a gating control** (v2 item 6): approved.
- **Minimum of 20 complete blocks for a control to gate** (v2 item 3): approved.
- **Corrected axis rule** (v3 item 1 below): approved.

| # | Change | Where |
|---|---|---|
| 1 | Corrected axis rule (Kim-approved, 19:30 Oslo, t3549u): an axis with exactly one NOT_EVALUABLE arm is WEAKENED if the evaluable arm is POS or POS_ATTENUATED, and NOT_EVALUABLE otherwise; it is never CONFIRMED and never NOT_REPRODUCED. An axis is CONFIRMED only when both arms are POS. | §9.2 |
| 2 | A NOT_EVALUABLE axis makes the overall result UNDERPOWERED (a power limitation), never NOT_REPRODUCED; an actual NOT REPRODUCED verdict still takes precedence. | §9.3, §9.4 |
| 3 | Holm stays at m = 6 even when an arm is NOT_EVALUABLE. | §9.1 |
| 4 | Disclosure: Cardan/Rugg yields a flat token stream; the Voynich stratum layout is imposed afterwards. | §11.1 |
| 5 | Paired analysis reported beside the arms, not as a numeric check on them (training support differs). | §8.2 |
| 6 | Metadata-only block counts for the short fixed texts recorded. | §11.3 |
| 7 | First authorized run: pre-scoring check of generator lengths, corpus files and Timm/Naibbe output, stopping on failure before anything is scored or interpreted. | §12 |
| 8 | Code: `s4_common.py` points at this v3 file (v1 and v2 kept as superseded pins); the runner computes `hashes_ok` from the actual pin check. Descriptive upper bound defined in addendum v2. | §13 |

### Governance and holds

- All eight Senior holds remain in force: Study 17, another reconstruction investigation, the successive-line investigation, the separate olchedy census, the wider spacing design, Option A, Experiment 01 and the 25,140-pair design. Because of the olchedy hold, Study #4 reports **no olchedy-specific breakdowns**.
- The overlap freeze on `f75v`, `f84r`, `f108` and Quire 20 is preserved. Study #4 scores none of these sites in any arm or stratum (§5). The only computation that touches them is the S1b/S2 reproduction of the already-published parent result (decision 2).
- Physical Boundary stays closed. No retired branch is reopened. Senior v9.3 is not modified. Junior Voynich 2 is independent.
- The 31 October 2026 coordinator decision (`SENIOR_GROKBOT_THREE_RUNBOOK_REVIEW_DECISION_2026-10-31`) selected the CAR robustness runbook for redesign only and did not authorize execution. This preregistration is the revised protocol that decision asked for; it does not itself authorize execution.

### Procedural preregistration disclosure

This is a **procedural** preregistration, not an outcome-blind one. The parent CAR-R1D1R result is known: Δ = 0.014475086367733125, LB = 0.008430004866682158, N = 18,983, B = 50, over the whole Step 4A manuscript (50 bifolios, including Quire 20, M-1 and A-1). The runbook's structure-only counts (eligible family events before fold scoring) are also known: ZL 19,197; IT2a 19,969; RF1b 18,153; L_A 6,235/28; L_B 12,796/20; S_H 6,314/33; S_NONH 12,883/20.

**No CAR Δ, bootstrap or arm statistic has ever been computed on the non-frozen material, on any transcription arm, or on any control.** The robustness runbook was never run (groundwork §2). Protection against prior exposure rests on the fixed estimator, the frozen whole-bifolio exclusions, the frozen bars carried over unchanged from the 29 October runbook, and Voynich Checker's independent check.

---

## 1. Background: the parent result and the runbook

- **Parent question (design spec v0.2.1, SHA-256 `5bfec659b400bb06a24786a37df7e95dedb42082d1af81316ee8149dd091a178`):** among tokens in the same fixed, state-blind R1 family, does exact written token identity improve held-out prediction of the inherited structural state OPEN / INTERIOR / LANDING beyond the R1 family alone?
- **Parent result (14 Oct 2026, `CAR_R1D1R_20261014_8f5882062d665dfcea94d25d33c5`):** BOUNDED_POSITIVE, values above. Claim ceiling: position-state information only; no carrier, semantics, language, notation, payload or decoding; same manuscript, not external replication.
- **Runbook `RUNBOOK_CAR_ROBUSTNESS_2026-10-29.md`** (SHA-256 `d03ad1eb559ff19109db9969a065adca674e29c5e11dd99b58239a656bdff943`): six arms — T_IT, T_RF (other transcriptions), L_A, L_B (Currier), S_H, S_NONH (herbal / non-herbal) — with Holm correction and axis rules. Never executed.
- **Study #4 question (registration):** does the CAR-R1D1R signal survive on non-frozen material across transcriptions and Currier/section subsets, and is it absent or clearly weaker in non-Voynich texts and message-free generators?

## 2. Hypothesis and falsification criterion

**Hypothesis H4.** The CAR-R1D1R incremental-realization signal (a) remains positive and of comparable size on non-frozen bifolios under IT2a and RF1b tokens and within Currier A, Currier B, herbal and non-herbal subsets, **and** (b) is Voynich-specific, i.e. no natural-language text and no message-free generator reaches comparable strength (§11.4) under the same generic family rule.

**Falsification criterion (registration).** If the effect collapses across the robustness arms, or appears at comparable strength in non-Voynich controls, CAR-R1D1R is retired as a Voynich-specific discriminator. Collapse is operationalized by the runbook's overall NOT REPRODUCED rule (§9.3); comparable strength by §11.4. Outcomes are mapped to the gate labels in §9.4.

---

## 3. AGENTS.md three-part gate — compliance map

| Condition (requirement) | Where met |
|---|---|
| 1. Fix the observable unit, eligibility criteria, spacing, spelling and matching tolerances before inspecting outcomes. Do not widen them after seeing results. | §4 units, events, estimator, parsing and family rules; §10 generic family rule and class tables; §11 control layout and blocks. Nothing may change after any score is seen. |
| 2. Reserve whole sheets unused for tuning and stratify by hand, section and Currier A/B. Record prior exposure, freeze and hash the definitions and split before scoring. If independent material is insufficient, report that limitation and stop. | §5: whole-bifolio exclusions and strata reused from Study #2's frozen, hashed split file; prior exposure disclosed above; §5.3 explains why no tuning holdout is needed and records the limitation that this is within-manuscript robustness, not independent confirmation. |
| 3. Define pass, fail, mixed and split-arm outcomes and a stopping rule in advance. Retire the tested hypothesis on a null under the agreed rule. If power is inadequate, mark it closed for now and record the limitation. | §9 arm classes, axes, overall rule and gate mapping; §12 stopping rules. |

Registration requirements: exact hypothesis and falsification (§2), sample/exclusion/metric/multiple-testing rules (§5, §4, §9), named non-Voynich comparators (§11).

---

## 4. Observable units, estimator and parsing (unchanged from CAR-R1D1R and the runbook)

**Inputs and pinned hashes**

| Input | Path on box | SHA-256 |
|---|---|---|
| Step 4A line records v0.6 | `/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl` | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| Step 4B token types v0.7 (UTF-8 BOM, read `utf-8-sig`) | `/workspace/car_verify/h/INPUTS/voynich_step4b_token_types_v0.7(1).csv` | `d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a` |
| Official executor | `/workspace/car_verify/h/car_r1d1_execute.py` | `985fd202d461906984563602037d660b7086909d03c6753e633b88945e0571f1` |
| Handoff zip | `/workspace/car_verify/handoff.zip` | `789dc567ebc4843c9d16a4cc2d68589838dba368859b52ff480bcf3754af9144` |
| ZL3b-n | `/workspace/voynich-study4-prep/sources/runbook_src/ZL3b-n.txt` | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| IT2a-n | `/workspace/voynich-study4-prep/sources/runbook_src/IT2a-n.txt` | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |
| RF1b-e (extended EVA) | `/workspace/voynich-study4-prep/sources/runbook_src/RF1b-e.txt` | `e7d3238e35743e06c63367a933909ec37b1e2de7ada3a1b449447eafa1918782` |
| `car_core.py` | `sources/runbook_src/` | `db7a489ab304d6074ef4df9a214af4fde0c29d3fe3542e3a8f230c3f71bdd01d` |
| `car_robust.py` | `sources/runbook_src/` | `1d4a988b0fdef313777a8f8a763f87152e70edc185856135716e395ea08d962d` |
| `ivtff_parse.py` | `sources/runbook_src/` | `12ca460527b3255b7b5b643198038d674abb64d08fd73b38b6304c892e3a5f4c` |
| Study #2 split (exclusions and strata) | `/workspace/voynich-study2-prep/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json` | `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4` |

Any hash mismatch → STOP before anything runs.

- **Events.** Lines with `locus_type == 'P0'` and `paragraph_start == False` (paragraph-start lines are dropped). In a line of n tokens: token 0 = OPEN; tokens 1 … n−4 = INTERIOR; token n−1 = LANDING (n ≥ 2); antepenultimate and penultimate excluded. Positions are computed on the full token list; tokens without a family are skipped but keep their positions.
- **R1 family (Voynich robustness arms).** `TLP=<three_layer_profile|UNPARSED>|SHP=<soft_hard_pattern|UNPARSED>|OCC=<sorted slot-index patterns|UNPARSED>` from Step 4B v0.7, exactly as `car_core.load_families`.
- **Estimator.** Leave-one-physical-bifolio-out. Baseline P(state | family), enhanced P(state | family, token); Jeffreys +1/2 per state; token with < 2 training occurrences → `<RARE_OR_UNSEEN>`; event scored only if its family occurs in training. d_i = log P_enh − log P_base; Δ = pooled event-weighted mean of d_i (nats per scorable held-out event).
- **Inference.** One-sided H0 Δ ≤ 0. Physical-bifolio block bootstrap, 10,000 replicates, `PCG64(20260813)`, re-initialised for every arm, stratum and control corpus; LB = 500th ascending replicate (1-indexed, no interpolation); p_boot = (1 + #{replicates ≤ 0}) / 10,001. Positive iff LB > 0.
- **IVTFF parsing.** Runbook rules unchanged (`ivtff_parse.py`): comments removed; `<->` / `<~>` = word break; other tags removed; `[a:b]` → `a`; braces removed; `,` (uncertain space) joined; `@nnn;` and `?` → `x`; apostrophes removed; split on `.` and whitespace.
- **Alternative transcriptions.** Only token strings change: for each Step 4A line, tokens are replaced by the IT2a or RF1b tokens of the same locus; all metadata stays the Step 4A value. Loci missing in the other transcription are dropped and counted.
- **Family mapping held fixed (31 Oct item, decision 4).** IT2a and RF1b tokens receive the family of the identical string in the ZL-derived Step 4B table. A differently spelled IT/RF word that is absent from Step 4B drops out; one that coincides with another Step 4B type takes that type's family. The transcription arms are therefore a **conditional robustness** question (robustness given the ZL family mapping), not transcription-native R1. No transcription-native R1 is built.

---

## 5. Sample, exclusions and strata (metadata only)

### 5.1 Hard exclusions — whole physical bifolios (decision 1, Kim-approved)

| Exclusion | Bifolio(s) | Pages | Reason |
|---|---|---|---|
| Quire 20 | T-1 … T-6 | f103r–f108v, f111r–f116r | frozen; f108 |
| Sheet M-1 | M-1 | f75r, f75v, f84r, f84v | frozen f75v/f84r |
| Sheet A-1 | A-1 | f1r, f1v, f8r, f8v | Study 15 site f8v.16 |

These are exactly the exclusions in Study #2's frozen split file (decision 8). Frozen bifolios M-1 + Q20 hold 6,471 of the 19,197 eligible family events (33.7%); L_B and S_NONH as written in the runbook would each score about half frozen material.

**Included:** 42 bifolios, 12,398 eligible family events (ZL).

### 5.2 Strata (reused from Study #2's split file)

| Stratum | Bifolios | Bifolio list |
|---|---:|---|
| Included, all | 42 | all except T-1…T-6, M-1, A-1 |
| Currier B primary (incl. non-focal Quire M) | 13 | D-2, E-1, E-2, F-1, F-3, G-2, H-1, M-2, M-3, M-4, M-5, N-1, Q-2 |
| Currier B strict-holdout sensitivity (no Quire M) | 9 | D-2, E-1, E-2, F-1, F-3, G-2, H-1, N-1, Q-2 |
| Currier A (Study #2 pool, whole bifolios) | 27 | A-2, A-3, A-4, B-1…B-4, C-1…C-4, D-1, D-3, D-4, E-3, E-4, F-2, F-4, G-1, G-3, G-4, H-2, O-1, O-2, Q-1, S-1, S-2 |
| Unlabelled Currier | 2 | I-1, J-1 (in no Currier pool; included in "included, all" and in S_NONH) |

Decision 3 (Kim-approved): non-focal Quire M stays in Currier B primary; the 9-bifolio stratum is reported beside it and never overrides the primary.

**Line-level vs bifolio-level Currier.** The runbook's L_A/L_B select **lines** by `currier_language`. H-2 is Currier A on f58r/f58v but has unlabelled lines on f65v. So L_A (lines with `currier_language == 'A'`) has 5,907 events on 27 bifolios, while the Study #2 Currier A pool counted by whole bifolio has 5,926 events. L_A and L_B keep the runbook's line-level definition; the difference (19 events) is disclosed.

### 5.3 Condition 2: why leave-one-bifolio-out over all included bifolios (decision 8, Kim-approved)

- CAR's estimator has **no fitted or tuned parameter**: Jeffreys +1/2, the < 2 rule, the R1 key, the event definition and the bootstrap settings are all inherited unchanged from the frozen parent design. Study #4 changes only which lines and tokens are input, and adds controls. There is therefore nothing to tune, and no calibration half is needed.
- Study #2's 50/50 calibration/evaluation split is **not** used as a holdout here. Its frozen exclusions and Currier/section grouping are reused; its arm labels are ignored.
- Definitions, exclusions and strata are frozen and hashed in this document and in the split file (SHA-256 `7efa848a…53c4`) before any scoring.
- **Prior exposure and limitation, recorded:** the parent result used all 50 bifolios, and every included bifolio was part of that parent sample. Every arm is a re-analysis of material already scored in the parent. Study #4 is therefore **within-manuscript robustness on non-frozen bifolios, not independent confirmation**. No independent manuscript exists for this estimator. This limitation is reported with every result, and "CONFIRMED" is read only as within-manuscript robustness (31 Oct item).

---

## 6. Sanity checks and stop rules

1. **Hash check** of every input in §4 and every addendum file. Mismatch → STOP.
2. **S1b (decision 2, Kim-approved):** `car_core.car()` on the published Step 4A events, whole manuscript including frozen sites, must give exactly N = 18983, B = 50, Δ = 0.014475086367733125, LB = 0.008430004866682158 (bitwise equality of the floats). This reproduces a published number only; it is not a new test and its output is not interpreted beyond pass/fail.
3. **S2 (parser bridge):** re-tokenising every Step 4A line from ZL3b-n with `ivtff_parse.py` gives token lists identical to Step 4A for all 3,986 lines, and the identical result.
4. **S1a** (official executor) is optional, as in the runbook; if skipped, the reason is recorded.
5. If S1b or S2 fails, status = **INVALID**; nothing else is run or interpreted. INVALID stops everything.
6. **Pre-scoring check of the first authorized run (v3):** after S1b/S2 pass and before any arm, stratum or control is scored, all control corpora are built and checked for generator lengths, the written corpus files and the Timm/Naibbe output. Failure → STOP; nothing is scored or interpreted (§12).

---

## 7. Robustness arms after exclusions (metadata-only counts)

Eligible family events before fold scoring, counted with the runbook's event rule; bifolios = bifolios contributing at least one eligible event. Scorable N is known only after scoring and will be ≤ these counts.

| Arm | Definition (runbook, restricted to included bifolios) | ZL events / bifolios | IT events / bifolios | RF events / bifolios | Runbook (full manuscript) |
|---|---|---|---|---|---|
| REF_INCL (descriptive reference) | Step 4A, all included bifolios | 12,398 / 42 | — | — | 19,197 / 50 |
| **T_IT** | IT2a-n tokens | — | 12,882 / 42 | — | 19,969 / 50 |
| **T_RF** | RF1b-e tokens | — | — | 11,739 / 42 | 18,153 / 50 |
| **L_A** | `currier_language == 'A'` lines; subset-native | 5,907 / 27 | 6,093 / 27 | 5,787 / 27 | 6,235 / 28 |
| **L_B** | `currier_language == 'B'` lines; subset-native | 6,325 / 13 | 6,633 / 13 | 5,797 / 13 | 12,796 / 20 |
| **S_H** | herbal lines (`illustration_code == 'H'`); subset-native | 6,107 / 32 | 6,301 / 32 | 5,762 / 32 | 6,314 / 33 |
| **S_NONH** | non-herbal lines; subset-native | 6,291 / 12 | 6,581 / 12 | 5,977 / 12 | 12,883 / 20 |

Sensitivity and descriptive strata (never in Holm, never change the verdict):

| Stratum | ZL events / bifolios | IT | RF |
|---|---|---|---|
| L_B strict-holdout (Currier B, no Quire M) | 3,011 / 9 | 3,109 / 9 | 2,681 / 9 |
| Non-focal Quire M only (M-2…M-5) | 3,314 / 4 | 3,524 / 4 | 3,116 / 4 (B < 8: counts only, no inference) |
| Unlabelled I-1, J-1 | 147 / 2 | 136 / 2 | 135 / 2 (counts only) |

- Subset-native means training and scoring inside the subset, leave-one-bifolio-out, as in the runbook.
- All six Holm arms have at least 9 bifolios, so none is NOT_EVALUABLE by the B < 8 rule on eligible counts. If fold scoring leaves an arm with fewer than 8 contributing bifolios, it is NOT_EVALUABLE.
- Transcription arms T_IT and T_RF use ZL as the primary reading for L_A, L_B, S_H and S_NONH; those four arms are not rerun on IT/RF.
- The runbook's other descriptive arms (single sections, hands, drop-one-section, SCOREONLY) may be reported descriptively on included bifolios only, restricted to arms with no olchedy breakdown. They never enter Holm.
- Disclosure: M-2…M-5 contribute 3,314 of the 6,325 L_B events (52%) and are adjacent to the mined sheet M-1 (Voynich Checker's Study #2 note). This is why the 9-bifolio stratum is reported beside L_B.
- Correction to groundwork: the groundwork's "Currier A 26 bifolios / 5,418 events" omitted H-2 (508 events). The correct Study #2 Currier A pool is 27 bifolios / 5,926 events; L_A by line is 27 bifolios / 5,907 events.

---

## 8. 31 October redesign items (decision 4, Kim-approved)

| 31 Oct requirement | How Study #4 meets it |
|---|---|
| Preserve and recheck parent result, inputs, states, Jeffreys, LOBO, claim ceiling | §4, §6 (S1b/S2); parent result untouched |
| Quantify IT/RF coverage differences | §8.1 coverage tables |
| Paired common-eligibility analysis | §8.2 |
| Decide fixed ZL family mapping vs transcription-native R1 | §4: ZL Step 4B mapping held fixed; conditional robustness, stated |
| Separate descriptive scope from causal reading; distinguish low power from attenuation | §9.5; hand/section/bifolio entanglement disclosed; interval widths and training-support counts reported |
| Freeze effect-size and multiple-comparison criteria; no "non-significance = no effect"; "confirmed" limited to within-manuscript robustness | §9.1 bars carried over unchanged from the runbook; §5.3; §9.5 |
| Executable sanity checks, matched-denominator report, manifest, STOP/NOT_ESTIMABLE policy, independent code check | §6, §8.1, §12, §14; Voynich Checker independent check |
| Return revised protocol for coordinator preflight | Preflight = Voynich Checker review + Kim's sign-off of this document (decision 4) |

### 8.1 Coverage tables (per transcription ZL, IT2a, RF1b; per arm and stratum)

For each transcription: loci present / missing; tokens on eligible lines; tokens at event positions; event-position tokens with a Step 4B family (eligible events); event-position tokens without a family, split into (a) containing `x` (uncertain glyph) and (b) otherwise absent from Step 4B; whole lines token-identical to ZL; number of distinct families; eligible events per bifolio. Also a matched-denominator report giving scorable N after fold scoring for each arm. Coverage differences are reported as coverage, never read as a changed physical effect.

### 8.2 Paired common-eligibility analysis (T_IT, T_RF)

- A **paired position** is a (locus, token index) that is an event position under both ZL and the alternative transcription **and** whose token has a Step 4B family under both. Positions are paired only when the line has the same token count in both transcriptions; lines whose token count differs (segmentation change) cannot be paired and are counted and reported as unpaired.
- On the paired positions, Δ is computed separately for ZL, IT2a and RF1b with the unchanged estimator, so all three are scored on the same positions. The native-population results (T_IT, T_RF) are reported beside them.
- Paired results are **descriptive**: they do not enter Holm and do not change the verdict. They are classified with the same §9.1 class rules for readability, labelled "paired, descriptive".
- The paired analysis is **reported beside** the native arms T_IT and T_RF, **not as a numeric check on them**: it trains on the paired events of the other bifolios only, so its training support differs from that of the native arms, and its Δ values are not expected to equal theirs (v3).
- If paired positions cover fewer than 8 bifolios, the paired analysis is NOT_EVALUABLE.

---

## 9. Decision rules (runbook rules, carried over unchanged)

### 9.1 Per-arm class

- Holm–Bonferroni over the six arms {T_IT, T_RF, L_A, L_B, S_H, S_NONH} at family-wise α = 0.05 on p_boot.
- Holm stays at **m = 6** even when an arm is NOT_EVALUABLE (v3); a NOT_EVALUABLE arm is not dropped from the family.
- Attenuation bar: 0.5 × Δ_REF, where Δ_REF is the **published parent** Δ = 0.014475086367733125, so the bar is **0.0072375431838665625**, exactly the runbook's frozen value. (Using the published constant keeps the bar fixed in advance; the included-scope reference REF_INCL is reported descriptively beside it.)
- **POS** = Holm-rejected and Δ ≥ bar; **POS_ATTENUATED** = Holm-rejected and Δ < bar; **DIR** = not rejected and Δ > 0; **NEG** = not rejected and Δ ≤ 0; **NOT_EVALUABLE** = B < 8 contributing bifolios.

### 9.2 Axis

Axes: transcription = T_IT + T_RF; Currier = L_A + L_B; section = S_H + S_NONH.
- **CONFIRMED** = both arms POS; **WEAKENED** = at least one arm POS or POS_ATTENUATED, but not both POS; **NOT_REPRODUCED** = neither arm POS or POS_ATTENUATED.
- **Corrected axis rule (v3, Kim-approved 24 December 2026, 19:30 Oslo, t3549u):** if exactly one arm of an axis is NOT_EVALUABLE, the axis is **WEAKENED** if the evaluable arm is POS or POS_ATTENUATED, and **NOT_EVALUABLE** otherwise. Such an axis is never CONFIRMED and never NOT_REPRODUCED. If both arms are NOT_EVALUABLE, the axis is NOT_EVALUABLE. An axis is CONFIRMED only when both arms are POS.

### 9.3 Overall (runbook)

- **CONFIRMED** = all three axes CONFIRMED; **NOT REPRODUCED** = transcription axis NOT_REPRODUCED, or ≥ 2 axes NOT_REPRODUCED; otherwise **WEAKENED**. **INVALID** = S1b or S2 fails.
- **NOT_EVALUABLE axis (v3):** if any axis is NOT_EVALUABLE and no actual NOT REPRODUCED verdict applies, the overall result is **UNDERPOWERED** (a power limitation, "closed for now"), never NOT_REPRODUCED. A NOT_EVALUABLE axis is never counted as NOT_REPRODUCED. If the transcription axis is NOT_REPRODUCED, or ≥ 2 axes are NOT_REPRODUCED, the overall result is NOT REPRODUCED even if another axis is NOT_EVALUABLE, matching the gate rule that FAIL takes precedence over UNDERPOWERED.

### 9.4 Mapping to AGENTS.md gate labels

Let "specific" mean no gating control is comparable under §11.4, and "non-specific" mean at least one is.

| Gate label | Rule |
|---|---|
| **INVALID** | S1b or S2 fails, or an input hash mismatch. Nothing interpreted. |
| **FAIL** | Overall NOT REPRODUCED (hypothesis retired as a within-manuscript robustness claim), **or** non-specific (retired as a Voynich-specific discriminator). If both, report both reasons. |
| **PASS** | Overall CONFIRMED and specific. Read only as within-manuscript robustness plus specificity against the tested controls. |
| **SPLIT** | Overall WEAKENED, and at least one axis CONFIRMED while at least one other axis is NOT_REPRODUCED; or, within one axis, one arm POS/POS_ATTENUATED and the other NEG. |
| **MIXED** | Overall WEAKENED and not SPLIT. |
| **UNDERPOWERED** | Any Holm arm NOT_EVALUABLE (B < 8), any axis NOT_EVALUABLE (overall UNDERPOWERED, v3), or the specificity comparison cannot be evaluated (§11.5). Marked "closed for now" for the affected part, limitation recorded. If the remaining evaluable evidence already gives FAIL, FAIL is reported with the power limitation noted. |

If the robustness verdict is PASS-eligible but specificity is UNDERPOWERED, the result is "robustness CONFIRMED; specificity closed for now", never an unqualified PASS.

### 9.5 Power honesty

DIR (positive but not Holm-rejected) is weak evidence, not a refutation. Non-significance is never presented as proof of no effect. For each arm report N, B, events per bifolio, Δ, LB, interval width, and the share of scored events whose token was `<RARE_OR_UNSEEN>` (training support), so lower precision or lower training support can be told apart from attenuation. Currier, hand, section and bifolio are entangled; subset differences are descriptive scope, not causal effects of hand or section.

---

## 10. Specificity: generic family rule (decision 5, Kim-approved)

- The six Voynich robustness arms keep **R1** unchanged.
- For specificity, one generic family rule is applied **identically** to Voynich and every control:

  **family(token) = length_bin × first_class × last_class**, where length_bin ∈ {1–2, 3–4, 5–6, 7+} by the number of symbols in the token, and first_class / last_class are the classes of the token's first and last symbol. Maximum 4 × 3 × 3 = 36 families.

- **Symbols.** EVA: each character is one symbol (composites such as `ch` are not merged). Latin script: each letter is one symbol. CREMMA diplomatic: the reserved abbreviation symbol U+E000 counts as one symbol.

**Frozen class rules**

| Alphabet | Class V | Class K | Class X |
|---|---|---|---|
| EVA (Voynich ZL, Timm, Cardan/Rugg, Markov and Naibbe outputs in EVA) | a, e, i, o, y | b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, t | u, v, x, z and any other symbol |
| Latin script (CREMMA, Forme of Cury, Viandier, Kalevala, Faust, Caesar) | a, e, i, o, u, y | b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, t, v, w, x, z | CREMMA reserved symbol U+E000 and any other symbol |

- The EVA assignment is written here in advance. It is a formal grouping of glyphs chosen to mirror the Latin vowel/consonant split; it makes no phonetic claim. Rare EVA glyphs (b, j, u, v, z) and the uncertain-glyph marker `x` fall where the table puts them.
**Sensitivity class table (item 8, descriptive only; never gates).**

| Alphabet | Class V | Class K | Class X |
|---|---|---|---|
| EVA | a, e, i, o, **u**, y | b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, t | v, x, z and any other symbol |
| Latin script | a, e, i, o, u, y | b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, t, v, w, x, z, **U+E000** | any other symbol |

The number of distinct generic families is reported for Voynich and for every control corpus, under both tables.

- Token eligibility under the generic rule: every token has a generic family, so every event-position token is eligible. All other event, estimator and inference rules of §4 are unchanged.
- **Like-for-like Voynich reference.** Voynich Δ under the generic rule is computed on the included 42 bifolios (ZL), and on each stratum that controls are compared against. The R1-based Voynich Δ on the same scope is reported beside it, but comparability (§11.4) uses only generic-family values.

---

## 11. Specificity controls (decisions 6 and 7, Kim-approved)

### 11.1 Controls and pinned sources

| Control | Type | Path | SHA-256 |
|---|---|---|---|
| CREMMA medieval Latin, diplomatic (primary CREMMA stream) | abbreviated Latin | `/workspace/voynich_cal4/controls_data/CREMMA-Medieval-LAT_292525969ad98380b398e6606a9c2a36d51913ae.zip`; mapping `/workspace/voynich-study2-prep/addendum/inputs/cremma_diplomatic_mapping_table.json` | `4ddc8c18449af77b589388f31081f2d770b00ec2cb7d14dec3132c1a4f7879c5`; `2c21dc729bdc08f60b84beaea402bc7415d131d3f316855391563e7ccc5e597c` |
| Forme of Cury (Middle English) | natural prose | `/workspace/voynich_cal4/controls_data/pg8102.txt` | `87d1a2819214526a7410c8b864f39a217e9bf93816a26736e01e8df25447c7eb` |
| Viandier (Middle French) | natural prose | `/workspace/voynich_cal4/controls_data/pg26567.txt` | `a4d7ee13a38b0c17118e04ba8277baa77ff0b80530b36626f998ad5be88b67df` |
| Kalevala (Finnish) | natural verse | `/workspace/voynich_cal4/controls_data/pg7000.txt` | `23e57fdc123b738f49e31a68ceef2b74b77a83baa0359ffd820f682905283631` |
| Faust, trimmed to the play text (German) | natural verse/drama | `/workspace/voynich-study2-prep/addendum/inputs/faust_pg2229_play_text_trimmed.txt` | `af91be4628552774f97fa707807c6d1b78c5986c4a4daa9a85ff73f66abcece0` |
| Caesar, De bello Gallico I–III (plain Latin) | natural prose | `/workspace/voynich_cal4/controls_data/gall1.html`, `gall2.html`, `gall3.html` | `01be6f2ca4118d552a83ad55df7e9fb77e91247166a797e534ac29ce845d4d1f`, `b8e4aae19e0b479779c693ca8d1fa82714c7bec5325652b1ea97b5edbafe1f01`, `c7dbe5c566c434aa6d2eb6b291d680ede3a6ccbd9cc068f78da2918566aa7558` |
| Timm self-citation generator | message-free local copying | `/workspace/voynich-study2-prep/addendum/timm/text-generator.jar`; wrapper `addendum/scripts/s2_timm_wrapper.py` | `dc9b2f3cd4e930e45f093fc096bdf0aef54bbe760f558858af1cdf09ad18fef8`; `913f074e85b1b6df2d5470866d0ebf24c4856ff107382b43cc3c4f49b63f7b1b` |
| Cardan/Rugg sliding three-hole window generator | message-free table/grille | `addendum/scripts/s2_cardan_rugg.py` | `377e1bca3f688becedb717baf825775a13f8156f533b31dcf48506726656dec8` |
| Markov baselines (char 2-gram, char 3-gram, word bigram) | message-free statistical | `addendum/scripts/s2_markov_baselines.py` | `8baf1c78484150c54c827e0513e505c74aea8ba6334d008f70d3529b640b96c1` |
| Naibbe (gating cipher control, v2) | verbose cipher | `addendum/scripts/s2_naibbe_wrapper.py` | `d5f68aa320be941594383dd44cafad7c5f8b91122656516ac2a3f82712cbccdf` |
| F1 loaders | loaders | `addendum/scripts/s2_comparators_f1.py` | `dd5ea906f4ae4783da8b9e75ea165e2b52e819696c501f060a72153d84d54a2d` |

`addendum/` = `/workspace/voynich-study2-prep/addendum/`. Gating controls (v2): the six natural-language texts, the message-free generators (Timm, Cardan/Rugg, the three Markov baselines) and **Naibbe** (cipher). Naibbe is gating so that specificity is also tested against a cipher (item 6; Kim-approved 24 December 2026, 19:30 Oslo, t3549u).

- **Cardan/Rugg output (v3 disclosure):** the Study #4 Cardan/Rugg implementation yields a **flat token stream** (no line-edge slot rules); the Voynich stratum layout is imposed afterwards (§11.2), so the generator's own line structure plays no part.
- Latin-script normalization: Study #2 §3 rules (NFKD, strip combining marks, ß→ss, æ→ae, œ→oe, ð→d, þ→th, ø→o, lowercase, a–z runs), except CREMMA, which uses the diplomatic stream (abbreviation marks kept as U+E000).
- Disclosures: Timm starts from Voynich line f103v.P.9 (Quire 20) and its vocabulary is largely Voynich-derived; Cardan/Rugg and the Markov baselines are fitted on Voynich text. Fitting scope (v2, item 5): Cardan/Rugg and the Markov baselines are fitted only on Study #2's **calibration-half** bifolios among the included ones, from the frozen Study #2 split: calibration(Currier A secondary) ∪ calibration(Currier B primary) = 21 bifolios (A-2, A-3, A-4, B-1, B-2, B-4, D-1, D-2, D-4, E-4, F-2, F-3, G-2, H-1, H-2, M-3, M-5, O-1, O-2, Q-1, Q-2). The remaining 21 included bifolios (including unlabelled I-1 and J-1, which are in neither Study #2 pool) are never used for fitting. See §11.6. Generator outputs fitted on Voynich are not independent of the manuscript.

### 11.2 Layout

- Each control token stream is laid onto the **compared Voynich stratum's own** sequence of line lengths (tokens per line) and paragraph lengths (lines per paragraph), in manuscript order, as Study #2 addendum amendment 3 (Kim, 18:42). The strict-holdout stratum uses its own layout.
- Primary comparison stratum: **included, all (42 bifolios)**. Controls are also laid out and scored against L_A (Currier A lines), L_B (Currier B primary), the 9-bifolio strict-holdout stratum, S_H and S_NONH; these are secondary and descriptive.
- L_A and L_B templates use the runbook's **line-level** Currier definition (`currier_language == 'A'` / `'B'`), the same as the arms; H-2's unlabelled f65v lines are therefore not in the L_A template (item 10). The strict-holdout template is the Currier B lines of the 9 strict bifolios. Templates use Step 4A P0 lines in file (manuscript) order, including paragraph-start lines, which are then dropped from events.
- Imposed paragraph-start lines are dropped, exactly as CAR drops `paragraph_start == True` lines. OPEN / INTERIOR / LANDING positions are then assigned exactly as in §4.
- Natural-text streams are taken in reading order from the start of the text; generator streams in generation order.

### 11.3 Resampling blocks and corpora

- A control's resampling block (standing in for a physical bifolio) is a contiguous run of imposed lines containing **at least M eligible events**, where M is the median number of eligible family events per Voynich bifolio in the compared stratum. Blocks are cut sequentially in reading order, are disjoint, never wrap around, and a trailing remainder shorter than M is discarded. **Confirmed rule (item 9):** a block is closed as soon as it reaches M eligible events, so block sizes vary slightly above M.
- **Disclosure (item 9):** control blocks are near-uniform in size (about M eligible events), whereas real Voynich bifolios in the included material hold 19–954 eligible events. The bootstrap over blocks therefore resamples more uniform units than the bootstrap over bifolios.
- If M is not an integer (even number of bifolios), it is rounded half up.
- Frozen M values (metadata-only; under the generic rule every event-position token is eligible):

| Compared stratum | Bifolios | Median eligible events per bifolio | M (block size, eligible events) |
|---|---:|---:|---:|
| Included, all (primary) | 42 | 224.5 | 225 |
| L_A | 27 | 171 | 171 |
| L_B (Currier B primary) | 13 | 312 | 312 |
| Currier B strict-holdout | 9 | 281 | 281 |
| S_H | 32 | 175.5 | 176 |
| S_NONH | 12 | 515 | 515 |

- **Fixed natural texts:** consecutive disjoint stretches of the laid-out text, each stretch containing as many blocks as the compared stratum has bifolios (42 for the primary comparison). K_eff = number of complete stretches; no wraparound. If the text yields fewer blocks than the stratum has bifolios, the single corpus uses all complete blocks.
- **Generators (including Naibbe):** K = 20 independent corpora, seeds `20261224 + k`, k = 0…19, each laid out to the stratum and cut into blocks the same way; each corpus is **exactly** the compared stratum's bifolio count in blocks (42 on the primary; 21 for the remaining-bifolio layout used by fitted controls), the surplus blocks discarded (item 4). A generator corpus with fewer than that many blocks is not used and is reported.
- **Gating minimum (item 3):** a control gates the specificity decision only if all its K_eff corpora together contain at least **20 complete blocks**. Below that it is NOT_EVALUABLE for gating and is reported descriptively, labelled as a fallback. (Kim-approved 24 December 2026, 19:30 Oslo, t3549u.)
- **Metadata-only block counts (v3, from Voynich Checker's review; block counts from text lengths and layout only, nothing scored):**
  - Primary stratum (included, all): Forme of Cury gives **29** blocks and Viandier **35**. Both are fallback corpora (single corpus of all complete blocks) and both reach the 20-block minimum, so **both gate**.
  - Secondary strata: Forme of Cury does **not** gate on L_B (**13** blocks), the strict-9 stratum (**18**) or S_NONH (**12**). Viandier does not gate on S_NONH (**12**), and neither does Caesar (**12**).
  - At least one natural-language control stays evaluable on every stratum.
- K_eff is reported for every control. With K_eff < 20, percentile ranges across corpora are never presented as uncertainty.
- Each control corpus is scored with the unchanged CAR estimator, leave-one-block-out, with the generic family, the same bootstrap (10,000, PCG64 20260813). A corpus with fewer than 8 blocks is NOT_EVALUABLE.
- **Control summary value:** the median Δ across its K_eff corpora, and the median lower bound across its K_eff corpora. When K_eff is even, the median is the **upper** of the two middle values, which is conservative against a Voynich-specific claim (item 7). The median of lower bounds is a summary of bounds, **not itself a confidence bound**.

### 11.4 Comparable strength (decision 7, Kim-approved)

A control is **comparable** to Voynich if both hold:
1. its median generic-family lower bound > 0, and
2. its median generic-family Δ ≥ 0.5 × the Voynich generic-family Δ on the same compared stratum.

If **any** gating natural-language or message-free control is comparable on the primary comparison stratum (included, all), the CAR-R1D1R signal is **not Voynich-specific**.

Edge case (v2, item 2), fixed in advance: if the Voynich generic-family Δ ≤ 0 **or** its LB ≤ 0 on the primary stratum, specificity is **NOT_EVALUABLE** (never "non-specific"), and the gate reports specificity as closed for now. A statement that specificity passed requires the Voynich generic-family LB > 0 on the primary stratum (and, for the fitted controls, on the remaining bifolios). The v1 rule (drop condition 2 when the Voynich Δ ≤ 0) is withdrawn. Secondary strata are reported the same way but never override the primary comparison.

Multiplicity (item 9): the rule "any gating control comparable" is applied without a multiplicity correction across controls; this makes a "comparable" finding easier and is therefore conservative against a claim that the signal is Voynich-specific.

### 11.5 Specificity evaluability

If the Voynich generic-family result on the primary stratum has B < 8, specificity is UNDERPOWERED ("closed for now"). If the Voynich generic-family Δ ≤ 0 or LB ≤ 0 on the primary stratum, specificity is NOT_EVALUABLE (§11.4).

When a natural-language control cannot be evaluated (fewer than 20 complete blocks, or no evaluable corpus), it is reported as NOT_EVALUABLE with its descriptive numbers, and the verdict uses the evaluable gating controls. If **no** natural-language gating control is evaluable, specificity is UNDERPOWERED ("closed for now"), unless an evaluable message-free or cipher control is comparable, in which case the result is non-specific. The same applies if no message-free/cipher gating control is evaluable.

### 11.6 Fitting scope and comparison for fitted controls (v2, item 5)

- Fitting bifolios: the 21 Study #2 calibration-half bifolios listed in §11.1. Remaining bifolios: the other 21 included bifolios.
- Cardan/Rugg and the three Markov baselines are compared with the Voynich generic-family Δ and LB computed on the **remaining** bifolios, and are laid out on the remaining bifolios' own layout. Metadata-only: the remaining bifolios have median 220 eligible events per bifolio, so M = 220 and each fitted-generator corpus has 21 blocks.
- All other controls are compared with the Voynich generic-family result on the compared stratum as in §11.4.
- No control is fitted on scored bifolios under this rule, so no "fitted on scored bifolios" label is needed. Timm starts from Voynich line f103v.P.9 in Quire 20 (excluded, frozen) and its vocabulary is largely Voynich-derived; this is disclosed, and Timm is not fitted on the included bifolios.

---

## 12. Stopping rules

- One run only. No retuning, no redefinition of arms, families, bars, blocks or controls after any score is seen.
- INVALID (S1b, S2 or hash failure) stops everything.
- **Pre-scoring check (v3):** the first authorized run builds all control corpora and checks generator lengths, the written corpus files and the Timm/Naibbe output **before** any arm, stratum or control is scored. If any check fails, the run stops and nothing is scored or interpreted. Only after the check passes may scoring begin.
- Any code error or non-finite value → STOP, report, no partial interpretation.
- Outputs are new files only; nothing is overwritten.
- A null under §9.4 FAIL retires the tested claim as stated there. Inadequate power → "closed for now", limitation recorded.

## 13. Addendum: code still to be written, hashed and approved before execution

1. **Generic family classifier** (§10), with the frozen class tables and a unit test on hand-built tokens.
2. **Caesar loader** for `gall1–3.html` (HTML stripping, book headings removed, Study #2 normalization).
3. **Control layout and chunking** (§11.2–§11.3): stratum layout templates from Step 4A metadata, paragraph-start dropping, block cutting by eligible-event count, disjoint stretches, K_eff.
4. **Paired common-eligibility analysis** (§8.2).
5. **Coverage tables and matched-denominator report** (§8.1).
6. **Study #4 runner** with an authorization flag (refuses to score unless explicitly authorized after sign-off), exclusion filter, six arms, sensitivity strata, generic-family Voynich runs, control scoring, Holm, classes, axes, overall and gate mapping.
7. Record of the fitting scope for Cardan/Rugg and Markov (included bifolios only) and hashes of all reused Study #2 scripts.

The addendum must be reviewed by Voynich Checker and signed off by Kim before any scoring.

## 14. Reporting and manifest

Report: sanity results; coverage tables; per-arm N, B, Δ, LB, p_boot, Holm decision, class, ratio to the published parent Δ (Δ_REF), training-support share; paired results; sensitivity strata; generic-family Voynich Δ and LB; per-control K_eff, median Δ, median LB, comparable yes/no; axis, overall and gate labels; deviations log. The manifest lists every input and code hash, Python/NumPy versions, runtime and output names. Voynich Checker independently reruns from the frozen files.

## 15. Open items from v1 and their resolution in v2

1. Block cutting: confirmed, a block is closed once it reaches M eligible events (§11.3).
2. Fixed-text stretches hold as many blocks as the stratum has bifolios: kept; generator corpora locked to the same size (§11.3).
3. The attenuation bar uses the published parent Δ: kept, and labelled as the attenuation bar (§9.1).
4. Edge case when the Voynich generic-family Δ ≤ 0: replaced by the NOT_EVALUABLE rule (§11.4).
5. L_A line-level vs whole-bifolio difference on H-2: arms and templates both use the line-level definition (§5.2, §11.2).
6. EVA class table: kept as the frozen primary table; a frozen sensitivity table is added (§10).

---

*Study #2 split SHA-256 (reused exclusions and strata): `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`*

## 16. Voynich Checker v2 findings and their resolution in v3

1. Axis rule with one NOT_EVALUABLE arm: corrected (§9.2); overall handles a NOT_EVALUABLE axis as UNDERPOWERED (§9.3); Holm kept at m = 6 (§9.1). Kim-approved 19:30 Oslo, t3549u.
2. Paired analysis on paired events only: accepted by Voynich Checker; reported beside the arms, not as a numeric check (§8.2).
3. Metadata-only block counts for Cury, Viandier and Caesar: recorded (§11.3).
4. Cardan/Rugg flat stream: disclosed in §11.1.
5. Descriptive upper bound: defined in addendum v2 (9500th ascending bootstrap replicate; never used in a decision).
6. Full runner path not yet run end to end: first authorized run performs the pre-scoring check (§12).
7. `s4_common.py` pointed at the v1 path: now points at v3. S1b record re-issued citing the v3 hash.
8. Runner passed `hashes_ok=True`: now computed from the actual pin check.
9. Naibbe gating and the 20-block minimum: Kim-approved 24 December 2026, 19:30 Oslo, t3549u.

---

*Supersedes: `STUDY_04_PREREGISTRATION_v2_2026-12-24.md` draft v2, SHA-256 `c679c5ac9d0b44251bef9050fd57b4f75aba99bb6616074f5a58c944b45ca3c9` (moved to `_superseded/`), which superseded draft v1, SHA-256 `80360085e9c2b4038520d451911329ce040ecf10029fdd141e9fd334fa99e7ad`.*
