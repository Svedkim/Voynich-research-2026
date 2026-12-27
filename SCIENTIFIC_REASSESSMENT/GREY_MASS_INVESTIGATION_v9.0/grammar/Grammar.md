# Q3 · Does a role learned on one side carry over to the other?

**A small transferable pattern survives in the full Voynich sample. Its grammatical interpretation remains open.** When two centres on a page have similar frequencies and positions, information learned from their left neighbours elsewhere helps assign their right neighbours here. The reverse works too. The model sees token identities alone. The evidence falls well short of identifying a grammatical relation, a part of speech or a reading direction.

Consider two anonymous centres A and B. On other sheets A often follows the same forms as a third centre C. On still other sheets C often precedes D. Now A and B sit on separate lines of the test page. One precedes D and the other precedes E. Can we assign D and E correctly without ever using the right profiles of A or B? The score gives one point for a correct assignment and half for a tie, including cases where evidence runs out.

## What carried over?

At 32,052 words, the two directions gave **51.00%** and **51.16%**. Their mean, **51.08%**, exceeded the mean for scrambled connections between the two profiles of each training centre by 0.98 percentage points. The direction of that difference repeated on 41 of 50 physical bifolios. The central 95% of sheet resamples ran from 50.79% to 51.37%, compared with 49.83% to 50.36% across 99 scrambled fits. The sheets share training material, so these ranges describe sensitivity to weighting and scrambling.

| Sample | Words | Centres | Supported | Cross-side | Scrambled | On supported trials | Same side |
|---|---:|---:|---:|---:|---:|---:|---:|
| Voynich | 32,052 | 544 | 34.10% | 51.08% | 50.10% | 54.38% | 52.93% |
| Emma | 32,052 | 544 | 42.47% | 57.36% | 51.75% | 66.92% | 64.42% |
| May | 32,052 | 468 | 61.66% | 61.34% | 52.92% | 68.62% | 71.41% |
| Latin | 32,052 | 693 | 9.48% | 50.31% | 50.05% | 52.80% | 52.50% |
| Finnish | 32,052 | 699 | 1.42% | 50.24% | 50.06% | 59.40% | 50.82% |
| Voynich | 9,992 | 215 | 15.00% | 50.19% | 49.96% | 52.07% | 50.63% |
| Forme of Cury | 9,992 | 185 | 36.32% | 58.63% | 52.53% | 70.44% | 65.21% |
| Viandier | 9,992 | 213 | 23.57% | 52.53% | 50.87% | 59.54% | 60.27% |
| May | 9,992 | 237 | 33.10% | 54.26% | 51.28% | 65.72% | 60.79% |
| Emma | 9,992 | 214 | 17.52% | 52.41% | 50.30% | 64.75% | 55.48% |

Cross-side, scrambled and same-side scores give each sheet equal weight. Support and accuracy on supported trials pool the underlying comparisons, which vary greatly by sheet. These columns answer different questions. Among 521,330 Voynich comparisons counting repeated splits and both directions, 177,774 had enough evidence and 173,202 produced a strict choice. The trials reuse 159,604 distinct position pairs across 203 pages. They cannot be counted as independent observations.

**The useful comparison is with controls that offer similar opportunities.** All nine full-length English narrative samples ranged from 53.54% to 57.36% overall and from 64.11% to 67.37% on supported trials. Chesterton's *The Ball and the Cross* offers nearly the same coverage as Voynich (33.45%) and gives 54.93% overall, 64.95% on supported trials. Recipe texts may also reward repeated instructions and formulae. These are token streams from editions, with artificial layout imposed. No claim about the layout or hands of original technical manuscripts follows.

**The inflected texts expose a weakness of the test.** Even the full Finnish sample supplies only 2,053 supported comparisons out of 144,220. In its short version just 24 out of 17,510 qualify. A low overall score can result from sparse recurring whole forms. Latin and Finnish also differ in genre and vocabulary. Neither the raw scores nor the selected supported subsets measure a language's degree of inflection. On the shorter Voynich stencil, the sheet range is 49.90–50.48%, so that comparison alone is unresolved.

## Checks and limits

An exploratory check after the first scores retained each uninterrupted segment's first and last tokens and randomly reordered its interior. This kept each segment's vocabulary and the drawing breaks, with 22,410 positions available to shuffle. All 39 complete refits fell below the observed 51.08% (mean 50.25%, range 49.85–50.57%). Some signal depends on finer ordering than these constraints preserve. The check also disturbs copying, intermediate slot preferences and local form patterns. Any of these could contribute. Repeated reshuffling gives coarse resolution and supplies no independent replication.

The earlier project question r373 assigned each frequent type to one of eight classes. It found no comparable Voynich gain for that procedure. This new choice task uses graded profile similarities and supplies the two possible neighbours. It can succeed with weak distributional tendencies that do not imply stable classes. A next test could compare actual and swapped assignments after also matching the centres' visible form features and conditioning on local copying. No current result establishes that this would leave enough pairs.

## Reproduction

[Design.md](Design.md) records the design fixed before scoring. The subsequent interior shuffle is separate. Use Python 3 with NumPy (run with 2.3.5), the original Step 4A JSONL and the supplied whitespace-tokenized reference directory.

```sh
python transfer.py /path/to/step4a.jsonl /path/to/refs
python interiors.py /path/to/step4a.jsonl
```

* Full sample uses 22,801 uninterrupted within-line triples. The short sample takes every third page beginning with the second and stops below 10,000 tokens at a line end, giving 7,076 triples. Short and full samples overlap. Each reference fills the same layout with consecutive words starting at its beginning. Source digests are in [Transfer.csv](Transfer.csv), and the final comparison uses whitespace splitting to preserve the supplied tokenization, including internal apostrophes.
* In each of five repetitions, sort sheets by usable triple count and assign successive groups of five randomly across folds. Rotate one test fold, two for query profiles and two for training anchors. Randomly split the anonymous IDs in two and exchange duties. A test centre never serves as a training centre in the fit predicting it, although its identity may be a neighbour. Comparing different rows on the same page within position and source-count bins holds those factors fixed. Positions use second, penultimate, both or neither. Count bins start at 4, 8, 16 and successive powers of two.
* Compute cosine similarities on square roots of normalized source-side counts restricted to the top 128 neighbours of eligible anchors. Score a target neighbour by mean similarity to its anchors, weighted by their joint counts. Both query profiles need at least one represented source neighbour and both proposed target neighbours need three or more training observations. Difference the sums of correct and swapped assignments. Reverse the direction and average. Same-side retrieval uses this procedure with the same side at both ends. It is an easier check of repeatable preferences.
* Scramble similarity columns across anchors within count bins, retaining target counts and coverage. Singleton bins remain fixed and frequency effects can persist. The scrambled mean can therefore exceed 50%. The descriptive sheet interval uses 4,999 bootstrap samples of the fixed sheet scores. [TransferBySheet.csv](TransferBySheet.csv) gives every block. [Interiors.csv](Interiors.csv) starts with the original fit at iteration zero. Seeds are fixed in both scripts.
