# Study #4 — results summary (final rerun, `run_2026-12-24d/`), v2

Written 24 December 2026, about 21:58 Oslo. This v2 replaces `STUDY_04_RESULTS_SUMMARY_2026-12-24.md`, which is kept unchanged: in that first file the pre-scoring line printed the whole checks list instead of its count (52). Nothing else differs. Study: CAR-R1D1R six-arm robustness and specificity control (preregistration v3).

## Headline

**Overall: NOT REPRODUCED. Gate: FAIL** (reason given by the runner: "overall NOT REPRODUCED (retired as a within-manuscript robustness claim)"). Specificity: **SPECIFIC** (descriptive context only).

The CAR-R1D1R effect did not reproduce across the six robustness arms. None of the six arms was rejected by Holm–Bonferroni, the two transcription arms were only directional (DIR), and all four Currier and section arms pointed the opposite way (NEG). All three axes are NOT_REPRODUCED. Per prereg §9.3 the overall result is NOT REPRODUCED, and per §9.4 the gate is FAIL: the hypothesis is retired as a within-manuscript robustness claim. The specificity result, SPECIFIC (no gating control comparable), does not change this, because FAIL follows from the robustness verdict alone.

## Governance

- Approval: Kim Svedberg, 24 December 2026, 21:22 Oslo: "Fix bug 2, Checker confirms, rerun to finish". Voynich Checker: "FIX OK TO RERUN for deviation 002" (21:31 Oslo).
- **Governing manifest:** `addendum/SHA256SUMS_v3_2026-12-24` (sha256 `250b7967…014d`). It verified with 0 failures before launch and again after the run.
- **Deviations cited:** deviation 001 (`s4_prescoring.py` stream-length lookup) and deviation 002 (`s4_arms.py` `generic_voynich` filter for `included_all`), both in `DEVIATIONS_LOG.md`.
- The locked `addendum/STUDY_04_ADDENDUM_v2_2026-12-24.md` still lists the old hashes of `s4_prescoring.py` (l.43) and `s4_arms.py` (l.34), because that file is locked and was not edited. `SHA256SUMS_v3_2026-12-24` governs those two scripts. The runner recorded the fixed hashes in its manifest: `s4_prescoring.py` `fe1dfa66…afc2`, `s4_arms.py` `c3930d9b…ea19`.
- **Blinding disclosure:** the specificity, gate and overall-verdict steps were run after the robustness results of `run_2026-12-24c` were known (overall NOT REPRODUCED, all three axes NOT_REPRODUCED). So they were not blind. No threshold, seed or parameter was changed after the robustness results were seen; the only code change after run c was the one-line deviation 002 fix, confirmed by Voynich Checker.
- Runs `run_2026-12-24/`, `run_2026-12-24b/` and `run_2026-12-24c/` were left untouched as records of the earlier attempts. The control corpora in run d were rebuilt from the locked seeds. They came out byte-identical to run c's corpora, which is expected because generation is deterministic.

## Run

- Command: the §8 command of `FIX_REVIEW_PACKET_DEV002_2026-12-24.md`, run exactly, one attempt, with `setsid nohup` and `STUDY04_AUTHORIZED=1`.
- Start: 24 December 2026, 21:32:19 Oslo. End: 21:49:29 Oslo (runner `seconds` = 1029.6, about 17.2 minutes). Exit normal; the log has no traceback.
- Status in `study04_result.json`: `OK`.

## Sanity

- S1b: exact = True; N = 18983, B = 50, Δ = 0.014475086367733125, LB = 0.008430004866682158 (published parent reproduced).
- S2: 3986/3986 lines token-identical, missing loci 0, result identical = True, bridge = True.
- sanity ok = True.

## Pre-scoring check (fixed, deviation 001)

- ok = True, failures = 0, checks = 52 (pre-scoring check: generator lengths, corpus files, Timm/Naibbe output; no scoring).
- 517 control-corpus files were built.

## Robustness arms

Parent Δ = 0.014475086367733125; attenuation bar = 0.0072375431838665625. Holm m = 6, α = 0.05.

