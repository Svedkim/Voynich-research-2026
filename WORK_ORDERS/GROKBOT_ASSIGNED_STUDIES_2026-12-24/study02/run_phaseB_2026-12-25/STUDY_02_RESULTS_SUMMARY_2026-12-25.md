# Study #2 - Results summary and final verdict (25 December 2026)

Voynich Study #2: 4-target joint benchmark on non-Q20 quires. Preregistration v2 (SHA-256 56a83348f63769510b2837dc28199df4adbaba3077b9c06aa7bb017022e09892), script addenda v2-v4.1, governing code addendum/scripts_v4_1/ (manifest SHA256SUMS_v4_1_2026-12-24, SHA-256 b57ec9864df1da49c9f3cf263d3efffe9a27175c00e427fb5b37bc936e745d0d, verified with 0 failures).

## Final verdict

**H2-joint is NOT SUPPORTED for the tested parameterizations.** No tested family reaches JOINT PASS on the primary Currier B stratum (prereg section 1, falsification criterion). All 14 comparator families are **FAIL** on the primary Currier B arm, and all 14 are FAIL on the strict-holdout and Currier A arms as well. Every family is CONSISTENT across primary Currier B and Currier A (no MIXED or SPLIT-ARM).

**Target 3 is UNDERPOWERED, "closed for now",** on all three Voynich evaluation arms (largest network component 4, 2 and 3 passages against the floor of 30). Under prereg sections 6 and 9 the best attainable family verdict was therefore "JOINT PASS on powered targets; Target 3 closed for now". No family came close: the best result on the primary arm is Naibbe with 1 of the 3 powered targets (Target 4); every other family passed 0 of 3. All 14 families are retired in their tested parameterization (0-1 of the powered targets).

Phase A (reported earlier): the Target 1 exit ramp did not fire (primary whole-pair 54.76%, facing 69.59%); decision "proceed to Phase B". Targets 1 and 2 reproduce the published patterns on the held-out evaluation bifolios.

## Run record

- Phase B ran as 14 family chunks in the fixed order recorded in addendum/PHASE_B_DECISION_2026-12-25.md (Kim, 00:13 Oslo: "Run here, capped at 24 h; hand any leftover to GPT"). Start 00:23:55 CET, last chunk ended 01:52:31 CET, ORCHESTRATOR DONE 01:52:31 CET. All 14 chunks exit=0; no crash, no rerun, nothing handed to GPT. Elapsed about 1 h 29 min, inside the 24 h cap.
- Settings: --nulls 1999 --workers 6 (t3_workers = 6 in every chunk output).
- Peak memory (memory_samples.log): 7,127 MB for the run (single-process peak 7,127 MB) at 01:27:01 CET, during markov_char3; minimum available memory 7,079 MB; no LOW_MEMORY flag.
- Phase A file results_phaseA.json SHA-256 1562a34dd09d1fc4e4c0f9a4c5f1b1e5fc43431e0df17b0db548dfd4be5d7d5a (matches the decision record).

## How the verdict was assembled

- Neither s2_run_study02.py nor s2_verdicts.py has a combine or final-verdict function. As the decision record (section 3) specifies, combined_verdict.json -> combined_results_phaseB was assembled by copying each family's entries unchanged from its chunk output; a check confirms all 14 copies are identical to the chunk files.
- The family verdicts, per-target statuses, bands and cross-arm labels are the runner's own outputs. They were re-derived from the stored statuses with the locked s2_verdicts.family_verdict and cross_arm as a consistency check: 0 mismatches.
- Computed outside the locked code, by applying the written rules: the study-level statement "H2-joint NOT SUPPORTED", which applies prereg section 1 to the family verdicts, and the Target 3 counts across comparators.

## Primary Currier B (evaluation arm, 6 bifolios) - governs the verdict

Voynich (ZL, 568 evaluation lines): **T1** whole-pair 54.76%, facing 69.59%, gap 14.83 pp. **T2** ordinary 62.13%, turn 51.11%, drop 11.02 pp. **T4** h2 1.934 bits, word-length SD 1.812, TTR 0.347, V 21. **T3** UNDERPOWERED (closed for now), largest component 4, no nulls run, ch/sh recovered: False.

Bifolio-clustered 95% bootstrap CIs: T1 whole 53.44-55.50, facing 65.16-71.98; T2 ordinary 61.52-62.90, turn 48.05-53.90; T4 h2 1.792-2.024, SD 1.763-1.850, TTR 0.164-0.352.

Comparator values are the median across K_eff corpora, with the 2.5-97.5 percentile range in brackets (descriptive only, not uncertainty, when K_eff < 20). "Clauses" shows each band clause in order: Y = met, N = not met. A family matches Voynich on a target only if every clause is met (PASS).

### Target 1 - whole-pair floor and facing advantage

