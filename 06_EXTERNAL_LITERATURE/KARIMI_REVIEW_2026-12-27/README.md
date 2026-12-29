# What can a pattern across spaces tell us about a message?

**Farzam Karimi · Review of published evidence · 27 December 2026 · Published here 29 December**

A reader can recover a message from a modern book even after the pattern between adjacent words disappears. In a second version of the same book, the pattern disappears and the reader loses the message too. **The pattern alone cannot tell us whether a message survives.** That conclusion is strong for this designed example. Whether the Voynich Manuscript carries a message remains open.

We compared [Karimi’s published tests](https://github.com/karimifarzam/Voynich-Manuscript/tree/ec061602db5eba132e525d202e2a3b733cd7e0d0) with [our findings](../../SCIENTIFIC_REASSESSMENT/FINAL_SYNTHESIS/README.md). This review uses the reported measurements. We did not rerun the experiments. A writer fitting meaningful text to a line and a process generating text without a message could both produce the drop we see at line breaks. A prediction of independently identifiable content on unseen pages would help distinguish them.

## One book, two ways to shuffle it

[Davide Caniatti’s Voynichizer v21](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/inputs/voynichizer/NOTICE.md) carries a known message in page word counts. Karimi measured how much information the last sign of one group gives about the first sign of the next, after subtracting a shuffle baseline. In the original modern book this fell from **0.1891 bits within lines to 0.0027 across line turns**. Our [two-join test](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md) asks which of two arrangements occurred. Its 62.29% within lines and 51.07% across line turns are choice accuracies. The two scales cannot be compared numerically.

| Arrangement | Pages with changed word counts | Within-line association in bits | Exact recovery of 608 bytes |
| --- | ---: | ---: | ---: |
| Original | 0 | 0.1891 | Yes |
| Shuffle within each page | 0 | −0.0007 to +0.0005 | 3 of 3 |
| Exchange two words between pages | 2 | 0.1890 to 0.1891 | 3 of 3 |
| Shuffle across the book | 207 | −0.0005 to +0.0002 | 0 of 3 |

Shuffling within pages moved more than 34,500 of 34,974 positions but preserved the counts. Shuffling across the book changed the counts on 207 pages. The three runs per change use different seeds on one designed book. The experiment establishes a modern counterexample. It gives no evidence that medieval scribes used page counts or that any proposed translation is correct.

[Design](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/message-controls/README.md) · [Pair measurements](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/message-controls/message-edges.csv) · [Recovery results](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/message-controls/message-readback.csv)

## How narrow is a disputed space?

**Moderate confidence that disputed divisions tend to be narrower in these samples.** The distinction between editorial boxes and actual ink matters.

- [Editorial boxes](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/matched-pairs/README.md). In 772 disputes on 144 pages, 92.2% of gaps were narrower than the mean agreed gap between the same signs on the same page. Editorial decisions affect the boxes.
- [Stroke endpoints](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/stroke-endpoints/README.md). On six selected lines all 12 disputed gaps were narrower than their nearest agreed comparisons. Median widths in units of local row spacing were 0.549 for 31 agreed gaps, 0.259 for 12 disputed gaps and 0.118 for six positions inside groups. The ranges overlap.
- [Pairing and width](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/line-width/README.md). Tight editorial gaps had higher pairing scores than wide ones. A [separate ink sample](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/ink-width/README.md) retained only 54 of 101 ordinary junctions and none at or below a quarter of the row spacing. Its [estimated trend](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/width-model/width-model-trend.csv) allowed either direction. The relation between physical gap width and pairing strength remains unresolved.

Our [photographic comparison](../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_15/README.md) also found visible spacing differences in selected examples. On f33r Karimi could measure 15 of 17 gaps on two known rows. Our [automatic search](../../WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_edge_crop_2026-12-26/RESULTS.md) could not reliably locate the whole column. Locating a row and measuring a gap on a known row are separate tasks.

A [second model](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/width-model/README.md) illustrates the cost of relying on averages. It came close overall at ordinary spaces on odd Zandbergen–Landini (ZL) gatherings, 0.177 against 0.168 bits, yet overestimated pairing at box gaps of 12–30 pixels, 0.128 against 0.055. This model is separate from Caniatti’s book.

## Why zero paragraph starts settled nothing

Karimi asked whether `dain` adds a preference for paragraph starts beyond the initial `d` and page panel. On the [evaluation gatherings](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/placement-transfer/placement-test.csv), none of 20 line-opening examples in Takahashi (IT) and none of 23 in ZL began a paragraph. Yet the [four panels](https://github.com/karimifarzam/Voynich-Manuscript/blob/ec061602db5eba132e525d202e2a3b733cd7e0d0/text-analysis/boundaries/placement-transfer/placement-panels.csv) with a paragraph starting with any `d` group contained no line-opening `dain`. Every allowed shuffle had to return zero. **No panel could test the extra effect.** The two transcriptions share one manuscript.

This leaves our [line-start result](../../SCIENTIFIC_REASSESSMENT/FINAL_SYNTHESIS/README.md#why-the-last-sign-deserves-its-own-test) intact. Karimi used gatherings to separate selection from evaluation. His test did not compare the two leaves of a folded sheet. It therefore leaves the [Hand 1 sheet association](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md) open to the same explanations as before.

[External register](../EXTERNAL_RESEARCH_REGISTER.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Home](../../README.md)
