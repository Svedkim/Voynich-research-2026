# Step 4D · Eleven ways of filling the same layout

**Zero of the eleven implementations matched the eight signatures together.** Each received the actual page identities, line order and line lengths, paragraph boundaries and RZ labels. The 3,986 strict ordinary ZL 3b lines on 204 pages therefore had 32,052 token positions by design. The 30 draws per implementation describe conditional simulation variability on one manuscript. They supply no estimate of how often a historical writer used that procedure.

## Original family decisions

**M** = match (scaled error ≤ 1), **P** = partial (> 1 through 2), **F** = failure (> 2). The family statistic uses the largest scaled discrepancy among its components. The last column separately counts individual metrics whose observed value lay inside the original 2.5th–97.5th percentile simulation range. These two criteria can disagree. Rank preserves the original statistical ordering only.

| Implementation | Rank | Vocabulary | Grammar | Position | A/B | Edge MI | Local | Repeat barrier | Phrases | In range / 16 |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|
| 1 · Global bag | 11 | F | M | F | F | F | F | F | F | 3 |
| 2 · Page bag | 6 | F | M | F | M | F | F | F | F | 4 |
| 3 · RZ and position | 3 | F | M | M | M | F | F | P | F | 5 |
| 4 · Token bigram | 5 | F | M | F | M | F | F | F | F | 3 |
| 5 · Independent slots | 8 | F | F | F | M | F | F | P | F | 1 |
| 6 · Dependent slots | 7 | P | F | P | P | F | F | M | F | 3 |
| 7 · Plain copy/modify | 9 | F | M | F | F | F | P | F | F | 5 |
| 8 · Hierarchical local | 4 | F | M | F | M | F | M | F | F | 5 |
| 9 · Pitman–Yor slots | 10 | M | F | F | F | F | F | F | F | 4 |
| 10 · Boundary kernel | 2 | F | M | M | M | M | F | P | F | 7 |
| 11 · Kernel and weak bigram | 1 | F | M | M | M | M | F | P | P | 6 |

**The decisive incompatibility is visible without the grammar column.** Model 9 alone matched vocabulary productivity, but its local family failed. Model 6 was partial on vocabulary and failed locally. The other nine failed vocabulary, including model 8, the only local match. Every row therefore has an actual failure on at least one of those two families. This preserves the November finding even if one disputes the historical grammar definition. No new tournament or revised ranking is needed.

## Supplied information and generated behavior

The draws used the same text for estimating frequencies and evaluating resemblance. Drawing coordinates and interruption flags did not govern token choice. **Cell** here means RZ group crossed with one of seven positions. These distinguish ordinary and paragraph beginnings, ordinary and paragraph endings, middle tokens, single-token lines and single-token paragraphs. A position-conditioned model knows the end in advance. The scores compare output at those given locations.