| Family | Kind | K_eff | Whole % | Facing % | Gap pp | Clauses (1: W within 3; 2: F within 4; 3: gap >= 10) | T1 |
|---|---|---|---|---|---|---|---|
| **Voynich** | | | 54.76 | 69.59 | 14.83 | | |
| cardan_rugg | generator | 20 | 52.91 [50.74-54.81] | 49.92 [47.23-55.08] | -2.99 | Y N N | FAIL |
| cremma_diplomatic | fixed_natural_text | 5 | 57.74 [52.62-59.33] | 55.21 [52.63-57.46] | -2.52 | Y N N | FAIL |
| cremma_perturbed | fixed_natural_text | 5 | 56.07 [52.06-56.49] | 58.38 [57.28-59.81] | 2.31 | Y N N | FAIL |
| cremma_stripped_az | fixed_natural_text | 5 | 55.80 [55.27-58.12] | 54.19 [51.15-56.15] | -1.61 | Y N N | FAIL |
| faust | fixed_natural_text | 3 | 63.61 [63.07-66.36] | 59.16 [58.75-59.22] | -4.46 | N N N | FAIL |
| forme_of_cury | fixed_natural_text | 1 | 88.12 [88.12-88.12] | 72.27 [72.27-72.27] | -15.85 | N Y N | FAIL |
| kalevala | fixed_natural_text | 6 | 60.95 [56.39-66.07] | 54.38 [51.64-57.20] | -6.57 | N N N | FAIL |
| markov_char2 | generator | 20 | 50.14 [47.83-52.44] | 49.21 [45.09-53.92] | -0.93 | N N N | FAIL |
| markov_char3 | generator | 20 | 51.78 [49.94-53.94] | 75.11 [72.84-76.65] | 23.32 | Y N Y | FAIL |
| markov_word2 | generator | 20 | 49.97 [49.76-50.19] | 50.18 [47.21-51.48] | 0.20 | N N N | FAIL |
| naibbe | generator | 20 | 53.42 [52.48-54.93] | 50.86 [46.56-53.03] | -2.56 | Y N N | FAIL |
| slot_grammar_f3 | generator | 20 | 49.90 [49.32-50.47] | 49.48 [47.69-51.04] | -0.42 | N N N | FAIL |
| timm | generator | 20 | 53.36 [52.05-55.51] | 53.00 [50.89-55.08] | -0.36 | Y N N | FAIL |
| viandier | fixed_natural_text | 1 | 87.35 [87.35-87.35] | 65.58 [65.58-65.58] | -21.77 | N N N | FAIL |

### Target 2 - two-join boundary drop

| Family | K_eff | Ordinary % | Turn % | Drop pp | Clauses (1: O within 3; 2: T within 3; 3: drop >= 6; 4: drop within 3 of Voynich) | T2 |
|---|---|---|---|---|---|---|
| **Voynich** | | 62.13 | 51.11 | 11.02 | | |
| cardan_rugg | 20 | 50.23 [48.75-51.49] | 50.27 [48.79-54.47] | -0.04 | N Y N N | FAIL |
| cremma_diplomatic | 5 | 54.59 [52.10-54.82] | 54.43 [50.57-57.84] | 0.15 | N N N N | FAIL |
| cremma_perturbed | 5 | 54.83 [54.10-56.76] | 57.38 [53.46-59.05] | -2.55 | N N N N | FAIL |
| cremma_stripped_az | 5 | 52.44 [52.02-55.19] | 54.12 [51.38-59.38] | -1.68 | N N N N | FAIL |
| faust | 3 | 56.69 [56.10-57.24] | 54.76 [52.77-61.12] | 1.93 | N N N N | FAIL |
| forme_of_cury | 1 | 67.69 [67.69-67.69] | 69.60 [69.60-69.60] | -1.91 | N N N N | FAIL |
| kalevala | 6 | 53.35 [52.62-55.14] | 52.99 [51.34-57.07] | 0.37 | N Y N N | FAIL |
| markov_char2 | 20 | 49.59 [49.23-50.27] | 50.17 [47.40-53.61] | -0.57 | N Y N N | FAIL |
| markov_char3 | 20 | 66.75 [65.70-67.40] | 66.90 [64.48-69.96] | -0.15 | N N N N | FAIL |
| markov_word2 | 20 | 50.03 [49.38-50.83] | 49.15 [47.27-54.11] | 0.88 | N Y N N | FAIL |
| naibbe | 20 | 50.64 [49.55-51.52] | 50.44 [46.44-52.62] | 0.20 | N Y N N | FAIL |
| slot_grammar_f3 | 20 | 49.80 [49.30-50.95] | 50.23 [45.76-54.21] | -0.43 | N Y N N | FAIL |
| timm | 20 | 52.22 [51.47-52.84] | 51.56 [47.97-53.53] | 0.66 | N Y N N | FAIL |
| viandier | 1 | 62.71 [62.71-62.71] | 59.62 [59.62-59.62] | 3.09 | Y N N N | FAIL |

### Target 4 - low h2 and word-length spread

| Family | K_eff | h2 bits | SD | TTR | V | Clauses (1: h2 within 0.15, and V 20-30 for generators; 2: SD within 0.20; 3: TTR within 25%) | T4 |
|---|---|---|---|---|---|---|---|
| **Voynich** | | 1.934 | 1.812 | 0.347 | 21 | | |
| cardan_rugg | 20 | 2.828 [2.799-2.864] | 1.779 [1.690-1.824] | 0.382 [0.351-0.402] | 20 | N Y Y | FAIL |
| cremma_diplomatic | 5 | 3.352 [3.313-3.373] | 2.508 [2.261-2.577] | 0.456 [0.392-0.583] | 25 | N N N | FAIL |
| cremma_perturbed | 5 | 3.450 [3.403-3.479] | 3.060 [2.529-3.161] | 0.555 [0.468-0.640] | 25 | N N N | FAIL |
| cremma_stripped_az | 5 | 3.292 [3.256-3.359] | 2.290 [2.024-2.390] | 0.449 [0.388-0.545] | 24 | N N N | FAIL |
| faust | 3 | 2.924 [2.909-2.960] | 2.439 [2.422-2.471] | 0.342 [0.336-0.367] | 26 | N N Y | FAIL |
| forme_of_cury | 1 | 2.664 [2.664-2.664] | 1.782 [1.782-1.782] | 0.148 [0.148-0.148] | 26 | N Y N | FAIL |
| kalevala | 6 | 3.083 [3.074-3.100] | 2.629 [2.512-2.687] | 0.557 [0.511-0.609] | 19 | N N N | FAIL |
| markov_char2 | 20 | 2.033 [2.016-2.049] | 3.668 [3.582-3.786] | 0.459 [0.451-0.468] | 20 | Y N N | FAIL |
| markov_char3 | 20 | 2.956 [2.930-3.007] | 4.477 [4.315-4.661] | 0.498 [0.491-0.510] | 20 | N N N | FAIL |
| markov_word2 | 20 | 2.301 [2.286-2.320] | 1.971 [1.916-2.021] | 0.333 [0.331-0.337] | 20 | N Y Y | FAIL |
| naibbe | 20 | 2.017 [1.990-2.031] | 1.622 [1.588-1.656] | 0.398 [0.387-0.405] | 20 | Y Y Y | PASS |
| slot_grammar_f3 | 20 | 2.264 [2.242-2.274] | 2.032 [1.995-2.053] | 0.464 [0.455-0.472] | 18 | N N N | FAIL |
| timm | 20 | 1.845 [1.739-1.970] | 1.638 [1.551-1.913] | 0.250 [0.222-0.281] | 20 | Y Y N | FAIL |
| viandier | 1 | 2.776 [2.776-2.776] | 2.244 [2.244-2.244] | 0.172 [0.172-0.172] | 23 | N N N | FAIL |

