# Paragraph interiors · Does the change survive the opening line?

**Voynich v8.8.50 · Scientific reassessment, Priority 1 · 14 December 2026** · [Five-page report](Priority_1_Paragraph_Interiors.pdf) · [Frozen design](DESIGN.md) · [Eligible roster](eligible.csv) · [Comparison data](comparisons.csv)

> We cannot tell from this comparison. Two boundaries match the row roles and usable lengths. On that small sample the score usually misses a substantial planted change. On longer paragraphs a recurring rule for second and penultimate rows can produce the same scores as a lasting change of repertoire.

**Decision.** Stop before scoring manuscript spellings. The two Joint Leads reviewed the native rows and the statistical comparison. An independent critic checked the central counterexample. We fixed the design in commit efa83bea before generating the calibration results. No manuscript similarity, estimate, interval or significance test was produced.

### Why the question matters

Earlier work found less resemblance on both sides of a paragraph’s first line. A distinctive opening inserted into an otherwise continuous passage could do that. So could a genuine change of material. We asked whether a difference remains after leaving the old last and new first rows entirely out of the score.

| Pair | Earlier row | Later row | Distance |
|---|---|---|---|
| AB · old paragraph | A · old n−4 | B · old n−1 | 3 steps |
| BC · across break | B · old n−1 | C · new 2 | 3 steps |
| CD · new paragraph | C · new 2 | D · new 5 | 3 steps |

Here n is the old paragraph’s length. For each pair, divide the number of identical spellings by all possible pairs of eligible interior groups, counting occurrences. Take **(AB + CD)/2 − BC** once per break. Average breaks within folded sheets, then weight sheets equally. A positive difference means more sharing within paragraphs.

**What we learned.** The two omitted rows cannot directly contribute a match. The next question is whether their neighbors also have special roles. In this material, the proposed score cannot reliably separate that possibility from a change lasting through the passage. Existing paragraph and proximity findings stand. The manuscript could still show either pattern.

