# Does the order signal extend beyond y → q?

**Yes. Other pairings predict order even where y → q cannot help.** When none of the affected joins has a group ending in `y` or one beginning in `q`, the model still scores **63.92%** on 909 exchanges. Where the two orders do differ in their number of `y → q` joins, a wider set of pairings sometimes identifies when that usually reliable preference will fail.

**Confidence is high for additional predictive information in these data, moderate for how much the extra information helps on the same choices.** Independent code agrees on the counts. The gain on shared choices is modest and concentrated. A single broader spelling convention, position in the line or a mixture of writing styles could generate several predictive pairings. Evidence that these regularities disappeared after matching finer positions or spelling classes would shift the explanation toward those factors. The number of historical rules and the presence of a message remain unknown.

**Completed exploration · 26 December 2026.** Kim commissioned this investigation after the [Jefftopia review](../../06_EXTERNAL_LITERATURE/JEFFTOPIA_REVIEW_2026-12-26/README.md). Both fitting and testing exclude Quire 20 and sheet M-1, covering all protected folios. Earlier work already examined the eligible text. Results describe this previously studied material. No change to the approved corpus, freeze or experimental queue.

## Why the original deletion result is insufficient

[Our earlier analysis](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/joins/Joins.md) reported 71.88% on Quire 20 and 72.05% after neutralising one table entry. Jefftopia attributed about 59% of a different measure of local dependence to the same pair. The two measures can coexist. The new control changes the interpretation of our deletion result.

Imagine just one preference, pairing an ending `y` with a beginning `q`. Exchange two interior groups. If a `y` gains a `q`, another ending must lose that `q`. The `y` also loses its previous partner. The other three parts of the table can therefore retain the entire choice after one entry is set to neutral. In our one-preference control **every decision survived** that deletion. The [algebra](METHODS.md#how-one-preference-survives-deletion) explains why. Survival alone cannot establish overlapping rules.

## Test 1 · Remove the opportunity

Keep both ends of an uninterrupted stretch fixed. Swap two different groups of equal length inside it. Learn the frequencies of facing character pairs on other physical sheets. Give a win when the recorded order scores higher and half a point for a tie. Only joins next to a moved group can affect the result.

| Exchanges, increasingly restricted | Count | Wins | Ties | Losses | Score |
| --- | ---: | ---: | ---: | ---: | ---: |
| All eligible | 6,673 | 3,738 | 1,515 | 1,420 | 67.37% |
| Same number of y → q joins | 5,182 | 2,506 | 1,515 | 1,161 | 62.98% |
| Every y-ending and q-initial pairing unchanged in count | 2,611 | 729 | 1,515 | 367 | 56.93% |
| No such pairing at any affected join in either order | 909 | 475 | 212 | 222 | **63.92%** |

The final score rises partly because the strict subset contains proportionally fewer compulsory ties. In the last two rows, excluding those ties gives 66.51% and 68.15%. Keep the all-exchange scores for the primary comparisons. The rows overlap.

The 909 exchanges come from 446 lines on 43 sheets. **35 sheets scored above half, five at half and three below.** Giving every sheet equal weight yields 62.30%. Herbal scored 63.10% on 374 exchanges, pharmaceutical 62.45% on 269 and biological 63.13% on 80. The other sections and small counts are in [scores.csv](scores.csv).

We shuffled eligible groups within their original stretches and length classes, preserving every join involving a `y` ending or `q` beginning. We refitted the model for each shuffle. The 999 scores averaged **49.93%** and ranged from 44.66% to **55.12%**. The observed result exceeds all of them. This comparison asks whether the remaining positions are interchangeable under those restrictions.

## Test 2 · Can the other pairings correct the strongest cue?

On **1,491** exchanges the two orders differ in how many `y → q` joins they contain. Simply choosing more of that pair succeeds 1,198 times (80.35%). The full model succeeds 1,232 times (82.63%).

| What happened | Full model right | Full model wrong |
| --- | ---: | ---: |
| More y → q was right | 1,180 | 18 |
| More y → q was wrong | 52 | 241 |

The two rules disagree only 70 times on 56 lines. **52 corrections against 18 new mistakes** give a net gain of 34 choices, or 2.28 percentage points. The wider model still misses 241 of the 293 exceptions. Sheet M-3 accounts for 11 of the 34 net gains. The biological and herbal sections together contribute 30. Across 42 contributing sheets, 15 improve, five worsen and 22 tie.

A second set of 999 shuffles preserves exactly which positions end in `y` and which begin in `q`, including every `y → q` location. It rearranges whole groups within matched positions and refits. The same 1,491 choices remain. The gain averaged 4.20 choices, ranged from −14 to +19 and never reached +34. This is the more direct evidence that additional detail helps even on some of the same decisions.

**Two examples from the ledger.** These are the first correction and first new mistake in source order, selected after scoring.

- **f9r.7, groups 4 and 6.** In `chytchy tchol ytor qotol chyky`, moving `qotol` after `chytchy` creates a `y → q`. The full table narrowly favours leaving the recorded order alone.
- **f13r.1, groups 5 and 7.** In `dy qopchy shol opchor dypchy`, the recorded order contains `y → q`. The full table narrowly favours swapping `qopchy` and `opchor` and gets it wrong.

## Disposition

- **Completed — supported, exploratory.** Predictive structure extends beyond the entire local family of y-ending and q-initial pairings. More detailed information also improves some choices where the pair is available.
- **Completed — unsupported.** Preservation of accuracy after neutralising one table entry cannot by itself establish several rules. A one-preference model reproduces that behaviour.
- **Closed — unanswered.** Several separate scribal rules, a single broader convention and a mixture of contexts can all produce this result. Neither shuffle tests for meaning. The magnitude in protected material was not assessed.

[Methods and replay](METHODS.md) · [Exchanges](exchanges.csv) · [Strict shuffles](shuffles.csv) · [Fixed-flag shuffles](flags.csv) · [Checksums](SHA256SUMS) · [Senior index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md)