### Verdicts

| Family | T1 | T2 | T3 | T4 | Powered targets passed | Verdict | Cross-arm (primary B vs A) |
|---|---|---|---|---|---|---|---|
| cardan_rugg | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_diplomatic | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_perturbed | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_stripped_az | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| faust | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| forme_of_cury | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| kalevala | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_char2 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_char3 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_word2 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| naibbe | FAIL | FAIL | UNDERPOWERED | PASS | 1 of 3 | FAIL | CONSISTENT |
| slot_grammar_f3 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| timm | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| viandier | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |

## Strict-holdout Currier B (sensitivity stratum; never overrides the primary)

Voynich (ZL, 283 evaluation lines): **T1** whole-pair 51.86%, facing 64.77%, gap 12.92 pp. **T2** ordinary 61.14%, turn 48.78%, drop 12.36 pp. **T4** h2 2.045 bits, word-length SD 1.835, TTR 0.454, V 21. **T3** UNDERPOWERED (closed for now), largest component 2, no nulls run, ch/sh recovered: False.

Bifolio-clustered 95% bootstrap CIs: T1 whole 51.29-52.30, facing 60.41-67.35; T2 ordinary 58.98-62.22, turn 42.58-53.46; T4 h2 1.987-2.046, SD 1.788-1.856, TTR 0.205-0.454.

Comparator values are the median across K_eff corpora, with the 2.5-97.5 percentile range in brackets (descriptive only, not uncertainty, when K_eff < 20). "Clauses" shows each band clause in order: Y = met, N = not met. A family matches Voynich on a target only if every clause is met (PASS).

### Target 1 - whole-pair floor and facing advantage

| Family | Kind | K_eff | Whole % | Facing % | Gap pp | Clauses (1: W within 3; 2: F within 4; 3: gap >= 10) | T1 |
|---|---|---|---|---|---|---|---|
| **Voynich** | | | 51.86 | 64.77 | 12.92 | | |
| cardan_rugg | generator | 20 | 52.40 [49.96-56.25] | 50.44 [45.26-55.86] | -1.96 | Y N N | FAIL |
| cremma_diplomatic | fixed_natural_text | 12 | 54.99 [51.24-58.97] | 53.57 [51.78-57.79] | -1.42 | N N N | FAIL |
| cremma_perturbed | fixed_natural_text | 12 | 52.59 [50.42-56.32] | 55.48 [48.95-60.06] | 2.90 | Y N N | FAIL |
| cremma_stripped_az | fixed_natural_text | 11 | 54.85 [52.04-58.40] | 53.01 [50.95-59.59] | -1.83 | Y N N | FAIL |
| faust | fixed_natural_text | 6 | 58.97 [58.13-63.82] | 57.76 [55.50-58.58] | -1.21 | N N N | FAIL |
| forme_of_cury | fixed_natural_text | 2 | 86.04 [85.68-86.40] | 71.12 [69.75-72.48] | -14.93 | N N N | FAIL |
| kalevala | fixed_natural_text | 14 | 59.03 [53.86-63.21] | 52.83 [49.14-58.44] | -6.20 | N N N | FAIL |
| markov_char2 | generator | 20 | 49.63 [48.40-51.95] | 49.39 [45.55-54.30] | -0.24 | Y N N | FAIL |
| markov_char3 | generator | 20 | 50.64 [49.24-52.06] | 73.18 [71.45-75.81] | 22.54 | Y N Y | FAIL |
| markov_word2 | generator | 20 | 50.04 [49.54-50.41] | 49.35 [47.46-52.10] | -0.69 | Y N N | FAIL |
| naibbe | generator | 20 | 51.99 [50.80-53.29] | 50.34 [48.36-53.44] | -1.65 | Y N N | FAIL |
| slot_grammar_f3 | generator | 20 | 50.05 [49.07-50.79] | 49.46 [47.76-52.65] | -0.58 | Y N N | FAIL |
| timm | generator | 20 | 52.75 [50.16-54.66] | 52.97 [48.08-55.62] | 0.22 | Y N N | FAIL |
| viandier | fixed_natural_text | 2 | 82.85 [81.45-84.24] | 65.66 [63.45-67.86] | -17.19 | N Y N | FAIL |

### Target 2 - two-join boundary drop

