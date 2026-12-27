# Which joins carry the order signal?

**The clearest choice is where to put a q-initial group.** When the only difference is how endings `n,y` pair with beginnings `c,q`, Q20 has `n→c` and `y→q` in **102 of 107 exchanges across 80 lines**. The same pairing wins 82 of 94 outside Q20. With `o` in place of `q`, the preference for pairing `n` with `c` weakens considerably.

| Two joins on one side | Competing joins | Q20 recorded first pairing | Other sections recorded first pairing |
|---|---|---:|---:|
| n→o and y→q | n→q and y→o | 103/116 | 77/81 |
| n→c and y→q | n→q and y→c | 102/107 | 82/94 |
| n→c and y→o | n→o and y→c | 60/97 | 46/84 |

These are the three most frequent Q20 contrasts with four distinct cells after cancelling common joins. They were identified after scoring. Counts compare the two arrangements directly and require no convention for assigning credit. The biological section contributes 52/55 to the middle row, herbal 11/17, pharmaceutical 3/6. The pooled result should not be read as equally strong everywhere.

On f111r.41, in `raiin cheody qokechy qokeey okedy`, exchange **cheody** and **qokeey**. Both end in `y`, so the outgoing joins stay fixed. The recorded pairing of `n→c` and `y→q` wins. On f114v.22, in `qokaiin qotchey chockhy olkedy`, the same rule incorrectly swaps **qotchey** and **chockhy**. Two of the five misses come from this one line. Both examples were chosen after scoring.

## How the 71.883% breaks down

The Grey Mass rule reproduces **3,015 wins, 1,016 ties and 870 losses** on 4,901 Q20 exchanges. All 1,016 ties have identical join inventories after cancellation. Of the other 3,885 decisions, 2,583 involve just four distinct cells. Even here a single join never varies in isolation. A gain in one cell requires compensating changes elsewhere.

Each row below is one of the 183 joins that change in at least one comparison. Recorded and exchanged count comparisons in which that order has **more** instances of the join. A plus means the other five sheets favor a higher count relative to independent endings and beginnings. A minus means they favor fewer. These ten directions agree on all six training folds. Solo accuracy covers only the comparisons in those two columns. Credit divides the full 21.883 percentage points above half among all changing cells. Removal is the fall in the full score when just that cell is neutralized.

| Join | Direction | Recorded | Exchanged | Solo accuracy | Credit in points | Removal in points |
|---|:---:|---:|---:|---:|---:|---:|
| y→q | + | 1,111 | 223 | 83.3% | 2.57 | −0.16 |
| y→a | − | 37 | 317 | 89.5% | 1.52 | 0.73 |
| n→c | + | 723 | 292 | 71.2% | 1.31 | 0.45 |
| y→c | − | 354 | 790 | 69.1% | 1.21 | 0.18 |
| r→a | + | 332 | 70 | 82.6% | 1.18 | 0.22 |
| y→s | − | 168 | 464 | 73.4% | 1.09 | 0.69 |
| n→q | − | 188 | 600 | 76.1% | 1.04 | −0.06 |
| r→q | − | 101 | 366 | 78.4% | 0.95 | 0.35 |
| n→l | − | 38 | 293 | 88.5% | 0.91 | 0.31 |
| s→a | + | 122 | 3 | 97.6% | 0.65 | 0.37 |

**The most informative join is replaceable.** The full table scores 72.05% after neutralizing `y→q`. Only 76 decisions change. In the second contrast above the three other cells all support the same pairing. In contrast, the most exposed join, `y→o`, changes in 1,381 comparisons but scores only 58.0% on those and ranks 17th by credit. The rare `s→a` votes correctly in 122/125 and again in 142/154 outside Q20.

## How far does a short list get?

| Leading joins by Q20 credit | Share of excess | Only these | All others | Neither order gains any of these joins, n | Score on that subset |
|---:|---:|---:|---:|---:|---:|
| 1 | 11.7% | 59.06% | 72.05% | 3,567 | 67.20% |
| 5 | 35.6% | 64.52% | 69.19% | 2,154 | 61.28% |
| 10 | 56.8% | 67.54% | 64.59% | 1,664 | 57.39% |
| 20 | 78.0% | 70.50% | 59.31% | 1,154 | 50.87% |

The two ablations each retain all 4,901 trials. Their scores overlap and do not add. The last column changes the test population and includes all 1,016 compulsory ties. With 20 excluded, just 138 decisions remain, 79 right and 59 wrong. Near-half performance there mostly reflects how few differences remain.

