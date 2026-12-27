# T07 · Readers recovered the low curves on one sheet

**Both masked readers matched GC on 13 of 16 crops before 7 and 14 of 16 before 8.** Each reader beat the balanced baseline for both classes in both contexts. The distinction is reproducible under the stated conditions on sheet T6. Every error ran in the same direction. Both readers recovered all 16 examples of `C`, while they jointly recovered only 11 of 16 examples of `cc`.

| Following code | Reader 1 correct, C and cc | Reader 2 correct, C and cc | Same choice | Both correct | Both clear and correct |
|---|---|---|---|---|---|
| 7 | 8/8 and 5/8 | 8/8 and 6/8 | 15/16 | 13/16 | 10/16 |
| 8 | 8/8 and 6/8 | 8/8 and 6/8 | 16/16 | 14/16 | 13/16 |
| Together | 27/32 | 28/32 | 31/32 | 27/32 | 23/32 |

**The weak spot is f108v before 7.** Here they jointly got only one of four `cc` cases. On f111r before 7 they jointly got all four. Tiles 3 and 14 drew confident shared errors, 13 and 30 tentative shared errors. Their sole disagreement, tile 22, concerned a possible upper link with space below. Both readers mentioned the faint or close endpoints in 5, 13, 16, 26 and 30. Neither abstained.

## A close comparison within rows

![Two matched pairs before 8 in opposite orders. The tick above each low curve pair gives its test tile and GC group.](pairs.jpg)

On f108v.3, GC puts `ehC89` earlier than `ehcc89`. On f111r.11 they occur side by side in the reverse order. Both readers got all four right. This comparison emerged in the audit. They saw the small individual crops, with the surrounding rows withheld. The match concerns a graphical convention in one transcription. It leaves the original sign identity, number of strokes and writing order open. The earlier [contact constraint](../../LIVING_DISCOVERY_REGISTER/TEXT.md#t07) stands separately.

## How the test was run

The [eight earlier examples](../../INDEPENDENT_ASSESSMENT_02_03/evidence/lowcurves.tsv) became a [labelled guide](guide.jpg). None entered the score. Two AI readers worked separately from the same [instructions](read.txt) and [shuffled](set1.jpg) [crops](set2.jpg). They were taught the proposed visual cue. The guide associated A with a visible link (GC `C`) and B with separation (GC `cc`). Page, line, transcription, answer key and quotas were withheld. The preparer knew the codes and centred a fixed 68 × 36 native pixel window by eye, then enlarged it fourfold. Parts of neighbouring ink remain visible. The readers shared a model and training examples. This tests guided classification.

The [census](census.csv) found 608 literal matches of `h(C|cc)[78]9` on 86 pages with at least one match in GC2a-n. Holding `h` and the final `9` fixed limits immediate variation. Only f108v and f111r had at least four examples in every cell. Both had at least six. The first four per cell on each page in corpus order gave 32 sites on 22 lines. These two facing pages share sheet T6 and hand assignment 3. [Previous work on f111r.29](../../CONTINUATION_08/marks/README.md) examined the final group on a line used here. The new target there is earlier in the row. The sites are new to the eight-case comparison. The pages have prior exposure.

The [plan](plan.md) and [checksums](before.sha256) were fixed before reader release. For each following digit each reader had to beat 8/16 overall and 4/8 separately for each code. The two also had to be right together on more than 8/16. An always-A or always-B response gets 8/16. Lowercase choices count as tentative votes and question marks as misses. Agreement requires two matching votes. [Raw calls](calls.txt) · [Individual outcomes](responses.csv) · [All splits](counts.csv)

For scale, hold each reader pair together and reassign four A and four B keys on each page within each context. Of 4,900 possible keys per context, 15 before 7 and 25 before 8 give at least as many jointly correct responses. This comparison assumes the sites are exchangeable within each page and context. First occurrences cluster on particular rows, and the two readers share the same images. The exercise supplies no independent estimate for other sheets.

## A separate image check

The guide suggests asking how dark the connection is. In a 19 × 29 pixel box centred on each native crop, raise the grayscale threshold until pixels strictly below it connect the left edge to the right, allowing diagonal steps. A lower threshold means a darker crossing. On the eight training examples this reproduces all eight previous diagonal thresholds despite replacing hand-set seed points with whole edges.

In all cross-class pairings on the same page before the same digit, `C` had a darker crossing in **28/32 before 7** and **31/32 before 8**. Widths of 15 and 23 pixels gave the same counts. The five reversals matter. On f108v, tile 14 (`cc`) connects at 133 while tile 31 (`C`) needs 161. Ordering by this measure alone cannot recover every code. These pairings reuse observations. This is an exploratory check outside the reader plan. Page colour, local ink density and centre placement can influence it. [Thresholds](bridge.csv) · [Pair counts](comparisons.csv)

## Audit

Run in a copy of this directory with Python 3, Pillow and DejaVu Sans. Use the project v1 transliteration pack and Step 4a v0.6 JSONL. The numbered ZIPs are the canonical project copies of [Yale Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046), parts 8, 9, 12 and 13. Keep [sources.csv](sources.csv) for comparison before rebuilding. [Native training coordinates](training.csv) and [test centres](centres.csv) use the upper left origin. In the [key](key.csv), rank counts matches per page, class and digit. Offset is the zero-based start of the matching `h` in the raw GC row text after its locus and leading spaces.

```sh
python -B score.py PACK STEP4A
python -B bridge.py ZIP_DIRECTORY
python -B plates.py ZIP_DIRECTORY
sha256sum -c before.sha256
```

[Scoring and selection](score.py) · [Native image check](bridge.py) · [Reader plates](plates.py) · [Original register](../../LIVING_DISCOVERY_REGISTER/TEXT.md#t07)