| Family | K_eff | Ordinary % | Turn % | Drop pp | Clauses (1: O within 3; 2: T within 3; 3: drop >= 6; 4: drop within 3 of Voynich) | T2 |
|---|---|---|---|---|---|---|
| **Voynich** | | 61.14 | 48.78 | 12.36 | | |
| cardan_rugg | 20 | 50.40 [47.15-52.70] | 50.61 [45.17-56.22] | -0.21 | N Y N N | FAIL |
| cremma_diplomatic | 12 | 52.44 [50.06-55.52] | 52.48 [48.38-57.86] | -0.04 | N N N N | FAIL |
| cremma_perturbed | 12 | 53.43 [51.98-58.17] | 52.84 [49.06-61.04] | 0.60 | N N N N | FAIL |
| cremma_stripped_az | 11 | 52.28 [51.57-55.65] | 50.56 [46.65-60.33] | 1.72 | N Y N N | FAIL |
| faust | 6 | 55.20 [53.99-56.36] | 52.76 [52.45-59.44] | 2.43 | N N N N | FAIL |
| forme_of_cury | 2 | 67.45 [67.01-67.89] | 64.04 [63.93-64.15] | 3.41 | N N N N | FAIL |
| kalevala | 14 | 52.87 [51.64-54.88] | 53.51 [49.51-56.35] | -0.64 | N N N N | FAIL |
| markov_char2 | 20 | 50.05 [48.86-50.68] | 49.07 [44.82-58.32] | 0.99 | N Y N N | FAIL |
| markov_char3 | 20 | 66.33 [64.21-67.54] | 66.28 [63.43-67.38] | 0.06 | N N N N | FAIL |
| markov_word2 | 20 | 50.17 [49.18-50.84] | 50.42 [43.26-54.64] | -0.25 | N Y N N | FAIL |
| naibbe | 20 | 50.08 [49.23-51.54] | 50.98 [44.87-57.00] | -0.90 | N Y N N | FAIL |
| slot_grammar_f3 | 20 | 50.15 [48.69-51.10] | 49.36 [46.21-55.16] | 0.80 | N Y N N | FAIL |
| timm | 20 | 52.07 [50.56-53.45] | 51.81 [45.44-57.32] | 0.26 | N N N N | FAIL |
| viandier | 2 | 61.27 [58.93-63.61] | 62.39 [60.66-64.12] | -1.12 | Y N N N | FAIL |

### Target 4 - low h2 and word-length spread

| Family | K_eff | h2 bits | SD | TTR | V | Clauses (1: h2 within 0.15, and V 20-30 for generators; 2: SD within 0.20; 3: TTR within 25%) | T4 |
|---|---|---|---|---|---|---|---|
| **Voynich** | | 2.045 | 1.835 | 0.454 | 21 | | |
| cardan_rugg | 20 | 2.930 [2.829-2.981] | 1.743 [1.634-1.817] | 0.440 [0.340-0.483] | 20 | N Y Y | FAIL |
| cremma_diplomatic | 12 | 3.295 [3.190-3.382] | 2.499 [2.001-2.649] | 0.523 [0.370-0.688] | 24 | N N Y | FAIL |
| cremma_perturbed | 12 | 3.404 [3.311-3.480] | 2.902 [2.460-3.286] | 0.606 [0.477-0.726] | 25 | N N N | FAIL |
| cremma_stripped_az | 11 | 3.241 [3.099-3.291] | 2.166 [1.818-2.581] | 0.530 [0.322-0.665] | 23 | N N Y | FAIL |
| faust | 6 | 2.907 [2.900-2.930] | 2.450 [2.369-2.529] | 0.408 [0.367-0.430] | 26 | N N Y | FAIL |
| forme_of_cury | 2 | 2.641 [2.613-2.669] | 1.790 [1.785-1.795] | 0.185 [0.182-0.187] | 26 | N Y N | FAIL |
| kalevala | 14 | 3.063 [3.044-3.096] | 2.595 [2.476-2.666] | 0.609 [0.555-0.692] | 19 | N N N | FAIL |
| markov_char2 | 20 | 2.227 [2.206-2.254] | 3.840 [3.701-3.921] | 0.542 [0.522-0.555] | 20 | N N Y | FAIL |
| markov_char3 | 20 | 3.551 [3.519-3.608] | 6.390 [6.136-6.637] | 0.656 [0.642-0.676] | 20 | N N N | FAIL |
| markov_word2 | 20 | 2.256 [2.229-2.271] | 1.918 [1.836-1.965] | 0.354 [0.347-0.358] | 20 | N Y Y | FAIL |
| naibbe | 20 | 2.011 [1.986-2.031] | 1.615 [1.579-1.660] | 0.466 [0.450-0.484] | 20 | Y N Y | FAIL |
| slot_grammar_f3 | 20 | 2.357 [2.336-2.382] | 2.097 [2.071-2.143] | 0.579 [0.558-0.596] | 18 | N N N | FAIL |
| timm | 20 | 1.806 [1.715-1.940] | 1.645 [1.522-1.931] | 0.291 [0.256-0.326] | 19 | N Y N | FAIL |
| viandier | 2 | 2.743 [2.712-2.775] | 2.231 [2.182-2.279] | 0.213 [0.207-0.218] | 23 | N N N | FAIL |

### Verdicts

| Family | T1 | T2 | T3 | T4 | Powered targets passed | Verdict | Cross-arm (primary B vs A) |
|---|---|---|---|---|---|---|---|
| cardan_rugg | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_diplomatic | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_perturbed | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_stripped_az | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| faust | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| forme_of_cury | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| kalevala | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_char2 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_char3 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_word2 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| naibbe | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| slot_grammar_f3 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| timm | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| viandier | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |

## Currier A (secondary arm)

