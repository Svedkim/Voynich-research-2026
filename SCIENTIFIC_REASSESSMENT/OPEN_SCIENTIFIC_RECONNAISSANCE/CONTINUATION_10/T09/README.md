# T09 · Two restorations support each other

**Overlap got 7 of 64 right. Ordinary neighbours got 3. Simply adding the two triple-context frequencies recovered 6 of the same 7.** The one extra success, `qokaiin` on f107v.35, draws on another scored answer. Excluding scored positions from training leaves overlap and the triple comparison with the same five hits.

This answers the [retrospective comparison](../../CONSOLIDATION_THROUGH_09/WORKLIST.md#t09). The 64 windows were selected for yielding one overlap answer. The answers and examples were published before this comparison. Success on fresh material remains unknown.

## What the rules could see

The [original code](../../CONTINUATION_05/audit.py) hides X in **A X C D**. Every method received the same mask and training corpus, with the target sheet removed. A sheet is the ZL quire and bifolium code. Counts use P0 prose within a row and on one side of a drawing break. Remove paragraph tags, split on dots and keep only windows of plain ASCII letters or digits. No splitting commas or joining across excluded groups. The question concerns agreement with ZL.

For overlap, require A Y C on a second sheet and Y C D on a third, all distinct. Of 12,978 quartets, 12,908 had no candidate, 64 had exactly one and [six had two](multiple.csv). **Only f82r.21 among the six included the recorded answer** (`qol` alongside `qokeey`). This accounts for the difference between eight supported observed quartets and seven correct single answers. All eight fields of every ZL row in the [published roster](../../CONTINUATION_05/predictions.csv) matched in order, including the supporting rows.

| Rule on the 64 single-answer masks | Correct sole choice | Ties | Same sole choice as overlap |
|---|---:|---:|---:|
| Overlap | 7 | 0 | 64 |
| Neighbours at all three visible positions | 3 | 0 | 20 |
| Immediate neighbours only | 1 | 1 | 21 |
| Two triple contexts, equal weight | 6 | 1 | 58 |
| Most frequent group elsewhere | 0 | 0 | 1 |

For ordinary neighbours, sum each candidate Y's shares of A Y among A • pairs, Y C among • C pairs and Y • D among • • D triples. Each • denotes any one clean group. The immediate control omits the last share. The triple comparison sums shares of A Y C among A • C and Y C D among • C D. A candidate can win on one side alone. Every vote counts occurrences.

No rule abstained on these 64. Neither tie contained the answer. Against ordinary neighbours, overlap alone succeeded six times, neighbours alone twice, both once and neither 55 times. Overlap missed 57, including `sheey` for `chod` on f18v.7. Its recovery of `cthor` on f15v.12 leaves the [earlier forecast miss](../../LIVING_DISCOVERY_REGISTER/TEXT.md#t09) intact.

## The single extra hit

| Mask | Correct X | Left support | Right support |
|---|---|---|---|
| f103v.6 · qoky **?** qokaiin chedy | shedy | f82v.29 | f107v.35 |
| f107v.35 · shedy **?** chedy qokeedy | qokaiin | f103v.6 | f83r.6 |

Both restorations use `shedy.qokaiin.chedy`. On f107v.35 the two shares for `qokaiin` sum to 1/11 + 1/7. The triple comparison chooses `okaiin` with 0/11 + 2/7. Only `qokaiin` occurs on both sides. The target sheet never trains its own prediction, yet each of these two answers enters the other's evidence. The left support on f82v.29 also includes a scored position.

[The planned check](PLAN.md) removes all 62 tested rows from training, keeping all 64 masks. Overlap abstains 20 times and gets five right, the triple rule gets the same five with nine ties, and neighbours get three. After tracing the reciprocal support, we also removed just training windows touching any of the 64 hidden positions. Overlap abstains 13 times, the triple rule ties seven times and both get those same five right. Neighbours get two. Missing contexts contribute no votes. These checks change training only. The visible clues of each original mask remain available, even where two masks share a row.

## Dependence on sheets and common groups

The 64 masks span 21 target sheets. f76r.29 and f107v.35 each supply two. Dropping any single target sheet's scores leaves overlap ahead of ordinary neighbours by 2–5 hits. A further [refit](refit.csv) drops each of 50 P0 sheet codes from training and scoring in turn, keeping surviving masks fixed. The lead is then 2–6 versus ordinary neighbours and 0–1 versus the triple comparison.

On the 12 masks with answers in the ten most frequent groups on other sheets, overlap trails neighbours 2 to 3. On the other 52 it leads 5 to 0. Widening the common set to the top 50 captures six overlap hits and all three neighbour hits in 32 masks. Only `cthor` ranks lower among the seven hits. Two answers never occur in training. The five successes common to all overlap runs are `cthor`, `chol`, `okal` and `cheey` twice. The apparent gain depends on the comparison rule and the frequency threshold.

## Replay

Run [compare.py](compare.py) with Python 3.10+ from this directory. The script verifies the [pack](../../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) digest and checks the original roster before scoring. The seven tables replayed byte for byte.

```sh
python3 -B compare.py "$PACK" ../../CONTINUATION_05/predictions.csv
```

[Mask scores](masks.csv) use one-based eligible ordinal, segment and quartet start within the segment, counting all dot fields. Blank predictions are abstentions. Spaces separate tied leaders. [Votes](votes.csv) list numerators and totals for answers and leaders. Frequency rank is one plus the number of strictly more frequent groups, with zero for unseen groups. [Summary](summary.csv) retains all masks in each subset and gives strict, fractional and any-tied-leader credit. Paired columns use strict credit. [Sheet totals](sheets.csv) report overlap minus comparator after removing each sheet's scores. [Support triples](supports.csv) identify intersecting mask ordinals. The runs are original training (`standard`), tested rows removed (`purged`) and hidden positions excluded (`positions`).
