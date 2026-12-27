# r364 · Earlier lines and biological openings

**The overall ordering agrees across the two implementations. The biological opening result changes sign on the same characters.** This remains inconclusive for a general benefit in that section.

Throughout, **Δ = cross-line loss − within-line loss**, in bits per scored character. Positive Δ favors within-line prediction. The original Stage 3 gain used the reverse sign. We negate that gain and reverse its interval endpoints. Contrasts use saved precision, so rounded columns can differ by 0.0001.

## Shared material

The frozen Stage 2B v0.1 ZL3b character view (IVTFF 2.0 Eva−, 13 May 2025) reads basic EVA characters separately and keeps apparent spaces. Uncertain spans, alternative readings, drawings and editorial interruptions reset context. Stage 2B added a generic observed line marker at 2,452 eligible joins across partitions. A join required adjacent, consecutively numbered, normally left-justified prose lines, a clear transition within one open paragraph on the same logical page and a “below” locator. The stream excludes uncertain continuations and joins after drawing interruptions. These choices encode editorial continuity.

The split kept the 19 November predictor’s 50 physical sheets in their existing roles and added K-1 and L-1 to training. The resulting 27 training, ten development and 15 evaluation sheets give 60 page or panel records and 1,439 source loci on evaluation, 102 more loci than the earlier predictor. No evaluation foldout. The evaluation sheets were withheld for model development and already exposed to the wider programme.

## Official Stage 3 · 20 November

The decoder uses two pre-normalized blocks, width 64, four heads, feed-forward width 128, tied lexical output weights and 68,928 parameters. Sinusoidal positions reset at crop start and at each marker. Each fit used a causal window of up to 160 positions, including markers. The control could see an observed line marker and current-line prefix. Both layers blocked attention to earlier lines even at the marker. The other arm could attend across eligible joins. Line-relative positions, initial weights, source windows, target identities, order and budget were paired by seed. The models received no Currier, hand, section or grammar labels.

Training used AdamW and 106,189 known targets per epoch for 12 epochs per arm per seed, including known new starts. Three seed pairs made 14,104 updates in total. Equal-sheet mean development loss on 37,772 common targets, averaged over all fits, selected epoch 11 for all six without refitting. The 26 output classes came from training. Of 70,232 evaluation rows eight had unseen labels and were masked. Of 70,224 scored targets, 69,380 were already eligible in Stage 2 and 844 were newly eligible first characters after joins. Line markers are input only. They occupy positions without counting as transcription units.

| Saved population | Targets | Sheets | Within | Cross | Δ and 95% interval |
|---|---:|---:|---:|---:|---:|
| Primary matched | 69,380 | 15 | 1.8000 | 1.8383 | +0.0383 [+0.0283, +0.0479] |
| Earlier-line text visible | 30,462 | 15 | 1.6910 | 1.7763 | +0.0852 [+0.0652, +0.1035] |
| At least 128 preceding transcription units | 4,628 | 12 | 1.6521 | 1.7918 | +0.1397 [+0.0947, +0.1765] |
| No earlier-line text visible | 38,918 | 15 | 1.8880 | 1.8936 | +0.0056 [+0.0018, +0.0089] |
| New starts, separate | 844 | 15 | 3.0955 | 3.1161 | +0.0205 [−0.0338, +0.0665] |

The protocol required a positive lower 95% limit for a cross-line gain in its original sign convention. In Stage 3, 0.020 was descriptive only. Retain within-line as the stronger reference.

Official estimates average paired losses and give each contributing bifolio equal weight. The original 10,000 bootstrap draws kept characters and paired seeds together within sheets. The descriptive subsets overlap. Including new starts gives 31,306 earlier-line-visible and 4,696 long-history targets in the preparation record. All 15 sheets favored the within-line model on the primary comparison after seed averaging, as did all three seeds overall (1729, 3253, 7817). The paired Δ values were +0.0391, +0.0372 and +0.0385. Top-choice accuracy was 57.18% within versus 56.37% cross. The smaller difference without visible earlier text shows that separately trained weights matter even for identical visible inputs. This comparison cannot isolate an individual earlier character’s influence.

The matched train-only n-grams used up to four preceding symbols. Within-line scored 1.9430 and cross-line 1.9471. Neural improvements over their respective controls were +0.1429 [0.1213, 0.1663] and +0.1088 [0.0842, 0.1341]. The separate positional summary attributes 82% of the reported improvement to interior letters (49,379/69,380 targets), 13.1% to initial letters and 4.9% to spaces. Those are summary-only shares in the reconciliation. This is a different comparison from the frozen B/C decomposition.

## Grokbot Step 1 · 20–21 November

