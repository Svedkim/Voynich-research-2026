# Methods, checks and replay

[Results and dispositions](README.md) · [Independent review](../../06_EXTERNAL_LITERATURE/JEFFTOPIA_REVIEW_2026-12-26/README.md) · [Earlier scoring rule](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/joins/Design.md) · [Earlier section map](../../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/map/Map.md)

## Scope

Kim commissioned an exploration of overlapping constraints. The [decision record](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) retains a targeted freeze. Only published calculations from Quire 20 are discussed. Before using any groups we excluded every record with quire code T and every record on physical bifolio M-1. These exclusions cover f108, f75v and f84r. No excluded sheet contributes training counts, test cases, controls or examples. Illustration code T in the results describes a text section outside quire T.

The [Step 4A](extract.py) source is the project copy of `voynich_step4a_line_records_v0.6.jsonl` with SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b`. Keep the supplied literal normalized characters, joined uncertain spaces, physical bifolio and drawing divisions. The 2,747 eligible lines give 17,212 ordinary joins on 43 sheets. Labels outside that source, other transliterations and the author’s private code are outside scope. Results use a different population and task from Jefftopia’s local predictive savings. Source records and prior work are pinned by the [starting revision](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-2f44d91b1b).

This is exposed material from earlier investigations. The choice of y → q came from those reports. The one-preference counterexample and restricted subsets motivated the new analysis. The finer score breakdowns, rank comparison, paired examples and shuffle controls are exploratory diagnostics. The second shuffle followed inspection of the first results. We did not select a best seed, tune a threshold, change the normalization or try alternate glyph families. No inferential claim uses thousands of overlapping swaps as independent trials.

## How one preference survives deletion

Count joins on every eligible sheet except the test sheet. Add one to each of the 676 lowercase character pairs. Score each order by multiplying its cell counts, cancelling unchanged factors. The possible orders have identical row and column totals because both ends of the stretch are fixed. Dividing each cell by its expectation under independent margins leaves the full decision unchanged. The earlier single-cell deletion sets one of these ratios to 1.

Collapse after smoothing. Let the rows be y and other endings, the columns q and other beginnings. Write the four counts in row order as `a,b,c,d`. The binary model has exactly one association, the odds ratio `O = ad/(bc)`. Let `k` denote recorded minus exchanged y → q count. Fixed margins force the four differences to be `k, −k, −k, k`. The binary score ratio is `O^k`. The y → q observed-to-expected ratio is `L = a(a+b+c+d)/((a+b)(a+c))`.

In every [training fold](training.csv), O > L > 1. Setting just the y → q ratio to one leaves `(O/L)^k`, with exactly the same sign relative to 1. For example the two rows (4,1) and (1,4) give O = 16 and L = 1.6. A one-step preference falls to 10 and still wins. In a parameterization using just the one odds coefficient, dropping it instead forces a tie. A partial deletion depends on how the model is written.

## Score files

[exchanges.csv](exchanges.csv) gives one-based positions within a line. Split at drawings and keep the first and last group of each stretch fixed. Enumerate all pairs of different equal-length interior groups, including neighbours. Compare the original with the exchange using exact rational arithmetic on the union of affected joins. Adjacent groups share a join, counted once. A positive sign is a win, zero a tie and negative a loss. The primary score is 100 × (wins + half ties) / exchanges. A strict exchange can still have y or q elsewhere, or on the opposite side of a space.

- `delta` is k. The unchanged set has k = 0. The stable set holds every affected y-ending or q-initial cell count constant. The strict set excludes any such affected join in either candidate. The invariant indicator means every cell count is the same for both orders.
- `numerator/denominator` gives the reduced full product ratio F. The five signs are those of F, `O^k`, `F/L^k`, `(O/L)^k` and `F/O^k` relative to 1. The final residual removes the fitted binary association multiplicatively. It still uses y-ending and q-initial cells and need not be statistically independent of the binary choice.
- [scores.csv](scores.csv) reports pooled, section and sheet counts for every model. The one-cell deletion changed 98 of 6,673 choices and reduced 67.37% to 67.22%. Removing the binary odds factor instead gave 65.26% overall and 73.17% on the 1,491 changing cases. The strict subset avoids both deletion conventions.
- [conditional.csv](conditional.csv) is a secondary ranking check. Orient F toward the order having more y → q. Within the same sheet and absolute k, compare its value when that order is recorded versus when it is exchanged. The area under the ROC curve counts the fraction correctly ranked, with half credit for equal scores. Across 36 usable sheet and magnitude combinations, 29 exceed 0.5. The equal-stratum mean is 0.666 and the comparison-weighted value 0.798. These pairings reuse observations heavily. The section version provides an alternative grouping. An empty value means only one outcome was available.

## Conditional shuffles

Both series use whole groups, original lengths, fixed endpoints and separate pools within each uninterrupted stretch. Each draw starts from the observed text. The changed training counts are recomputed excluding the evaluated sheet. All 999 draws per series are included. These are descriptive null comparisons under conditional interchangeability. Unmodelled positional roles or local group dependencies can also defeat them.

1. [Strict](shuffles.csv), seed 26122026. A movable position neither begins with q nor ends in y, has no preceding y ending and no following q beginning. Shuffle only among movable positions of equal length. All incident joins remain outside this family. Every join of the family stays at its original position. The count of nonidentical exchanges is fixed at 909, while particular group identities and ties can vary. Sorted scores at ranks 25 and 975 are 46.31% and 53.36%.
2. [Fixed flags](flags.csv), seed 26122027. Shuffle within classes defined by length, starts with q and ends with y. Every y → q occurrence and the value of k for every position pair remain fixed. Exchanges with nonzero k necessarily involve different classes, so all 1,491 are retained. The full model earns half credit on ties. Report correct reversals minus harmful reversals compared with the binary choice. Sorted gains at ranks 25 and 975 are −5 and +13. This second control preserves fewer detailed joins than the first.

## Replay

From this directory, use CPython 3.12.16 and the standard library. The [compact input](stretches.jsonl) records sheet, section, locus, zero-based stretch offset and group codes. Each code gives character length, first sign, last sign and an equality tag local to that combination within the stretch. This preserves equality tests without the full internal spelling.

```sh
sha256sum -c SHA256SUMS
python3 analyse.py stretches.jsonl replay
for f in *.csv; do cmp "$f" "replay/$f" || exit 1; done
```

The [analysis](analyse.py) reproduced every CSV byte for byte from the compact input. With the original project JSONL, [extract.py](extract.py) can regenerate the input. A [separate implementation](verify.py) multiplies counts over whole stretches and rebuilds each fold from the other sheets. It reproduced all six primary counts, including residual scoring on changed cases. The independent recount covers the observed scores only. It does not independently reproduce the shuffles.

```sh
python3 extract.py "$STEP4A" replay/stretches.jsonl
cmp stretches.jsonl replay/stretches.jsonl
python3 verify.py "$STEP4A"
```
