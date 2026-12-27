# Which form goes where when the ends match?

**A modest prediction survives.** With both choices in hand, character pairs learned on other physical sheets favoured the recorded order 390 times, tied 60 and favoured the exchange 312 times. That is **55.12%** with half credit for ties. A rule using only the two characters facing across each space must tie on every trial. This experiment gives the reader the exact two candidate forms, both contexts and the rest of the row. It tests placement. It supplies no translation or direction of production.

Consider positions 5 and 6 on f103r.37. Within `qokshy qokeedy qokchdy chsky`, exchanging the two middle forms leaves the three facing pairs `y/q`, `y/q`, `y/c` unchanged. Neither order has any of its three exact adjacent pairs on other sheets. The two orders also have equal total edit distance along those spaces. The character score picks the recorded order even after removing training pairs involving either form. This is an illustration selected after scoring. The same rule makes many errors.

## What was fixed before scoring

The primary choice was the pooled score using offsets one through three from **each** side of a space. Count each of the nine directed character pairs separately by offset on all physical sheets except the test sheet. Count a missing character beyond the end as a special symbol. For each changed space add the nine natural logs of one plus the respective counts. Sum across the three affected spaces for adjacent competitors or four otherwise. Compare the original with the exchange. The marginal character counts and length sequence are identical in the alternatives. The nine features overlap and this score has no calibrated probability interpretation. Only the **difference** between orders requires changing interiors. Some of the consulted characters on neighbouring forms can themselves be outer characters.

Use strict Step 4A groups, splitting rows at every marked drawing. Freeze the ends of each stretch. Take every pair of interior positions with different strings of identical length, first and last EVA characters. Count overlapping exchanges and repeated occurrences. This gives **762 on 617 rows across 48 contributing physical sheets**. Q20 means quire T. Its 325 exchanges reproduce the Grey Mass whole-pair result exactly with its own training restriction. The earlier results and related edit tests were known. The primary score was fixed in this investigation before calculating it, with no independent preregistration or fresh corpus.

| Training source excluding test sheet | Test | Rule | Win / tie / loss | Score | Shuffles ≥ observed of 1,999 |
|---|---|---|---:|---:|---:|
| All | All | Nine offsets | 390 / 60 / 312 | 55.12% | 4 |
| All | Q20 | Nine offsets | 167 / 26 / 132 | 55.38% | 63 |
| All | Elsewhere | Nine offsets | 223 / 34 / 180 | 54.92% | 40 |
| Q20 | Q20 | Nine offsets | 155 / 26 / 144 | 51.69% | 550 |
| Q20 | Q20 | Exact whole pairs | 78 / 187 / 60 | 52.77% | 186 |
| All | All | Exact whole pairs | 228 / 354 / 180 | 53.15% | 38 |
| All | All | Penultimate to second character | 257 / 301 / 204 | 53.48% | 18 |
| None | All | Prefer smaller total edit distance | 278 / 268 / 216 | 54.07% | 5 |

The pooled primary score lies above the central 95% of refits, **46.33–53.67%**, with plus-one upper fraction **0.0025**. It exceeds half on 29 sheets, falls below on 17 and ties on two. Dropping each sheet's test contributions in turn gives 54.51–55.81%. Resampling contributing sheets gives a descriptive central 95% range of **52.18–58.36%**. Fits overlap across sheets. The range measures variation across blocks with predictions fixed, and is especially fragile among the six Q20 sheets.

A lower tie rate helps the character score. On decisions only, the character and whole-pair rules get 55.56% and 55.88% on different subsets. Paired sheet resampling gives a difference on **all** exchanges of +1.97 percentage points against whole pairs (−1.62 to +5.83) and +1.05 against distance (−2.70 to +5.12). The data do not establish that either competitor is inferior.

## What changes the reading?

- **Drawing boundaries and position.** Dropping all 24 tests from interrupted rows gives 55.49%. Requiring two groups on both outer sides of the exchanged span gives 56.44% on 388. When the two exchanged positions are themselves neighbours the score is just 51.16% on 215. Swaps farther apart touch more spaces and compare different contexts. These are overlapping diagnostic slices.
- **Unfamiliar combinations.** For 305 exchanges no affected whole pair in either order occurs in training. The character score is 56.39% (164 / 16 / 125). At least one entire candidate spelling is unseen on only 88 exchanges (46 / 7 / 35). Both are unseen on just 16 (8 / 0 / 8). Generalization to two genuinely unfamiliar spellings remains unresolved.
- **Removing candidate spellings deliberately.** Refit separately for each exchange after removing every training space touching either candidate, in either role. Fifteen predictions change. The score remains 54.99% (389 / 60 / 313). This checks direct reuse of the spellings. Many related forms remain. The test cases still have their original selection and frequency distribution.
- **Transferring across regions.** Training solely outside Q20 and testing Q20 gives 54.46%. Training solely on Q20 and testing elsewhere gives 49.89%. Training size and composition vary together. The Q20-only fit is a weak basis for a claim of universal transfer.
- **Local resemblance.** Simply preferring the smaller sum of Levenshtein distances gives 56.46% in Q20 and 52.29% elsewhere. As a post hoc challenge, preserve each stretch's observed sum of distances, sample uniformly among allowed occurrence arrangements, refit and score only exchanges preserving that sum. The grid gives 136 / 26 / 106 on 268 such exchanges, **55.60%**, with 69 of 1,999 refits at least as high. This narrow check leaves a possible residual. It controls neither the pattern of individual distances nor all ways of making nearby spellings similar.

## Null and replay

Randomly permute occurrences independently inside every eligible stretch bin, preserving multiplicities, length and both ends at every position. Do this simultaneously on all sheets and rebuild the count tables for each draw. Recompute all eligibility conditions including distinct strings and whole-pair support. In the distance challenge enumerate all combinations of bin permutations per stretch and keep the arrangements satisfying the additional sum constraint. The number of eligible comparisons can then vary. Compare rates. All tail counts are one-sided and unadjusted. The null concerns interchangeability under these constraints. It is no model of how the text was historically made.

Run in this directory with Python 3.12 and NumPy 2.3.5, replacing the input path as needed. Both scripts check the numbered input's digest. The second checks every observed pooled character decision independently with exact integer products.

```sh
python order.py /path/to/project_sources
python mask.py /path/to/project_sources
```

[Scores.csv](Scores.csv) contains subsets, refits and sheet resampling. [Sheets.csv](Sheets.csv) gives individual sheet counts. [Exchanges.csv](Exchanges.csv) gives one-based row positions, observed minus alternative log score and signs (+1 recorded, 0 tie, −1 exchanged). The Q20 training rows repeat the Q20 tests under different fits. [Mask.csv](Mask.csv) gives the candidate-removal and region-transfer decisions. [Paired.csv](Paired.csv) compares scores using the same 9,999 sheet resamples for both rules.

In the tables `grid` denotes all nine offsets. `depth2` uses the four offsets up to two positions per side. `inside_to_outer` uses left offsets 2 and 3 against right offset 1, and `outer_to_inside` reverses these depths. `slot` counts a whole form in the second, penultimate or remaining interior role. `one_edit` prefers more affected pairs at exactly one edit and `similar` prefers the smaller edit sum. `facing` is the invariant offset 1 on both sides. `unseen` counts the two candidate types absent from training. `known_pair` means at least one affected pair from either order is seen.