The PyTorch decoder shared the dimensions, tied output, input vocabulary and 160-position context. It used sinusoidal positions across the prefix. Grok’s within mode closed joins, removing markers and first-character opportunities. Official Stage 3 kept markers and matched targets in both arms. Grok’s within and continuity training counts were 105,107 and 106,189, and development counts were 37,772 and 38,298. Adam, batch 32, up to 20 epochs and development patience four produced separate selected epochs 14/18/19 within and 19/15/18 cross for seeds 0/1/2. A reporting crash on the empty within-mode ≥128 bin was handled by reusing scores and completing the planned evaluation from saved checkpoints.

Grok’s development-selected interpolated 4-gram (α 0.01, μ 0.8) scored 1.8260 against continuity 1.7878 on 70,224 known targets. The order-shuffled training control scored 3.8320. On the **69,380 shared targets** the 4-gram scored 1.8103. This differs from Stage 3’s fixed interpolation and context budget. The long-context comparison to a 4-gram has no Grok within-mode equivalent at that context length.

**Retrospective code trace.** Grok already rejected the hide-previous-line control as a measure of context value. Its 3.95–4.23 bits include another confound. For a right-padded prefix of length L, hiding k leading positions leaves the final real token at index L−1. The readout uses the remaining mask count minus one, L−k−1, potentially inside padding. The original code is in `src/step1.py` lines 117–134, 166 and 183 and `src/model.py` lines 99–100. This does not quantify the distortion. The main trained comparison does not use this ablation.

## Character-weighted comparisons

| Implementation and shared targets | Characters / lines | Within | Cross | Δ | Original 95% interval for Δ |
|---|---:|---:|---:|---:|---|
| Grok · all | 69,380 / 1,399 | 1.7581 | 1.7728 | +0.0147 | [+0.0112, +0.0182] by line |
| Official · all | 69,380 / 1,399 | 1.7325 | 1.7752 | +0.0427 | [+0.0345, +0.0502] by sheet |
| Grok · biological | 17,644 / 361 | 1.6417 | 1.6538 | +0.0121 | [+0.0049, +0.0192] by line |
| Official · biological | 17,644 / 361 | 1.613389 | 1.669579 | +0.056189 | None reported |
| Grok · biological positions 2–4 | 708 / 243 | 1.7173 | 1.6606 | **−0.0567** | [−0.1083, −0.0022] by line |
| Official · biological positions 2–4 | 708 / 243 | 1.581978 | 1.608713 | **+0.026735** | None reported |

The 21 November section follow-up resampled lines 10,000 times. It examined multiple cuts and sections retrospectively. Its interval does not account for selection or establish generalization across physical sheets. Grok’s 4-gram scored 1.6629 on the 708 targets. The apparent advantage over within-line did little to separate continuity from that baseline.

The 1 December review fixed the published subgroup after seeing Grok’s result and before inspecting those official losses. Membership requires a known common target with visible preceding-line writing in the continuity prefix, first run, zero-based unit index 1–3. A short run can contribute fewer than three. The absolute first character is excluded. Reconstructing the Grok eligibility logic on Stage 2B matched all 708 official identities by locus, run and unit. Official averages use the three paired losses per character.

- M-2 contributed 306 characters on 106 lines, Δ +0.016200. M-5 contributed 402 on 137 lines, Δ +0.034754.
- Pooling both sheets gives Δ +0.02160, +0.01690 and +0.04170 across official seeds. One sheet-by-seed cell slightly favored cross-line (M-2, 3253). Grok reported all three seeds favoring cross-line on the pooled subgroup.
- The Grok subgroup mean comes from its report. Per-character Grok losses were unavailable. Matching IDs cannot reconstruct paired differences between implementations, their uncertainty or the reason for disagreement.

The implementation, training targets, optimization and position treatment vary together. The result limits the claimed transfer of the opening effect. Neither a general context advantage nor an information-free preceding line follows. Independent physical material and complete matched forecasts remain missing.

## Sources

- Stage 2 and 2B decision reports in the Senior late-November/December source snapshots. Stage 3 decision report and training ZIP, especially `frozen/protocol.json`, `evaluation/comparisons.csv` and `evaluation/predictions.tsv.gz`.
- Grok Step 1 report §§1–5, 8, section split report of 21 November and reproducibility ZIP, especially `results/eval_report.json`, `runs/*_config.json` and `src/`.
- Final Review p. 3 and evidence ZIP, `analyses/neural_early_check/` design, results, identity verification and original scripts. [check_neural.py](check_neural.py) aggregates saved official losses including the character-weighted arm means above, checks archived membership digests and reads published Grok seed means. No model execution or new intervals.
