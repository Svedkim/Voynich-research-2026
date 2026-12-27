# r358 · Why three sheets lost

**In normalized ZL, C gained over B on observed letters inside words on all 15 sheets. On three sheets it nevertheless assigned worse probabilities to *which* letter came next once continuation was given.** This distinction changes what the scores tell us about local spelling.

## Three parts of the same score

Positive gain means a smaller log loss for C than for B. For observed event x, gain in bits is log₂[C(x)/B(x)] using the original safeguarded 27-symbol probabilities. Keep each model’s original history and distribution fixed.

| Observation | Contributions to its gain |
|---|---|
| First character of a word | Full log ratio for the observed letter. |
| Internal space following a letter | Full log ratio for space, counted in the binary decision. |
| Further letter x | Let q be the probability of continuing with a letter, 1 − P(space). The binary decision contributes log₂(qC/qB). Conditional identity adds log₂[(C(x)/qC)/(B(x)/qB)]. |

The two terms for a further letter add back to its original log ratio. A model can increase the **total mass** assigned to letters while reducing the share given to the right letter. A line ending is outside this scored space decision.

For each physical bifolio, divide each component sum by **all** its scored events, including internal spaces. Average the 15 rates equally. The gains below are bits per scored character. Totals use unrounded values. These are partitions of the same predictions, with no separate component intervals or top-choice accuracy estimates.

| Representation and comparison | Onset | Space or letter | Letter given continuation | Total |
|---|---:|---:|---:|---:|
| Normalized ZL · C over B | +0.003516 | −0.000321 | +0.010947 | +0.014141 |
| Normalized ZL · C-minus over B | +0.003898 | −0.000527 | +0.010223 | +0.013594 |
| Normalized ZL · C over C-minus | −0.000383 | +0.000206 | +0.000724 | +0.000548 |
| Clean raw ZL · C over B | +0.002523 | +0.000070 | +0.010337 | +0.012930 |
| Matched IT · C over B | +0.003757 | −0.000163 | +0.010465 | +0.014059 |

The primary 72,026 events comprise 11,449 onsets (1,337 line-initial and 10,112 following spaces), 10,112 spaces and 50,465 further letters. For C over B, the binary score combines −0.002284 at spaces with +0.001962 at actual letters. Scoring the observed interior letters without conditioning includes this last term, giving +0.012909. Conditional identity alone is +0.010947 on the additive scale, or +0.015894 per interior letter using each sheet’s interior-letter count instead.

## The five sheets in the original account

Normalized ZL, C over B. The middle four columns give **total bits** per sheet. Net bpc divides the total by that sheet’s event count.

| Bifolio · folios | Events | Onset | Binary | Identity | Total | Net bpc |
|---|---:|---:|---:|---:|---:|---:|
| M-5 · f79/f80 | 8,948 | −5.77 | −11.43 | −32.05 | −49.25 | −0.005504 |
| T-1 · f103/f116r | 8,884 | −13.28 | +16.10 | −60.33 | −57.51 | −0.006473 |
| T-3 · f105/f114 | 9,949 | −21.93 | −12.78 | −6.29 | −41.00 | −0.004121 |
| M-2 · f76/f83 | 9,188 | −15.10 | −7.86 | +130.58 | +107.61 | +0.011712 |
| T-6 · f108/f111 | 13,736 | −0.09 | −29.90 | +169.41 | +139.42 | +0.010150 |

For example, T-1 gained 78.51 bits on continuing at actual letters. Its conditional identity loss of 60.33 bits still left a gain of 18.18 bits on the realized interior letters. Even after the 62.41-bit loss at spaces, its binary decision improved. On T-3 the largest loss came from onsets. M-5 itself included a gain on f80v (+12.26 bits) alongside three losing pages. The three negative sheets jointly account for 27,781/72,026 events and −147.76 bits, helping explain why weighting every character equally gives less gain.

## Existing halves and alternate readings

The forensic study split each uninterrupted run of admitted page text at half its event count, with any odd extra event in the second half. It then pooled the corresponding halves within a sheet. These are retrospective summaries. Neither a halfway transition nor a change of writer was tested. Each cell gives C over B in bpc, followed by the number of scored events.

| Sheet | ZL first halves | ZL second halves | Matched IT, whole | Clean raw ZL, whole |
|---|---:|---:|---:|---:|
| M-5 | +0.00776 (4,472) | −0.01875 (4,476) | −0.00193 (9,034) | +0.01161 (4,140) |
| T-1 | +0.00301 (4,441) | −0.01595 (4,443) | −0.00210 (8,574) | +0.00943 (3,319) |
| T-3 | +0.00097 (4,974) | −0.00921 (4,975) | −0.00352 (10,016) | +0.01099 (4,050) |
| M-2 | +0.01991 (4,589) | +0.00353 (4,599) | +0.01252 (9,176) | +0.01298 (4,423) |
| T-6 | +0.00746 (6,867) | +0.01284 (6,869) | +0.00873 (13,806) | +0.02023 (5,732) |

- **Sensitivity.** Conditional identity and net gain had the same sign on all 15 normalized ZL sheets. On IT, T-3 lost overall despite a small positive identity contribution (+0.237 bits). The same three net losses recur on IT, with gains in the first halves and losses in the second. All three gain in both halves on clean raw ZL. Its restricted 594/1,337 loci, distinct fitting support and 266 within-page resets versus ten in normalized ZL prevent attributing the reversal to transcription alone.
- **Classification.** The longest sheet, T-6, gained in both primary halves despite strong profile concentration. It shares Currier B, hand 3 and Stars with T-1 and T-3. The earlier Q20 grouping reported for RF also put T-1 with T-6 and placed T-3 separately. Those classifications cannot determine the sign, even though they may predict aspects of spelling. Earlier work had already tentatively distinguished the central biological sheet M-5.

## The limit on historical explanations

A sheet selected for its loss cannot validate a regime defined by that loss. The regime question remains **inconclusive**. Existing labels, support and differing local mixtures remain viable explanations. Evidence for a new regime would require a definition fixed independently of those outcomes and comparable physical material beyond the exposed pages.

NOV26-R222 concerned a different missing comparison. It proposed holding B and the scored suffix fixed while supplying C-minus continuation weights from the same page or a matched partner. It required reciprocal pairs on distinct bifolios in eight independent quire blocks, each with 32-word prefixes and suffixes, physically disjoint from all 204 exposed pages and their copies. No eligible sample was identified. No pairs ran, and retranscribing the same ink cannot furnish the required material. Even successful own-page transfer would leave vocabulary and composition as alternatives.

## Source trail

NOV26-R217–222 and R225, the 19 November frozen forensic report §§3–6, Independent Objections and Reproducibility Notes. In the forensic ZIP, see `scripts/probability_accounting.py`, `scripts/loss_forensics.py`, `sources/claim_comparison.md` and the tables `probability_parts_summary.csv`, `probability_parts_by_bifolio.csv`, `bifolios.csv`, `positions.csv`, `stretch_halves.csv`, `pages.csv` and `page_masks.csv`. The original audit checked 521,685 realized log probabilities within 8.9 × 10⁻¹⁶ bits and separately summed 26 letter probabilities to check 60 primary component totals within 1.09 × 10⁻¹² bits (`probability_parts_checks.json` and `conditional_accounting_check.json`). These checks validate arithmetic on shared evidence.

[All 45 sheet records](loss.csv) combine the existing C over B tables. Binary bits already include actual-space and continuation-at-letter bits. [Retrospective check](check_loss.py) reproduces the join and totals from archived tables only. No forecasts, splits or intervals were generated.