| Arm | N | B | Δ | LB (95%) | p_boot | class | Holm reject | Δ / parent Δ |
|---|---|---|---|---|---|---|---|---|
| REF_INCL (reference, descriptive) | 12190 | 42 | 0.0050 | -0.0017 | 0.1079 | — | — | — |
| T_IT | 12724 | 42 | 0.0020 | -0.0051 | 0.3156 | DIR | False | 0.1375 |
| T_RF | 11547 | 42 | 0.0083 | 0.0009 | 0.0345 | DIR | False | 0.5729 |
| L_A | 5774 | 27 | -0.0178 | -0.0313 | 0.9866 | NEG | False | -1.2308 |
| L_B | 6134 | 13 | -0.0029 | -0.0129 | 0.6554 | NEG | False | -0.2029 |
| S_H | 5949 | 32 | -0.0029 | -0.0125 | 0.6965 | NEG | False | -0.2014 |
| S_NONH | 6107 | 12 | -0.0134 | -0.0222 | 0.9885 | NEG | False | -0.9269 |

Sensitivity (descriptive):
- L_B_strict9: N = 2850, B = 9, Δ = -0.0041, LB = -0.0180, p = 0.6408.
- QUIRE_M_only: 3314 eligible events, 4 bifolios (B < 8: counts only, no inference).
- UNLABELLED_I1_J1: 147 eligible events, 2 bifolios (B < 8: counts only, no inference).

### Axes and overall

- transcription: NOT_REPRODUCED
- currier: NOT_REPRODUCED
- section: NOT_REPRODUCED
- **Robustness overall: NOT REPRODUCED.**

Paired common-eligibility analysis (descriptive only):
- T_IT: 7577 paired positions; ZL on paired Δ = -0.0015 (LB -0.0110); alt on paired Δ = -0.0051 (LB -0.0138).
- T_RF: 7901 paired positions; ZL on paired Δ = -0.0024 (LB -0.0108); alt on paired Δ = -0.0000 (LB -0.0082).

### Reproduction check against run c

`cmp run_2026-12-24c/robustness_arms.json run_2026-12-24d/robustness_arms.json`: byte-identical. `sanity.json`, `prescoring_check.json`, `coverage_tables.json` and `paired_descriptive.json` are also byte-identical between runs c and d.

## Specificity (descriptive context only; it cannot change the overall verdict)

Voynich generic-family references (`voynich_generic_references.json`):

| Stratum | N | B | generic primary Δ | LB | generic sensitivity-table Δ | LB | r1 Δ |
|---|---|---|---|---|---|---|---|
| included_all | 12396 | 42 | 0.0872 | 0.0763 | 0.0872 | 0.0764 | 0.0050 |
| L_A | 5907 | 27 | 0.0722 | 0.0516 | 0.0723 | 0.0517 | -0.0178 |
| L_B | 6320 | 13 | 0.0586 | 0.0459 | 0.0586 | 0.0459 | -0.0029 |
| B_strict9 | 3007 | 9 | 0.0346 | 0.0186 | 0.0346 | 0.0186 | -0.0041 |
| S_H | 6102 | 32 | 0.0749 | 0.0615 | 0.0749 | 0.0615 | -0.0029 |
| S_NONH | 6287 | 12 | 0.0501 | 0.0348 | 0.0499 | 0.0345 | -0.0134 |
| remaining_not_fitting | 6209 | 21 | 0.0634 | 0.0473 | 0.0639 | 0.0476 | -0.0061 |

Under the generic family rule the Voynich Δ on the primary stratum (included, all) is 0.0872 with LB 0.0763, so specificity is evaluable (§11.5). For comparison, the r1 (CAR) Δ on the same 42 bifolios is 0.0050 with LB −0.0017.

Controls (`controls.json`). Comparable (§11.4) = median LB > 0 and median Δ ≥ 0.5 × Voynich generic Δ on the compared stratum.