Voynich (ZL, 709 evaluation lines): **T1** whole-pair 53.82%, facing 64.14%, gap 10.32 pp. **T2** ordinary 58.62%, turn 53.15%, drop 5.48 pp. **T4** h2 2.126 bits, word-length SD 1.865, TTR 0.411, V 24. **T3** UNDERPOWERED (closed for now), largest component 3, no nulls run, ch/sh recovered: False.

Bifolio-clustered 95% bootstrap CIs: T1 whole 51.34-56.10, facing 60.87-66.29; T2 ordinary 57.33-59.79, turn 49.46-56.91; T4 h2 2.015-2.175, SD 1.792-1.933, TTR 0.222-0.359.

Comparator values are the median across K_eff corpora, with the 2.5-97.5 percentile range in brackets (descriptive only, not uncertainty, when K_eff < 20). "Clauses" shows each band clause in order: Y = met, N = not met. A family matches Voynich on a target only if every clause is met (PASS).

### Target 1 - whole-pair floor and facing advantage

| Family | Kind | K_eff | Whole % | Facing % | Gap pp | Clauses (1: W within 3; 2: F within 4; 3: gap >= 10) | T1 |
|---|---|---|---|---|---|---|---|
| **Voynich** | | | 53.82 | 64.14 | 10.32 | | |
| cardan_rugg | generator | 20 | 52.62 [50.87-54.57] | 49.82 [46.35-53.30] | -2.79 | Y N N | FAIL |
| cremma_diplomatic | fixed_natural_text | 5 | 54.57 [52.72-60.01] | 55.46 [50.22-58.93] | 0.89 | Y N N | FAIL |
| cremma_perturbed | fixed_natural_text | 5 | 51.85 [51.61-55.04] | 57.17 [54.33-62.63] | 5.32 | Y N N | FAIL |
| cremma_stripped_az | fixed_natural_text | 5 | 54.54 [53.57-56.85] | 54.59 [51.67-56.65] | 0.06 | Y N N | FAIL |
| faust | fixed_natural_text | 3 | 63.16 [59.56-63.76] | 60.25 [57.43-64.60] | -2.92 | N Y N | FAIL |
| forme_of_cury | fixed_natural_text | 1 | 88.35 [88.35-88.35] | 73.30 [73.30-73.30] | -15.06 | N N N | FAIL |
| kalevala | fixed_natural_text | 6 | 59.29 [56.92-63.24] | 54.85 [53.59-57.64] | -4.44 | N N N | FAIL |
| markov_char2 | generator | 20 | 50.66 [48.85-52.56] | 48.85 [45.35-52.03] | -1.82 | N N N | FAIL |
| markov_char3 | generator | 20 | 50.61 [49.08-53.03] | 68.27 [65.31-71.67] | 17.66 | N N Y | FAIL |
| markov_word2 | generator | 20 | 49.97 [49.81-50.40] | 49.37 [47.00-51.81] | -0.59 | N N N | FAIL |
| naibbe | generator | 20 | 53.94 [51.51-56.20] | 50.85 [47.39-54.16] | -3.08 | Y N N | FAIL |
| slot_grammar_f3 | generator | 20 | 49.87 [49.00-51.19] | 50.40 [47.57-53.02] | 0.53 | N N N | FAIL |
| timm | generator | 20 | 53.26 [51.38-56.31] | 52.52 [51.24-55.68] | -0.74 | Y N N | FAIL |
| viandier | fixed_natural_text | 1 | 84.43 [84.43-84.43] | 62.94 [62.94-62.94] | -21.49 | N Y N | FAIL |

### Target 2 - two-join boundary drop

| Family | K_eff | Ordinary % | Turn % | Drop pp | Clauses (1: O within 3; 2: T within 3; 3: drop >= 6; 4: drop within 3 of Voynich) | T2 |
|---|---|---|---|---|---|---|
| **Voynich** | | 58.62 | 53.15 | 5.48 | | |
| cardan_rugg | 20 | 50.43 [48.84-52.12] | 49.86 [47.44-53.41] | 0.57 | N N N N | FAIL |
| cremma_diplomatic | 5 | 54.53 [51.36-55.14] | 53.89 [51.80-57.31] | 0.64 | N Y N N | FAIL |
| cremma_perturbed | 5 | 54.72 [53.64-57.80] | 54.20 [53.61-58.71] | 0.53 | N Y N N | FAIL |
| cremma_stripped_az | 5 | 52.27 [51.45-53.93] | 51.90 [50.28-58.04] | 0.37 | N Y N N | FAIL |
| faust | 3 | 56.62 [55.65-57.35] | 56.09 [54.77-60.24] | 0.53 | Y Y N N | FAIL |
| forme_of_cury | 1 | 68.49 [68.49-68.49] | 65.42 [65.42-65.42] | 3.07 | N N N Y | FAIL |
| kalevala | 6 | 53.77 [53.09-54.43] | 53.90 [50.83-54.99] | -0.13 | N Y N N | FAIL |
| markov_char2 | 20 | 49.92 [49.10-50.86] | 49.87 [47.84-53.13] | 0.05 | N N N N | FAIL |
| markov_char3 | 20 | 63.46 [62.38-64.42] | 62.98 [59.84-66.15] | 0.49 | N N N N | FAIL |
| markov_word2 | 20 | 50.07 [49.43-51.10] | 50.38 [46.94-53.28] | -0.30 | N Y N N | FAIL |
| naibbe | 20 | 50.49 [49.47-51.52] | 50.51 [48.07-53.09] | -0.02 | N Y N N | FAIL |
| slot_grammar_f3 | 20 | 50.04 [49.07-51.14] | 49.53 [46.57-52.27] | 0.51 | N N N N | FAIL |
| timm | 20 | 52.00 [51.19-52.84] | 51.97 [48.78-55.71] | 0.03 | N Y N N | FAIL |
| viandier | 1 | 61.10 [61.10-61.10] | 61.42 [61.42-61.42] | -0.32 | Y N N N | FAIL |