| Implementation | How the code used the manuscript | What still had to emerge and how it fared |
|---|---|---|
| 1 | Sample observed whole tokens independently with replacement by corpus frequency. | Form is inherited. Frequencies hold in expectation, yet resampling yields 180.56 types per 1,000 tokens against 251.03. The bag generates no adequate order or position profile. |
| 2 | Same construction within each observed page. | Page composition transmits A/B separation. Within-page order and position must emerge. The local and positional comparisons both fail. |
| 3 | Draw a whole token by its frequency in the given cell. | Positions and A/B are directly informed. The opening gallows rate reaches 0.8547 against 0.8557. Local resemblance and boundary dependence still fail. |
| 4 | Given a previous token with ≥2 outgoing observations in its RZ group, draw from its fitted successors with probability 0.72. Otherwise sample model 3. Memory crosses lines and restarts at paragraph starts. | Even with adjacent word information, final-to-initial unit mutual information (MI) reaches only 0.06525 bits against 0.17341. Repeated trigram density rises to 95.04 against 39.44, and mean repeated four-token types to 6.2 against one. |
| 5 | Draw each of twelve slots independently using cell-specific value and empty frequencies, adding 0.5 per category. | Complete spelling frequencies must emerge. All archived tokens satisfy the exact slots against 77.17% observed. Vocabulary expands to 418.82 types per 1,000. |
| 6 | Use model 5 for slot one, then condition each slot on the preceding value, including empty, with 0.3 added per option. | Adjacent-slot dependence is fitted. The resulting repeat barrier matches, but all tokens again satisfy the slots and the hapax share reaches only 0.5832 against 0.7194. |
| 7 | Use a global bag unless a source is selected from the current, preceding or recent lines. Respective threshold increments are 0.08, 0.03 and 0.02. Page boundaries clear memory, paragraph starts do not. | Copying is favored by design. The preceding-line advantage averages 0.03951 against 0.03677. The within/across paragraph ratio is only 1.297 against 1.953. |
| 8 | Use the same copy mechanism with increments 0.065, 0.045 and 0.012 and impose a paragraph reset. Otherwise use page × position with probability 0.65 when ≥8 examples exist. After that gate, use a page draw with probability 0.45, else model 3. | Locality and the reset are explicit inputs. Their numerical family matches, while position fails despite the conditioning. Boundary MI averages 0.01373 and type density 177.30. |
| 9 | With n generated tokens and K seen types, innovate with probability (74 + 0.72 K)/(74 + n). Seek an unseen spelling from model 6 then model 5. Otherwise reuse from the global generated history with discount 0.72. | The innovation schedule constrains growth. All three vocabulary targets fall in range. Type density averages 249.63. Exact slots reach 100%, and neither locality nor boundary MI matches. |
| 10 | For a supported within-line previous final unit, request the next initial unit using empirical RZ transitions on a 0.98 gate. Draw the token from that cell with that initial. Revert to model 3 if unavailable. | The directly fitted boundary comparison matches (0.17237 bits). Longer recurrence need not follow. Mean repeated trigram density is only 8.82. |
| 11 | Apply model 4's whole-token transition on a 0.24 gate when eligible, otherwise model 10. The bigram may cross a line. The edge kernel cannot. | A/B, position, form and edge MI match. Repeated trigram density reaches 12.33. Both vocabulary and local behavior fail. Its first rank confers no joint pass. |

**Implementation details that limit attribution**

- Models 5 and 6 fit only uniquely parsed occurrences. For cells with fewer than 20 such vectors the program appends the full pooled vectors. It tries up to 20 draws for a nonempty spelling before an empirical fallback. Model 9 allows 80 attempts each for dependent and independent innovation, then a mixed slot or observed-token fallback. Its global reuse step samples generated occurrences and accepts with probability max(0.02, 1 − 0.72/count), up to 30 tries before a first-type fallback.
- Models 7 and 8 use one random number and ordered availability checks. The increments are exact branch probabilities only when all sources are available. Choose uniformly among existing positions on the current line, the preceding line, or the last 40 tokens of completed lines as appropriate. If selected, copy exactly on a 0.26 gate, otherwise draw an observed one-unit edit neighbor weighted by the square root of corpus frequency. No neighbor means exact copy. Neither implementation generates arbitrary new spellings by mutation.
- The metric table assigns the same six **calibrated** labels (grammar, position, A/B) and ten **emergent** labels across all models. These are the publisher's categories. The global bag never consults position, while the kernel explicitly consults the very transitions underlying its nominally emergent MI score. The table alone cannot certify independence. No evaluation material was set aside for estimating these frequencies. The timing of choice of individual constants relative to target inspection is undocumented. The source branch `full_hierarchical` is outside the eleven.

## Target definitions and original tolerances

Errors compare the simulated mean with the manuscript target, except for the five-token upper quantile. Percentages below denote relative errors. Absolute tolerances apply on the original scale.

