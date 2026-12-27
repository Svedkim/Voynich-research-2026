# 1-10 · How well do the predictors generalize?

**Scientific recovery for author review · 14 December 2026 · Senior v8.8.49**

The strongest result concerns **which letter comes next inside an unfinished word**. On 15 sheets withheld from development, a predictor that adapted to local spellings improved on a comparator that already knew the broad manuscript classifications, positions, recent text and spelling frequencies. Most of that gain remained when word beginnings and continuations updated separate sets of weights.

Of the +0.014141 bits gained per scored character, +0.010947 came from choosing the specific letter given continuation. The separate decision between a space and another letter contributed −0.000321. **The frozen standard for a transferable rule was not met.** No study identified a historical reading or production procedure.

![Three gains over B have positive bifolio intervals. All three advantages over the separately weighted version include zero.](gains.svg)

## What the comparisons tell us

1. **Direction is clearer than magnitude.** Model C beat B on 12/15 sheets. Its average gain was **0.014141 bits per character** with equal sheet weights, falling to **0.007098** with equal character weights. The original paired 95% bifolio interval [0.00757, 0.02039] crosses the practical threshold of 0.020. Both alternative representations improved on admitted text. Only matched Takahashi cleared the required coverage.
2. **The model can adapt within each role.** C-minus retained 96.1% of the equal-sheet point gain. Coupling the roles added an estimated 0.000548 bits, with a paired interval from −0.00079 to +0.00195. The data establish neither an additional sharing benefit nor equivalence. The leading fitting page matched the target's Currier class on 56/58 pages. Changing weights show a learner accumulating evidence. Even an unchanging local convention could produce that trajectory.
3. **The three sheets lost points in different ways.** The three losing sheets all lost on conditional letter identity in normalized ZL. On T-3 the larger loss was at word onset. All three also lost overall in Takahashi and gained on the clean ZL subset. The latter kept the same target spellings while changing eligibility, fitting support and history. No new regime was identified.
4. **Context depends on the task.** Both neural implementations favored the within-line model overall. On the same 708 biological opening characters, cross-line minus within-line loss was −0.0567 bits for Grokbot and +0.0267 for official Stage 3. In a separate two-sided restoration task, the actual earlier pair beat a substitute by 0.0173 bits per mask but gave no resolved average gain over local information alone (−0.0013).

## One manuscript, overlapping evidence

The [roster comparison](roster.csv) confirms the same 15 physical sheets across the November predictor, official neural evaluation, Grokbot comparison and distant-opening task. Each study had its own eligible targets. The same sheet can therefore supply many forecasts without supplying another physical replication. The forensic inspection reused the November forecasts after their outcomes were known.

| Read next | Contents |
|---|---|
| [Prediction and representation](prediction.md) | B, C and C-minus, weights, exact coverage, original intervals and decision criteria |
| [Profile provenance](profiles.md) | What the 146 pages encode, observed differences, support and smoothing |
| [Where the gain comes from](loss.md) · [45 sheet records](loss.csv) | Onset, continuation and conditional letter identity, plus the original halves |
| [Neural context](neural.md) | Architectures, budgets, conflicting biological estimates and unavailable losses |
| [Masked groups](masked.md) | Local, genuine and displaced context on their correct denominators |
| [Evidence matrix](matrix.md) · [Dispositions and proposed updates](dispositions.md) | Scope by task, all six verdicts and remaining evidence gaps |
| [Sources and reproduction](sources.md) | Versioned inputs, archived versus retrospective work, scripts |

All original decisions stand. No models were trained or rescored. No new split, subgroup, uncertainty interval or historical mechanism test was generated. NOV26-R222 remains unexecuted. This recovery makes no change to the active corpus.