### Target 4 - low h2 and word-length spread

| Family | K_eff | h2 bits | SD | TTR | V | Clauses (1: h2 within 0.15, and V 20-30 for generators; 2: SD within 0.20; 3: TTR within 25%) | T4 |
|---|---|---|---|---|---|---|---|
| **Voynich** | | 2.126 | 1.865 | 0.411 | 24 | | |
| cardan_rugg | 20 | 3.057 [3.025-3.090] | 1.736 [1.682-1.808] | 0.419 [0.401-0.460] | 23 | N Y Y | FAIL |
| cremma_diplomatic | 5 | 3.359 [3.312-3.411] | 2.433 [2.274-2.478] | 0.520 [0.393-0.585] | 25 | N N N | FAIL |
| cremma_perturbed | 5 | 3.472 [3.412-3.494] | 3.045 [2.469-3.117] | 0.602 [0.469-0.641] | 26 | N N N | FAIL |
| cremma_stripped_az | 5 | 3.296 [3.250-3.340] | 2.367 [2.157-2.452] | 0.489 [0.400-0.498] | 24 | N N Y | FAIL |
| faust | 3 | 2.918 [2.915-2.925] | 2.495 [2.483-2.554] | 0.358 [0.327-0.381] | 26 | N N Y | FAIL |
| forme_of_cury | 1 | 2.663 [2.663-2.663] | 1.760 [1.760-1.760] | 0.152 [0.152-0.152] | 25 | N Y N | FAIL |
| kalevala | 6 | 3.085 [3.066-3.102] | 2.593 [2.499-2.623] | 0.565 [0.545-0.605] | 19 | N N N | FAIL |
| markov_char2 | 20 | 2.279 [2.267-2.297] | 3.774 [3.668-3.863] | 0.490 [0.482-0.503] | 25 | N N Y | FAIL |
| markov_char3 | 20 | 3.602 [3.558-3.641] | 6.442 [6.083-6.750] | 0.574 [0.561-0.587] | 25 | N N N | FAIL |
| markov_word2 | 20 | 2.426 [2.416-2.435] | 1.918 [1.888-1.971] | 0.403 [0.400-0.408] | 25 | N Y Y | FAIL |
| naibbe | 20 | 2.019 [2.003-2.034] | 1.628 [1.607-1.662] | 0.400 [0.389-0.406] | 20 | Y N Y | FAIL |
| slot_grammar_f3 | 20 | 2.296 [2.273-2.316] | 1.870 [1.829-1.898] | 0.455 [0.445-0.464] | 18 | N Y Y | FAIL |
| timm | 20 | 1.873 [1.783-1.928] | 1.650 [1.519-1.948] | 0.256 [0.238-0.275] | 19 | N N N | FAIL |
| viandier | 1 | 2.786 [2.786-2.786] | 2.263 [2.263-2.263] | 0.178 [0.178-0.178] | 23 | N N N | FAIL |

### Verdicts

| Family | T1 | T2 | T3 | T4 | Powered targets passed | Verdict | Cross-arm (primary B vs A) |
|---|---|---|---|---|---|---|---|
| cardan_rugg | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_diplomatic | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_perturbed | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| cremma_stripped_az | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| faust | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| forme_of_cury | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| kalevala | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_char2 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_char3 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| markov_word2 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| naibbe | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| slot_grammar_f3 | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| timm | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |
| viandier | FAIL | FAIL | UNDERPOWERED | FAIL | 0 of 3 | FAIL | CONSISTENT |

## Target 3 - passage network (ch/sh split)

- Voynich: UNDERPOWERED, "closed for now", on all three evaluation arms (largest component: primary B 4, strict holdout 2, Currier A 3; floor 30). No Voynich Target 3 nulls ran. The ch/sh marker was not recovered on any arm (primary selected ad+ee, Currier A ad+ey, strict holdout no clean split); because the arms are underpowered this is logged, not counted as a Target 3 anomaly.
- Comparators: 531 evaluation-arm analyses plus 46 section 5.5 full-pool analyses = 577 comparator Target 3 analyses. **Powered: 0.** All are UNDERPOWERED (closed for now).
- Target 3 nulls: none ran for any comparator. Nulls run only when the observed floor is met; this is inferred from the UNDERPOWERED status, since per-corpus output stores only status, shows_split and selected_digraph.
- Comparators showing a split: none.
- Consequence: Target 3 gives no information for or against any family in Study #2. It is a limit of the design (the evaluation halves are too small for the network), not evidence.

## Which families reproduce the Voynich patterns

None. No family passes Target 1 or Target 2 on any arm, and only Naibbe passes Target 4, and only on the primary arm.