| Stratum | Control | K_eff / evaluable | Blocks | Median Δ | Median LB | Status | Gating | Comparable |
|---|---|---|---|---|---|---|---|---|
| included_all | cremma | 3 / 3 | 126 | -0.0330 | -0.0377 | OK | True | False |
| included_all | forme_of_cury | 1 / 1 | 29 | -0.0353 | -0.0401 | OK | True | False |
| included_all | viandier | 1 / 1 | 35 | -0.0362 | -0.0419 | OK | True | False |
| included_all | kalevala | 4 / 4 | 168 | -0.0408 | -0.0462 | OK | True | False |
| included_all | faust | 2 / 2 | 84 | -0.0376 | -0.0427 | OK | True | False |
| included_all | caesar | 1 / 1 | 42 | -0.0498 | -0.0541 | OK | True | False |
| included_all | timm | 20 / 20 | 840 | -0.0414 | -0.0470 | OK | True | False |
| included_all | naibbe | 20 / 20 | 840 | -0.0393 | -0.0439 | OK | True | False |
| L_A | cremma | 7 / 7 | 189 | -0.0430 | -0.0504 | OK | True | False |
| L_A | forme_of_cury | 1 / 1 | 27 | -0.0398 | -0.0460 | OK | True | False |
| L_A | viandier | 1 / 1 | 27 | -0.0381 | -0.0460 | OK | True | False |
| L_A | kalevala | 8 / 8 | 216 | -0.0418 | -0.0492 | OK | True | False |
| L_A | faust | 3 / 3 | 81 | -0.0437 | -0.0509 | OK | True | False |
| L_A | caesar | 1 / 1 | 27 | -0.0492 | -0.0582 | OK | True | False |
| L_A | timm | 20 / 20 | 540 | -0.0504 | -0.0574 | OK | True | False |
| L_A | naibbe | 20 / 20 | 540 | -0.0398 | -0.0464 | OK | True | False |
| L_B | cremma | 9 / 9 | 117 | -0.0330 | -0.0388 | OK | True | False |
| L_B | forme_of_cury | 1 / 1 | 13 | -0.0421 | -0.0476 | NOT_EVALUABLE | False | None |
| L_B | viandier | 2 / 2 | 26 | -0.0366 | -0.0477 | OK | True | False |
| L_B | kalevala | 10 / 10 | 130 | -0.0347 | -0.0424 | OK | True | False |
| L_B | faust | 4 / 4 | 52 | -0.0366 | -0.0458 | OK | True | False |
| L_B | caesar | 2 / 2 | 26 | -0.0453 | -0.0527 | OK | True | False |
| L_B | timm | 20 / 20 | 260 | -0.0468 | -0.0556 | OK | True | False |
| L_B | naibbe | 20 / 20 | 260 | -0.0360 | -0.0420 | OK | True | False |
| B_strict9 | cremma | 14 / 14 | 126 | -0.0294 | -0.0395 | OK | True | False |
| B_strict9 | forme_of_cury | 2 / 2 | 18 | -0.0481 | -0.0569 | NOT_EVALUABLE | False | None |
| B_strict9 | viandier | 3 / 3 | 27 | -0.0447 | -0.0559 | OK | True | False |
| B_strict9 | kalevala | 17 / 17 | 153 | -0.0292 | -0.0365 | OK | True | False |
| B_strict9 | faust | 7 / 7 | 63 | -0.0384 | -0.0486 | OK | True | False |
| B_strict9 | caesar | 3 / 3 | 27 | -0.0394 | -0.0496 | OK | True | False |
| B_strict9 | timm | 20 / 20 | 180 | -0.0477 | -0.0563 | OK | True | False |
| B_strict9 | naibbe | 20 / 20 | 180 | -0.0377 | -0.0472 | OK | True | False |
| S_H | cremma | 6 / 6 | 192 | -0.0365 | -0.0430 | OK | True | False |
| S_H | forme_of_cury | 1 / 1 | 32 | -0.0388 | -0.0437 | OK | True | False |
| S_H | viandier | 1 / 1 | 32 | -0.0447 | -0.0509 | OK | True | False |
| S_H | kalevala | 7 / 7 | 224 | -0.0464 | -0.0525 | OK | True | False |
| S_H | faust | 3 / 3 | 96 | -0.0444 | -0.0503 | OK | True | False |
| S_H | caesar | 1 / 1 | 32 | -0.0500 | -0.0576 | OK | True | False |
| S_H | timm | 20 / 20 | 640 | -0.0478 | -0.0557 | OK | True | False |
| S_H | naibbe | 20 / 20 | 640 | -0.0393 | -0.0450 | OK | True | False |
| S_NONH | cremma | 6 / 6 | 72 | -0.0323 | -0.0384 | OK | True | False |
| S_NONH | forme_of_cury | 1 / 1 | 12 | -0.0344 | -0.0401 | NOT_EVALUABLE | False | None |
| S_NONH | viandier | 1 / 1 | 12 | -0.0410 | -0.0474 | NOT_EVALUABLE | False | None |
| S_NONH | kalevala | 7 / 7 | 84 | -0.0409 | -0.0467 | OK | True | False |
| S_NONH | faust | 3 / 3 | 36 | -0.0389 | -0.0458 | OK | True | False |
| S_NONH | caesar | 1 / 1 | 12 | -0.0438 | -0.0494 | NOT_EVALUABLE | False | None |
| S_NONH | timm | 20 / 20 | 240 | -0.0412 | -0.0467 | OK | True | False |
| S_NONH | naibbe | 20 / 20 | 240 | -0.0367 | -0.0416 | OK | True | False |
| remaining_not_fitting | cardan_rugg | 20 / 20 | 420 | -0.0495 | -0.0594 | OK | True | False |
| remaining_not_fitting | markov_char2 | 20 / 20 | 420 | -0.0288 | -0.0338 | OK | True | False |
| remaining_not_fitting | markov_char3 | 20 / 20 | 420 | -0.0313 | -0.0384 | OK | True | False |
| remaining_not_fitting | markov_word2 | 20 / 20 | 420 | -0.0596 | -0.0692 | OK | True | False |