| Family | Manuscript observations | Tolerance |
|---|---|---|
| Vocabulary | 8,046 types, or 251.030 per 1,000 tokens. Singleton fraction of types 0.71936. Empirical entropy 10.61483 bits. | 10%, 10%, 5% |
| Grammar | Historical three-layer predicate 0.96908. Any exact twelve-slot parse 0.77168. Both count token occurrences. | Absolute 0.02 and 0.03 |
| Position | First vs middle and last vs middle token Jensen–Shannon divergence 0.55339 and 0.49966 bits. Singletons count as first. Paragraph-initial p/f/k/t unit rate 0.85573 across 707 starts. | 15%, 15%, absolute 0.08 |
| A/B | Token distribution divergence 0.53638 bits for RZ A vs B. | 15% |
| Edge MI | 0.17341 bits over 28,066 within-line pairs, previous final to next initial greedy EVA unit. | 20% |
| Local | Mean advantage 0.03677 over older controls on 3,254 targets. Within/across paragraph mean coverage ratio 0.25248/0.12930 = 1.95271 using unrounded values. | Absolute 0.01 and relative 20% |
| Repeat barrier | Rate ratio 5.59228 from 249/28,066 within lines vs 6/3,782 across retained lines on the same page. For zero cross-counts the simulator substitutes 0.5 in the numerator of the cross rate. | 30% |
| Phrases | Distinct types occurring at least twice in within-line windows. Trigrams 39.44364 per 10,000 windows, four-token types one, five-token types zero. | 35%, absolute 1.5, then max(0, five-token 97.5th percentile − 1) |

The local score counts the fraction of target tokens with an exact or one-edit counterpart in a source line. Greedy EVA treats `cth ckh cph cfh ch sh` as composite units. Compare the preceding line to the mean over older lines on the same page within one token of its length. The separate ratio uses all adjacent retained lines, 3,279 within and 503 across paragraphs. The name “reset” refers to this contrast. An internal state change was never observed. The tournament's repeat denominator includes those 503 transitions, unlike the same-paragraph Step 4A comparison.

**Example of two legitimate classifications.** Model 8's previous-line advantage averages 0.04260. The manuscript value lies below its empirical interval [0.03814, 0.04704]. The absolute discrepancy still falls below 0.01 and its paragraph ratio of 1.9258 meets the 20% rule. The family therefore matches. Its success cannot identify the operation that generated the manuscript.

## What changed in November

1. **Historical score recovery.** The November audit recovered the 22 observed quantities and the published summaries from 330 saved vectors. The family ranking follows the published summary, which differs from the executable's preliminary ordering by emergent passes and penalties. The published ordering is reproduced by descending matches, descending partials and ascending mean family error. A manifest discrepancy involved the output compendium's added integrity block. The standalone dossier agrees with the embedded results.
2. **Historical stream limit.** Seed 20260714 reproduced 270 vectors exactly in the audit. Models 7 and 8 depended on unstored neighbor order from sets. In the replay, model 8's individual four-token interval changed from miss to pass. The 88 family decisions and 11 ranks survived. Keep the original saved scores for both models. Exact historical generated text cannot be inferred from them.
3. **Separate grammar correction.** The historical predicate permits dips between tied peaks. Literal unimodality accepts 30,478 instead of 31,061 occurrences. In November's paired comparison within its replay, the change affected zero of 88 statuses, zero of 176 interval decisions and no ranks. Exact corrected values for the two unrecovered historical streams remain unavailable. The vocabulary and local failures do not depend on the grammar calculation.

[All 176 original metric comparisons](comparisons.csv) include the observed values, simulation means, sample deviations, ranges, individual decisions and associated family errors. [Retrospective extraction](check_tournament.py) joins the three saved CSVs by model and metric. It does not recalculate the November audit. See the Step 4D v0.9 dossier, the archived producer lines 90–182, 191–429 and 437–469, NOV26-R113–115 and R121–124, and the November reproduction ZIP under `audit/package/tournament/`, especially `README.md`, `INPUTS_AND_EXCLUSIONS.md`, `independent_families.csv` and `tournament_checks.json`.