- **Timm:** FAIL on all arms, 0 of 3. Primary: T1 whole 53.36 / facing 53.00 (no facing advantage, gap -0.36 pp); T2 drop 0.66 pp; T4 h2 1.845 and SD 1.638 are fairly close, but TTR 0.250 is well below Voynich 0.347, so T4 fails.
- **Naibbe:** FAIL on all arms. It is the only family to pass any target: T4 on primary Currier B (h2 2.017, SD 1.622, TTR 0.398, V 20). T4 fails on strict holdout and Currier A (SD clause). T1 shows no facing advantage (gap -2.56 pp) and T2 no drop (0.20 pp).
- **Cardan/Rugg:** FAIL on all arms, 0 of 3. Primary: T1 gap -2.99 pp; T2 drop -0.04 pp; T4 fails on h2 (2.828 vs 1.934).
- **Markov models:** all FAIL, 0 of 3. markov_char3 is the only family with a large facing advantage (primary facing 75.11 vs whole 51.78, gap +23.32 pp), but its facing score is 5.52 pp away from Voynich's 69.59 (clause 2 fails), and it shows no T2 drop (-0.15 pp) and fails T4. markov_char2 and markov_word2 sit near 50% on T1 and T2.
- **Slot grammar (F3):** FAIL, 0 of 3; near 50% on T1 and T2, V 18.
- **Natural-language prose** (CREMMA diplomatic, perturbed and stripped; Faust; Forme of Cury; Kalevala; Viandier): all FAIL, 0 of 3 on every arm. None shows the facing advantage: their facing scores are below or near their whole-pair scores on the primary arm (perturbed CREMMA gap +2.31 pp, the others negative, down to -21.77 pp for Viandier). None shows a T2 drop above about 3 pp. Their h2 values (2.66-3.45) are well above Voynich's 1.934. The generators do no better than the prose texts on T1 or T2; both groups fail to reproduce the Voynich patterns.

## Descriptive items (labelled descriptive; never used in any verdict)

### Prereg section 5.5 - zero-shot families on the full 13-bifolio primary Currier B pool

Voynich full primary pool: T1 whole 76.33%, facing 69.99%; T2 ordinary 63.41%, turn 50.17%; T4 h2 1.947, SD 1.802, TTR 0.292, V 21; T3 UNDERPOWERED (closed for now) (largest component 19). Note: on the full pool the Voynich whole-pair score (76.33%) is higher than on the evaluation arm (54.76%), because calibration bifolios are included in the scored text.

| Family | K_eff | T1 whole | T1 facing | T1 gap pp | T1 band | T2 ordinary | T2 turn | T2 drop pp | T2 band | T4 h2 | T4 SD | T4 TTR | T4 V | T4 band |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cremma_diplomatic | 5 | 76.00 [75.51-77.37] | 60.79 [58.72-62.81] | -15.21 | FAIL | 57.64 [55.96-58.58] | 54.51 [51.58-55.57] | 3.13 | FAIL | 3.365 [3.331-3.403] | 2.480 [2.284-2.542] | 0.412 [0.345-0.532] | 26 | FAIL |
| cremma_perturbed | 5 | 74.79 [73.79-76.35] | 63.70 [62.23-65.05] | -11.09 | FAIL | 58.31 [57.97-60.54] | 55.29 [54.21-58.06] | 3.02 | FAIL | 3.460 [3.424-3.502] | 3.044 [2.528-3.138] | 0.512 [0.422-0.597] | 26 | FAIL |
| cremma_stripped_az | 5 | 76.44 [76.33-77.20] | 60.40 [58.71-60.54] | -16.05 | FAIL | 57.11 [56.61-58.04] | 52.93 [50.04-56.00] | 4.17 | FAIL | 3.319 [3.277-3.371] | 2.314 [2.070-2.433] | 0.398 [0.332-0.465] | 24 | FAIL |
| faust | 3 | 81.40 [80.33-82.88] | 62.98 [62.23-63.57] | -18.42 | FAIL | 59.60 [59.47-59.61] | 56.66 [55.11-58.64] | 2.95 | FAIL | 2.930 [2.925-2.958] | 2.491 [2.451-2.503] | 0.283 [0.270-0.310] | 26 | FAIL |
| forme_of_cury | 1 | 93.07 [93.07-93.07] | 75.15 [75.15-75.15] | -17.92 | FAIL | 70.07 [70.07-70.07] | 67.67 [67.67-67.67] | 2.39 | FAIL | 2.660 [2.660-2.660] | 1.772 [1.772-1.772] | 0.109 [0.109-0.109] | 26 | FAIL |
| kalevala | 6 | 79.51 [77.01-81.84] | 56.77 [54.90-58.78] | -22.74 | FAIL | 55.43 [54.73-56.33] | 53.53 [52.89-56.19] | 1.90 | FAIL | 3.087 [3.079-3.103] | 2.608 [2.537-2.649] | 0.484 [0.441-0.531] | 19 | FAIL |
| naibbe | 20 | 75.42 [74.54-76.62] | 53.80 [51.14-55.35] | -21.63 | FAIL | 52.52 [52.07-53.19] | 50.74 [47.21-52.07] | 1.78 | FAIL | 2.020 [2.008-2.032] | 1.624 [1.607-1.651] | 0.312 [0.306-0.316] | 20 | PASS |
| viandier | 1 | 93.04 [93.04-93.04] | 67.60 [67.60-67.60] | -25.44 | FAIL | 63.60 [63.60-63.60] | 60.37 [60.37-60.37] | 3.22 | FAIL | 2.797 [2.797-2.797] | 2.245 [2.245-2.245] | 0.131 [0.131-0.131] | 23 | FAIL |

Descriptively, Naibbe again meets the T4 band on the full pool; no section 5.5 family meets the T1 or T2 band.

### Phase A sensitivity readings (report-only, no Target 3 nulls)