Every control median Δ is negative (about −0.029 to −0.060), and no control is comparable on any stratum.

NOT_EVALUABLE for gating (fewer than 20 complete blocks; descriptive only, per §11.5): forme_of_cury on L_B (13 blocks); forme_of_cury on B_strict9 (18 blocks); forme_of_cury on S_NONH (12 blocks); viandier on S_NONH (12 blocks); caesar on S_NONH (12 blocks). On each of these strata other natural-language and message-free gating controls were evaluable, so this does not make specificity UNDERPOWERED. No UNDERPOWERED result occurred.

**Specificity status: SPECIFIC**; reasons: none. Comparable flags in `study04_result.json`: all 12 entries false (cremma, forme_of_cury, viandier, kalevala, faust, caesar, timm, naibbe, markov_word2 (fitted; vs remaining-bifolio Voynich reference), markov_char2 (fitted; vs remaining-bifolio Voynich reference), cardan_rugg (fitted; vs remaining-bifolio Voynich reference), markov_char3 (fitted; vs remaining-bifolio Voynich reference)).

## Gate and overall verdict

- Gate label: **FAIL**. Reasons: ['overall NOT REPRODUCED (retired as a within-manuscript robustness claim)']. Notes: none.
- Overall robustness verdict: **NOT REPRODUCED**.
- Check against the prereg text: §9.3 says overall NOT REPRODUCED = transcription axis NOT_REPRODUCED, or ≥ 2 axes NOT_REPRODUCED. Here the transcription axis is NOT_REPRODUCED and all three axes are NOT_REPRODUCED, so the overall result is NOT REPRODUCED. §9.4 says FAIL = overall NOT REPRODUCED (hypothesis retired as a within-manuscript robustness claim), or non-specific. So the gate is FAIL whatever specificity shows.

## Files

- `run_2026-12-24d/`: sanity.json, control_corpora/ (517 files), prescoring_check.json, coverage_tables.json, robustness_arms.json, paired_descriptive.json, voynich_generic_references.json, controls.json, study04_result.json, SHA256SUMS_run.
- `run_2026-12-24d.log`: stdout/stderr of the run ("Total ambiguity retries: 0" and the final JSON).