*Evidence • [Accepted priorities](../2026-12-14_v8.8.50/ACCEPTED_PRIORITIES.md) · [Section 17](../2026-12-14_v8.8.50/README.md#17-does-a-change-survive-the-opening-line) · [Earlier paragraph results](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/mu_gm.md) · [Frozen design](DESIGN.md) · [Decision](decision.json)*

## Which boundaries can answer the question?

> All 44 central breaks agree in ZL, IT and GC. Agreement on where one paragraph ends and the next begins does not guarantee agreement on how far each extends.

We reconstructed 740 explicitly marked ZL paragraphs, folding ten attached right titles into their preceding rows. Of 533 same-page joins, 78 had at least six rows on both sides, 74 had consecutive native spans, 63 had ordinary left-justified text throughout, and 44 survived the remaining checks. The ten-row span includes both omitted rows. No skipped locus was silently collapsed.

| Screen from the 44 candidates | Breaks | Pages | Sheets |
|---|---|---|---|
| Ten clean native rows | 44 | 30 | 18 |
| Earlier illustrative length rule | 21 | 17 | 11 |
| Full paragraph agreement | 35 | 24 | 14 |
| Full agreement and usable lengths | 18 | 14 | 9 |
| Both six rows, before length rule | 3 | 3 | 2 |
| All primary requirements | 2 | 2 | 2 |

These screens overlap. IT and GC agree with ZL on at least the nearest six rows each way in 41 cases. RF contains the addresses without equivalent paragraph flags. Alternate readings concern the same ink. No cross-reading effect was estimated.

### What counts as an interior

We removed first and last period groups, joined across uncertain commas and masked unreadable, alternative or extended-code groups without moving the edges. Of 1,126 interior group occurrences in the four row slots across 44 windows, 1,115 were usable, including 69 with commas. Reused rows count again here. We required at least three usable groups per row and a range of at most two across all four counts. Twenty breaks meet that length rule before requiring full agreement.

Native numbering, order, downward locators, layout codes and paragraph tags support editorial continuity. Box centres increase down all 38 complete ten-row windows. Six have no boxes. The checks cannot establish photographic baselines or historical divisions.

*Records • [Native roster](roster.csv) · [Interiors and geometry](comparisons.csv) · [Eligible rows](eligible.csv) · [IVTFF extraction](roster.py) · [Box limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-09_Image_Independence/coordinates.md)*

## Why longer paragraphs can mislead

> In a six-row paragraph, rows two and five are the second and penultimate rows. In a longer paragraph, at least one of the corresponding control rows has a different role. The crossing pair always contains both special positions.

Among 44 candidates, 27 have two longer paragraphs and 14 have one. Only three have two six-row paragraphs. On the old side, n−4 can equal the second row or move later. On the new side, row five can equal the penultimate row or move earlier. Averaging longer cases cannot fill in the missing positions. Six-by-six controls balance unordered roles. The crossing pair reverses their order, so a directional convention could still matter.

### Two different rules, exactly the same match counts

In a synthetic example let V and W be disjoint sets of two forms each. Every row draws 80% from a shared background. Each letter below adds a 10% chance of drawing from its set. Remaining draws are private to that row and cannot match another. Consider one window with both paragraphs longer than six.

| Rule | A · middle | B · penultimate | C · second | D · middle |
|---|---|---|---|---|
| Lasting change | V | V | W | W |
| Same roles in every paragraph | V and W | V | W | V and W |

Under the second rule, change every W draw in A and every V draw in D to a private form. This gives the first rule. **No counted match can change.** B never contains W and C never contains V. The extra differences would appear in comparisons outside the chosen three.

Thus even the three scores together can have exactly the same distribution in a single such window. The full spellings and correlations across overlapping windows may differ.

**How much does this matter?** In the ten longer pairs meeting the division and length rules, both examples predict exactly five extra matches per 1,000 opportunities. The simulation recovered 4.94 with the repeated role rule and 5.01 with the sustained change. A difference of this size alone cannot tell us which process generated it.

*Evidence • [Role columns](comparisons.csv) · [Known-answer models](DESIGN.md) · [Synthetic results](calibration.csv) · [Calibration code](calibrate.py)*

## Two sheets leave very few opportunities

> At f79r the break is before line 7. At f88v it is before line 21. These are the only fully eligible cases. Even adding the third six-by-six case would add no new physical sheet.

| New start · sheet | A, B, C, D loci | Usable counts | AB, BC, CD pairs |
|---|---|---|---|
| f79r.7 · M-5 | 2, 5, 8, 11 | 6, 7, 7, 6 | 42, 49, 42 |
| f88v.21 · O-2 | 16, 19, 22, 25 | 7, 5, 5, 6 | 35, 25, 30 |
| f80r.34 · M-5 · excluded | 29, 32, 35, 38 | 7, 6, 9, 8 | 42, 54, 72 |

The last case has a count range of three. The eligible cases supply 149 within and 74 across opportunities. One sheet is Currier A and one is Currier B, so neither class has replication here. These products share groups. Treating them as 223 independent observations would exaggerate the information.

### Three rows need not span the same distance

The crossing separation between box centres is 1.27 times the average of its controls at f79r and 1.54 times at f88v. Intervening group counts in AB, BC and CD are 19, 18, 17 and 16, 12, 16 respectively. Neither page supplies a separate eligible artificial cut. A cut in the middle of a long paragraph lacks the second and penultimate roles. The coordinates are checks on potential imbalance, with no new photographic validation.

### A limit even before choosing an interval

A positive estimate requires at least one within match. Under the planted 0.005 model, even that event has probability at most **72.75%** on these rows, below the 80% detection requirement. The corresponding bound for 0.001 is 49.42%. This problem therefore persists even if the two-sheet interval is considered too conservative. These bounds apply to the synthetic draws only. The accompanying analysis gives the derivation.

*Records • [Primary opportunities](eligible.csv) · [All cases and distances](comparisons.csv) · [Analytic bound](calibrate.py) · [Decision](decision.json)*

## How often did the score give the right answer?

> With a sustained difference deliberately present, the primary interval detected it in 40 of 20,000 trials. With only the omitted boundary rows exceptional, the interval could rule out that magnitude in just 26 of 20,000 trials.

We defined a substantial difference as **one extra match per 200 opportunities** (0.005). Moving 10% of draws between disjoint two-form sets gives that difference. With ten forms per set the difference is 0.001. These are sensitivity benchmarks. We have no estimate of their prevalence in the manuscript.

| Synthetic layout | Breaks / sheets | Detect 0.005 | Exclude 0.005 if absent | Positive for roles alone |
|---|---|---|---|---|
| Eligible | 2 / 2 | 0.20% | 0.13% | 0.01% |
| All six-by-six | 3 / 2 | 2.27% | 1.16% | 0.26% |
| Full agreement and length | 18 / 9 | 23.21% | 36.73% | 16.87% |
| Both longer within those 18 | 10 / 7 | 17.37% | 21.38% | 16.85% |
| Earlier illustration | 21 / 11 | 25.26% | 44.96% | 19.03% |
| All candidates | 44 / 18 | 30.73% | 52.96% | 22.82% |

Each percentage is from synthetic writing at real addresses and usable lengths. Detection means the two-sided 95% sheet interval lies above zero. Exclusion means it lies below 0.005 under the boundary-only null. Role-only positives could be misattributed to a lasting shift. These rosters overlap and only the first governed execution.

Even a one-sided cutoff learned from an independent simulated null detected the primary change only 19.16% of the time. The score can detect some artificial shifts. It cannot reliably decide this question with the current evidence.

**Stop for author review.** No target similarities were computed, no distance or selection rule was changed, and no other investigation was started.

*Results • [All scenarios and uncertainty](calibration.csv) · [Decision](decision.json) · [Study files and reproduction](./)*

## Reproduction and scientific limits

The finding is a **measurement limitation**. An effect on only the two omitted rows cannot alter this score. An effect reaching the next rows can. A sustained inventory shift, changing local dependence or a new role for the second and penultimate rows could all produce an apparent interior difference. The earlier [GM1 and proximity results](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/november.md) motivated this question. No prior experiment was replayed. Senior remains paused and Junior independent.

### Why a different interval would not solve the small-sample problem

The primary sheets each contribute a single break. A two-sided 95% Student interval then has one degree of freedom. Under the synthetic boundary-only model, 45.425% of trials had no between-sheet dispersion. Such trials give no decision. The low detection rate depends partly on that inference rule. There is also a limit that applies before inference.

For a within-paragraph pair of lengths a and b, let Q be the probability that one draw in the second row matches any group in the first, conditional on the first row. In the sustained model the chance of a single match is q = 0.64/182 + δ. A union bound gives E[Q] ≤ aq. By convexity, the probability of no match is E[(1 − Q)^b] ≥ (1 − aq)^b. Multiply these lower bounds over the four disjoint independently generated within pairs with (a,b) = (6,7), (6,7), (5,7), (5,6). Subtract from one. This yields 0.727472 at δ = 0.005. Any rule requiring even a positive point estimate needs at least one such match. Only 58.06% of the simulated primary estimates were positive. These are conditional bounds and frequencies for invented examples.

### What the six synthetic comparisons mean

The [pre-calibration commit](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-efa83beaad) fixes selection and interpretation. Among the 18 breaks with agreeing flanks and usable lengths, 10 have two longer paragraphs, six have one and two have none. One longer side contributes half the planted contrast in the role-only example. With equal sheet weights, the expected role-only difference over those 18 is 0.00375, three quarters of the planted 0.005. The positive role-only calls are genuine score differences that would mislead a claim about sustained repertoire. The per-window equivalence argument applies to the three comparisons when both paragraphs are longer. It makes no claim of equality for the full joint distribution over overlapping windows.

All tables in [calibration.csv](calibration.csv) use synthetic integer labels only. Each scenario generates one shared set of rows per replicate for all overlapping rosters. Within a trial, observations on the same native row are reused. One extra scenario varies the size of the planted change by physical sheet. The simulations mimic opportunities and selected dependencies. They do not estimate the manuscript’s true spelling distribution. Changing the two omitted synthetic rows left the score unchanged throughout.

The two detection requirements failed even before allowing for Monte Carlo uncertainty. Their one-sided 95% Wilson lower limits were 0.154% for detecting the planted shift and 0.094% for excluding it under the boundary-only model, both against 80% required. Upper limits for spurious positive calls in the two primary control scenarios were 0.0224% and 0.0302%, meeting ≤5%. The planted 0.001 and heterogeneous scenarios gave primary detection rates of 0.015% and 0.20%. Neither modified the decision.

### Replay

Use Python 3.12 with NumPy 2.3.5 and SciPy 1.17.0. From this directory the calibration can be reproduced from the three published metadata tables alone. The program writes only simulated summaries and a decision into the chosen output directory.

```bash
mkdir -p replay
cp roster.csv comparisons.csv eligible.csv replay/
python calibrate.py replay
```

To regenerate the tables first, supply the project files in one directory. The scripts use the recorded hashes for the Step 4A, Step 5B and IVTFF inputs. For Step 4B they verify the number of rows and first two count sums of the middle-position histogram. The spelling column is unnecessary. The parser follows the embedded IVTFF 2.0 specification, especially §§6.4, 6.9 and 6.10. File prefixes are allowed.

```bash
python roster.py /path/to/sources replay
python prepare.py /path/to/sources replay
python calibrate.py replay
```

| Input from project sources | SHA-256 |
|---|---|
| Step 4A line records v0.6 JSONL | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| Step 4B token types v0.7 CSV | `d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a` |
| Step 5B line coordinates v1.3 CSV | `9e184f032edf25fad8d1c2d7e1a31cdf3c7bfb890e6cff5a9414857d1ebd7125` |
| Transliteration corpus pack v1 TXT | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |

[roster.py](roster.py) documents fields and cumulative stages for all neighboring paragraphs. [prepare.py](prepare.py) produces the comparison and eligible tables. The opportunity columns count possible pairs, with no manuscript match counts. Blank box fields indicate missing coordinates. [calibrate.py](calibrate.py) implements the known-answer models and the frozen decision. [decision.json](decision.json) contains the check results. The actual study stopped before any alternate transcription outcome comparison or real similarity score.