| Reading | Arm | T1 whole | T1 facing | T2 ordinary | T2 turn | T4 h2 | T4 SD | T4 TTR | V | T3 largest component | T3 status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ZL | currierB_primary | 54.76 | 69.59 | 62.13 | 51.11 | 1.934 | 1.812 | 0.347 | 21 | 4 | UNDERPOWERED (closed for now) |
| ZL (comma as space) | currierB_primary | 56.74 | 70.31 | 63.66 | 51.10 | 1.910 | 1.777 | 0.301 | 21 | 8 | UNDERPOWERED (closed for now) |
| ZL | currierB_strict_holdout | 51.86 | 64.77 | 61.14 | 48.78 | 2.045 | 1.835 | 0.454 | 21 | 2 | UNDERPOWERED (closed for now) |
| ZL (comma as space) | currierB_strict_holdout | 53.21 | 66.82 | 62.83 | 50.16 | 2.028 | 1.788 | 0.406 | 21 | 2 | UNDERPOWERED (closed for now) |
| ZL | currierA_secondary | 53.82 | 64.14 | 58.62 | 53.15 | 2.126 | 1.865 | 0.411 | 24 | 3 | UNDERPOWERED (closed for now) |
| ZL (comma as space) | currierA_secondary | 54.45 | 65.10 | 59.71 | 53.54 | 2.104 | 1.813 | 0.354 | 24 | 5 | UNDERPOWERED (closed for now) |
| IT2a | currierB_primary | 56.41 | 70.13 | 62.99 | 50.84 | 1.927 | 1.690 | 0.309 | 20 | 10 | UNDERPOWERED (closed for now) |
| IT2a | currierB_strict_holdout | 53.32 | 66.51 | 62.17 | 50.36 | 2.048 | 1.740 | 0.417 | 20 | 3 | UNDERPOWERED (closed for now) |
| IT2a | currierA_secondary | 53.06 | 64.98 | 59.11 | 53.30 | 2.099 | 1.744 | 0.362 | 21 | 3 | UNDERPOWERED (closed for now) |
| RF1b_expanded | currierB_primary | 55.34 | 70.48 | 63.20 | 50.25 | 2.032 | 1.763 | 0.350 | 21 | 7 | UNDERPOWERED (closed for now) |
| RF1b_expanded | currierB_strict_holdout | 52.37 | 64.82 | 61.81 | 50.02 | 2.136 | 1.799 | 0.458 | 21 | 2 | UNDERPOWERED (closed for now) |
| RF1b_expanded | currierA_secondary | 53.28 | 64.62 | 58.70 | 53.66 | 2.167 | 1.829 | 0.401 | 24 | 4 | UNDERPOWERED (closed for now) |
| RF1b_reduced | currierB_primary | 55.77 | 70.59 | 63.22 | 50.55 | 1.924 | 1.763 | 0.312 | 21 | 7 | UNDERPOWERED (closed for now) |
| RF1b_reduced | currierB_strict_holdout | 52.97 | 65.45 | 62.24 | 50.52 | 2.040 | 1.799 | 0.419 | 21 | 2 | UNDERPOWERED (closed for now) |
| RF1b_reduced | currierA_secondary | 53.87 | 64.77 | 59.11 | 53.64 | 2.121 | 1.830 | 0.384 | 24 | 4 | UNDERPOWERED (closed for now) |
| RF1b_STA1 | currierB_primary | 54.84 | 67.93 | 63.86 | 50.22 | 2.342 | 1.425 | 0.358 | 65 | 40 | UNDERPOWERED (closed for now) |
| RF1b_STA1 | currierB_strict_holdout | 52.95 | 64.39 | 62.21 | 52.45 | 2.465 | 1.458 | 0.462 | 61 | 6 | UNDERPOWERED (closed for now) |
| RF1b_STA1 | currierA_secondary | 52.14 | 64.00 | 59.34 | 53.21 | 2.554 | 1.444 | 0.407 | 95 | 21 | UNDERPOWERED (closed for now) |

The T1 and T2 patterns hold in every sensitivity reading. RF1b_STA1 is in the STA encoding (V 61-95), so its character-level T4 values are not comparable with the EVA bands. On RF1b_STA1 primary the largest component reaches 40, but the smaller piece is 1, below the floor of 10, so it is still UNDERPOWERED.

## Disclosures carried forward

- Recovered rule (addendum v4, Kim-approved 24 December 2026, 22:42 Oslo): recovered iff ch+sh, ch or sh is among the classes tied at the selected split. The lexicographic tie-break selects the reported label; on PN04 ch+sh ties hd+he. On the Study #2 Voynich arms ch/sh was not recovered.
- Amendment 4 (two-digraph class marker search) is a post-review change to a frozen rule, approved before any Study #2 arm was scored.
- p-value cut p <= 0.005 for both null types, locked; Monte Carlo SE near the cut about 0.0016; no borderline band. No Target 3 p-value was computed in Study #2 because every arm and comparator was underpowered.
- ZL is primary; sensitivity readings, comma sensitivity and sensitivity strata are report-only and cannot rescue a ZL failure.
- K_eff < 20 for the fixed prose families (disjoint chunks): primary K_eff cremma_diplomatic 5, cremma_perturbed 5, cremma_stripped_az 5, faust 3, forme_of_cury 1, kalevala 6, viandier 1. Their percentile ranges are descriptive only.
- Fixed natural texts: the Target 4 alphabet-size clause V in [20, 30] is not applied (Kim-approved amendment 2).
- Section 5.5 full-pool figures are descriptive; calibration bifolios appear in both training and scored text.
- Targets 1-2 transition tables were trained on the calibration arm (changed from the published leave-one-sheet-out training).

## Unexpected or notable

- Every one of the 577 comparator Target 3 analyses was underpowered, so Phase B took about 1.5 h instead of the possible weeks.
- The Voynich full-pool descriptive whole-pair score is 76.33%, far above the 54.76% on the evaluation arm.
- On Currier A the Voynich T2 drop is 5.48 pp, below the 6 pp minimum that clause 3 of the Target 2 band requires of comparators; a comparator matching Currier A exactly would still fail Target 2 there. This did not affect any verdict, since no family came near.
- orchestrator.log is empty (0 bytes); the chunk log is chunks_status.log.

Files: combined_verdict.json (combined results, tables, verdict), SHA256SUMS_run (hashes of this run folder).
