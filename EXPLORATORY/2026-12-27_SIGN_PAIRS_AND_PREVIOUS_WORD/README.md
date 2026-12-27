# Which signs link the two halves of a sheet?

**The sheet effect is spread across many signs. The strongest individual contribution, final `m`, depends on the sheet carrying f3 and f6. Initial `d` is the most consistent of the leaders.** Across spaces a different pattern stands out. After a group ending in `y`, the sign before that `y` carries information about the next initial. The two effects can coexist without a common rule.

**Confidence is high in the counts, moderate in the pooled association across spaces and low in a common production mechanism.** Local subject, spelling families, positional habits and group length could produce much of what we see. A shared rule would be more persuasive if the same signs predicted both effects on unseen sheets after controlling for length and local context. Our prediction tests give mixed results.

**Completed exploration · 27 December 2026**  
[Sheet and depth study](../2026-12-27_SHEET_AND_DEPTH/Overview.md) · [Epilectrik reconstruction](epi_review/README.md) · [Prediction on withheld sheets](priorword/README.md) · [Methods and replay](METHODS.md) · [Complete rankings](attribution.csv)

## What the 78.8% means

In the [previous analysis](../2026-12-27_SHEET_AND_DEPTH/README.md), Hand 1 partner leaves scored about 7.5% above their present neighbours on [Bouchard’s Study 180 measure](https://github.com/alxbouchard/voynich-research/blob/83173893bcddf8009c0e8e5cc836d74cf5a86d3b/research/2026-12-26-feuille-ou-cahier/METHODS.md). Sign pairs shared by different normalized spellings accounted for 78.75% of that excess in ZL and 78.81% in IT. The other roughly 21% came from identical normalized spellings. These are two readings of one manuscript.

The table divides **only that different-spelling component**. Think of a group such as `chedy` as the signs `ch · e · d · y`. This group contributes an opening `ch`, three internal pairs and a closing `y`. These are transcription units. A written group need not be a linguistic word.

| Sign or combination | ZL | IT | Interpretation |
| --- | ---: | ---: | --- |
| Final m | 13.1% | 14.7% | Reverses without f3 and f6 |
| Initial d | 10.4% | 9.9% | Positive after every gathering omission |
| Initial ch | 9.0% | 9.2% | Largely a shortage among neighbours |
| ch followed by e | 8.3% | 8.7% | Positive after every gathering omission |
| a followed by m | 7.7% | 7.9% | Nearly disappears without f3 and f6 |
| Final r | 6.9% | 8.1% | Sensitive to which gathering is included |
| e followed by y | 6.9% | 6.4% | Also appears in the separate space comparison |
| o followed by d | 6.7% | 6.4% | Positive after every gathering omission |

Openings account for 26.2% and 26.0%, internal pairs for 52.7% and 53.2%, and endings for 21.1% and 20.8%. The four largest contributions sum to 40.8% and 42.5%. Shares are signed. Positive contributions total about 159% before offsets. The six largest offsets in each reading are i–i, a–i, i–n, final n, o–l and initial sh, in different orders. A negative term can reflect an unusually good neighbour match. Neither sign of the contribution gives a frequency or a causal effect. The same group can contribute to several rows.

### The trap on f3 and f6

Only four of 95 reference pages contain **29 of 82** qualifying final m occurrences in ZL and **31 of 87** in IT. Those four pages are f3r, f3v, f6r and f6v on sheet A3. The study already excludes the first and last group of each line and groups next to drawings. This is a separate observation from the familiar line-final m effect.

| Test | ZL | IT |
| --- | ---: | ---: |
| Different-spelling partner / neighbour ratio, all 12 target sheets | 1.0647 | 1.0637 |
| Rebuild without A3, 11 targets | 1.0494 | 1.0478 |
| Rebuild without groups ending in m | 1.0539 | 1.0527 |
| Rebuild without groups ending in y | 1.0473 | 1.0453 |
| Rebuild without groups ending in dy or ey | 1.0590 | 1.0548 |

Without A3, the final-m contribution becomes −3.2% and −2.0% of the remaining different-spelling excess. Initial d moves to first place at about 15% in each. Our earlier example on A3 counted six spellings on all four pages. None ends in m. That example and this result measure different things.

[Page counts](page_counts.csv) · [Contributions by focal sheet](sheet_contributions.csv) · [Recomputed omissions](omissions.csv) · [Other filters](sensitivity.csv)

## What happens across a space?

We reproduced [Epilectrik’s Phase 825](https://github.com/epilectrik/voynich/blob/c300af6dd773a1e842dfcabb50f22dc3afee13ae/phases/PHASE_825_COPYING_SCRIBE_ROUTING/INDEX.md) manuscript comparison on 5,487 certain within-line spaces, including the original randomization. Given the final sign, does knowing the preceding sign help identify the next initial? The pooled information exceeded local re-pairings by **0.01037 bits per space**. Matching predecessor length as well reduced that to 0.00345. Random subdivisions also reduced it. With length fixed, only 333 of 5,487 rows were in comparison groups where both variables could vary, down from 1,063.

Our additional breakdown by final unit places **92.5% of the net excess in groups ending in y**. These account for 1,752 rows, including 719 of the 1,063 variable rows. Their greater opportunity to contribute is important. With length fixed the share falls to 71.6%. Separately, a breakdown by next initial assigns 51.0% to k. These partitions overlap and cannot be added. The lead was found by inspecting the results. Its size is likely optimistic.

| Previous ending | Certain spaces | Next starts k | Rate | Expected count among matched y endings | Also match length |
| --- | ---: | ---: | ---: | ---: | ---: |
| ey | 465 | 66 | 14.2% | 53.84 | 62.42 |
| dy | 255 | 4 | 1.6% | 12.29 | 5.17 |

The same direction appears with an alternative reader on both transcriptions, even when both groups must meet the sheet study’s interior criteria. The raw ninefold contrast overstates the evidence. In a direct ey versus dy comparison after matching length and context, just **seven** observations across **two** sheets can change the number followed by k. On the 11 shared target sheets that strict comparison has zero movable observations. This cannot distinguish an ending rule from a length or vocabulary effect.

[Contributions and exclusions](link.csv) · [Observed and expected counts, both readings](tails.csv) · [Full review of Phases 825 and 826](epi_review/README.md)

## Are these the same effect?

The evidence favours keeping them separate.

- Reordering eligible groups within a line leaves Bouchard’s inventory calculation unchanged if eligibility and paragraph position stay fixed. It can change Epilectrik’s statistic. The two calculations measure different relationships.
- Removing A3 leaves 0.01164 bits across spaces. Removing all predecessors ending in m leaves 0.01093. Removing those ending in y leaves only 0.00127, with 29.2% of re-pairings at least as high. Removing dy and ey alone leaves 0.00279. The sheet advantage survives both of those latter exclusions.
- Inside spellings, e–y carries about 6–7% and d–y about 3% of the net sheet component. Those pairs can occur anywhere in a group. The boundary statistic specifically tests endings. The final-y marker itself contributes slightly negatively on the sheet measure.
- The 11 common targets alone give inconclusive cross-space evidence. On the broader 95-page probe, a simple predictor loses on withheld sheets. Selecting stronger smoothing inside the training sets yields only +0.00262 and +0.00347 bits per boundary beyond the final sign. On the 12 Bouchard targets that particular gain is absent. Adding length changes the result. The apparent concentration in familiar pairs also appears in a shuffled control that reclassifies familiar pairs.

**Disposition.** Supported descriptively for the signed sheet attribution and the pooled previous-word dependency. A universal m effect, a reliable ey/dy rule independent of length, and a shared explanation have not been established. The generator comparisons remain Epilectrik’s results. No new generator test or Currier B analysis was run. The investigation is complete at exploratory level.

Kim Svedberg commissioned this work. ChatGPT and its subagents performed the analysis, coding, checks and writing. Source designs are credited to Bouchard and Epilectrik in the linked records. Raw transcriptions remain in their existing custody.