The ranking above sees all six sheets. **Repeat selection inside training only** as an exploratory check. Hold out one sheet, rank joins using the other five in turn as one test and four training sheets, then fit counts on all five and test the held sheet. Nine joins enter every ten-cell list. The resulting ten score **67.17%**, ahead of the ten most exposed at **63.26%** on all six folds individually as well as in aggregate. Twenty give 69.83% versus 68.04%. The leading ten from the primary ranking also remain the same set under the alternative independence reference.

## What transfers?

Freeze the Q20 list and learn counts on Q20 alone to score every other section. The last column instead uses the earlier map's all-other-sheet training, including material in the target section.

| Test population | Exchanges | Ten from Q20 | All from Q20 | All other sheets |
|---|---:|---:|---:|---:|
| Outside Q20 | 7,078 | 63.05% | 67.04% | 68.00% |
| H, herbal | 2,280 | 57.35% | 62.17% | 63.93% |
| B, biological | 2,054 | 68.91% | 71.98% | 72.22% |
| P, pharmaceutical | 1,322 | 60.06% | 65.92% | 66.45% |
| T, text illustration code | 1,017 | 67.70% | 69.71% | 70.99% |
| S outside Q20 | 282 | 64.36% | 66.13% | 67.55% |
| A | 44 | 51.14% | 55.68% | 57.95% |
| C | 79 | 67.72% | 72.78% | 70.25% |

Reverse the test and counts entirely outside Q20 score **72.05%** on Q20. All ten primary joins receive positive credit outside Q20 in aggregate. The ten most exposed score 61.10% there. Within Q20 eight leading joins receive positive credit on every sheet. The exceptions are `n→c` and `y→c` on T-3, both slightly negative despite better-than-half solo votes.

Two effects separate H and B. The `y→q` count changes in 311/2,280 H exchanges and 702/2,054 B exchanges. Even when it changes, the solo vote is right 65.3% in H versus 88.6% in B. Other joins can fail locally. The Q20 preference for `n→s` ranks twelfth and succeeds on 232/285 B choices but 51/121 P choices. In P, `n→c` alone gets 132/256 yet its allocated contribution is −0.52 points. The solo and joint questions differ.

## Accounting and replay

[Design fixed before cell scoring](Design.md). Use normalized Step 4A literal characters. Split at drawings, which do not occur in Q20. Keep both ends of each stretch fixed and exchange each pair of distinct equal-length interior strings. The full score multiplies one plus training count over changed boundaries and gives half for ties. The map reproduces all eight original section win, tie and loss counts. The rows, opportunities and training folds overlap. All contrasts are descriptive, with no independent-trial uncertainty assumed. None determines the historical function of the space.

For each comparison, cancel common cell counts. Let the signed decision be +1, 0 or −1. Divide each add-one count by its expected count under independence, using the margins of the add-one 26 × 26 table. Margins are identical in both candidates, so the full decision is invariant. In a partial table set inactive ratios to one. For each cell average the change in decision when admitting that cell over every possible order of admission (Shapley credit). At most eight cells change. The script enumerates subsets with exact integer comparisons and weights in units of 1/840. Credits sum to the original signed decision on every exchange, including losses. Multiply aggregate credit by 50 / number of comparisons to obtain percentage points. The reference choice matters for partial tables and allocations. These values are one transparent accounting of shared evidence.

Run `python joins.py /path/to/01-voynich_step4a_line_records_v0.6.jsonl` with Python 3.10 or newer. An optional second argument sets the output directory. The script checks the input hash and both pooled benchmarks.

- [Totals](Totals.csv) and [all cell contributions](Cells.csv) use Q20 for the original folds, sensitivity for the second normalization, map for all other sheets, transfer for cross-section tests. Rest denotes all non-Q20 tests. The favored and disfavored fields count exposures under each training direction. Credit per exposure uses the exposed denominator.
- [Exchange ledger](ExchangeLedger.csv) records one-based Q20 positions, recorded minus exchanged multiplicities and exact credits scaled by 840. Two-letter codes give the preceding final and following initial in that order.
- [Concentration](Concentration.csv) includes both ranking rules and every ablation. [Nested selection](Nested.csv) and [four-cell contrasts](Contrasts.csv) are follow-up checks. Pairing 1 in the contrast file uses lexicographic order irrespective of fit. [Replay script](joins.py)
