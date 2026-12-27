# When does a close neighbour survive a change of order?

**New exploratory analysis of the archived Step 4A lines.** The two useful questions turn out to be different. Where do similar beginnings occur? Once those beginnings are in place, which of the available forms sits next to which? The manuscript can look ordinary on a pooled comparison and unusual on both of these more specific ones.

Here a group is one normalized strict ZL string. A one-edit pair differs by exactly one EVA character inserted, deleted or substituted. An exact repeat is separate. EVA characters need not be historical signs. No direction of production is implied.

## An example that links back to the original plant investigation

| Strict ZL | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| f18v.9 | okchor | **qotchy** | **qokchy** | ytol | doky | dy | | |
| f21v.2 | oeeesoy | qokchy | chody | **qotchy** | **qokchy** | choty | tchol | daiin |

Both bold pairs leave three groups, although their tails occupy different distances (H01). On f21v.2 the second, fourth and fifth groups have the same length, first and last characters. Randomly reassigning just those three occurrences gives three equally likely places for `qotchy`. In two cases positions 4 and 5 differ by one character. In only one do they give the specific ordered pair above. On f18v.9 the two forms can change places, but **the one-edit relation cannot disappear**. The original cross-sheet observation therefore supplies just one variable pair here. Selection of H01 prevents treating these fractions as discovery probabilities.

A second example, f13r.3, illustrates the more common contribution. Groups 7 and 8 read `ytshy ykchy`, followed by `kchy`. Swap the two y-initial forms. Every length, first and last character stays fixed. The one-character relationship at 8–9 disappears. This does not identify an added prefix. The raw row also has uncertain spacing earlier.

## From the page to the same line

The [earlier edge review](../SENIOR_GOBLIN_REVIEW_v9.0/Results_2026-12-16/edges/Edges.md) supplies the comparison population. Hold the left occurrence fixed. Compare it to right partners from other pairs of the same edge class on the page. Exclude every pair sharing either occurrence. Each focal pair contributes the fraction of available right partners that would match. A sum of these fractions is a descriptive expectation. It need not correspond to one simultaneous shuffle.

| Focal edge with an eligible donor | Pairs | Exact observed / expected | Exactly one edit observed / expected |
|---|---:|---:|---:|
| Ordinary within line | 27,314 | 245 / 192.70 | 880 / 657.63 |
| Across a drawing | 729 | 4 / 3.38 | 17 / 13.06 |
| Consecutive raw rows within paragraph | 3,240 | 6 / 8.24 | 45 / 32.12 |
| Ordinary, donors restricted to same row | 26,683 | 240 / 252.32 | 865 / 781.17 |

The within-row donor comparison changes the pool and slightly changes eligibility. At ordinary spaces the exact excess reverses and the one-edit excess shrinks. Forcing the same paragraph, first/interior/last roles of both members and the right partner's length gives 778 versus 701.26 over 22,292 ordinary pairs. At line turns only 27 versus 25.49 remain on 1,869 pairs under this restriction. The different populations cannot be subtracted to assign a causal share. [All variants](checks/Neighbors.csv) · [Page details](checks/By_page.csv)

## Keep every group on its own row

Take all 2,618 rows with at least six groups and no drawing interruption. Set aside each end group. That leaves 16,239 immediately adjacent interior pairs and 13,621 pairs with one intervening group. All five rows of the table use these same occurrences. Within each interior, permute the whole forms uniformly among positions meeting the specified rule. Within a bin each occurrence is used once. Duplicates retain their multiplicity.

| What stays in its original position | One-edit neighbours observed | Exact mean under rearrangement | Middle 95% of 4,999 rearrangements | One-edit pairs one place farther apart, observed / mean |
|---|---:|---:|---:|---:|
| Only the row ends | 574 | 543.58 | 507–581 | 493 / 455.28 |
| Every length | 574 | 569.97 | 541–600 | 493 / 473.52 |
| Length and last character | 574 | 559.28 | 537–581 | 493 / 488.83 |
| Length and first character | 574 | 544.31 | 527–561 | 493 / 505.46 |
| Length and both outer characters | 574 | 560.00 | 549–571 | 493 / 496.17 |

The predicted total need not move monotonically as more features are fixed. Each rule asks a different question. The rule preserving lengths alone almost reproduces the observed count. Yet it alters the arrangement of first characters. Keeping those first characters as well restricts the eligible exchanges to closer competitors and **lowers** the expected number of one-edit neighbours.

Under the length and first character rule only **402** pairs on 290 lines and 41 sheets can change their one-edit status. They supply **216 versus 186.31**. The other 15,837 sites contribute 358 guaranteed hits and guaranteed misses elsewhere. None of 4,999 rearrangements reached the observed total. In the analogous comparison one place farther apart, 140 of 335 variable sites match versus 152.46 expected. Four draws reached or exceeded the observed adjacent-minus-farther count difference. These are unadjusted diagnostics from an exploratory search.

- Removing all of quire C, including f18, f21 and f23, leaves 211 versus 182.14 on 394 variable adjacent sites. The excess also remains positive after leaving out each sheet separately.
- Requiring the entire raw ZL row body to equal the normalized tokens joined by periods gives 79 versus 65.70 on 139 such sites. This excludes many marked rows, including some for reasons unrelated to spacing. It does not validate the transcription.
- Currier A supplies 47 versus 38.03 and B supplies 166 versus 145.62. Five variable sites are unclassified. These are overlapping sensitivities.
- Fix both outer characters too. Only 161 sites on 118 lines and 31 sheets can change. They yield **99 versus 85**. Of the 14 excess pairs, 12.67 come from insertions or deletions, 1.33 from substitutions. Exact repeats are 165 versus 165.17 across all positions under the same rule. The prominent `t/k` substitution at f21v.2 illustrates a variable comparison, but it does little to explain this aggregate.

[All variable pairs under the two focal rules](checks/Variable.csv) · [Conditional means by population](checks/Interiors.csv) · [Rearrangement results](checks/Order.csv)

## The starts themselves have a different distribution

With each length fixed, the same first character recurs less than expected next door and more than expected one group farther away. Last characters give a similar pattern. Compare counts to the baseline for their own distance because there are fewer second neighbours.

| Comparison | Adjacent observed / mean | Difference per 1,000 | One intervening observed / mean | Difference per 1,000 |
|---|---:|---:|---:|---:|
| Same first | 3,080 / 3,189.68 | −6.75 | 2,769 / 2,691.01 | +5.73 |
| Same last | 5,130 / 5,220.41 | −5.57 | 4,458 / 4,365.82 | +6.77 |

The first-character contrast is concentrated in `q`, `s` and `c`, the last in `n` and `y`. Other letters sometimes run against it. Currier B supplies most of the contrast. In A, initial repeats at distance two are slightly below expectation. The distance-two minus distance-one difference of residual counts is positive on 34 of 50 sheets for initials and 30 for finals. The two observations overlap. Holding first characters as well as lengths brings adjacent last-character matches to 5,130 versus 5,133.97 expected. The reverse restriction leaves 3,080 versus 3,132.43 for initials. This asymmetry depends on which swaps remain available.

Split the interrupted rows at every drawing, again keeping only stretches with at least six groups and omitting both ends. Inside these stretches there are 195 versus 195.08 matching initials at 886 adjacent positions and 158 versus 152.07 at 648 second neighbours. Last characters give 245 versus 250.31 and 187 versus 184.09. This small, differently composed sample supplies weak leverage. **This is within stretches, not across the drawing.** [Returns by character, sheet, distance and sample](checks/Returns.csv)

### Does this require a rule reaching two places ahead?

No such rule is established. A preference for certain immediate transitions can itself yield a return two places later. Also, a fixed row inventory fixes the sum of matches over all distances. Deficits at one distance must reappear somewhere.

As a challenge, strip the interior to its initial-character sequence and, separately, its final-character sequence. Keep the starting letter and every directed adjacent transition count on that row. Enumerate distinct compatible strings with equal weight by counting completions recursively. This exactly conditions out a homogeneous first-order transition model for that letter sequence. The diagnostic gives up the length restriction and does not move complete forms. It is a different comparison.

| Distance-two return | Rows where count can vary | Observed | Conditional mean | SD under independent row rearrangements |
|---|---:|---:|---:|---:|
| Initials | 893 | 2,769 | 2,754.52 | 17.63 |
| Finals | 1,388 | 4,458 | 4,412.27 | 23.82 |

Little initial excess remains. The final residual merits caution and an independent check. Neither row establishes periodicity. [All conditional counts](checks/Trails.csv)

## Interpretation and limits

A model that captures the row vocabulary and length sequence can match the total number of nearby relatives while getting the arrangement of the beginnings wrong. A model handed the correct beginnings still has to assign the rest of each form. The manuscript's assignment yields more close neighbours than interchangeable completions under the stated constraints. Ordinary word combinations, pen habits, a local generator or a repeated underlying item could each contribute.

The analysis progressed from the page comparison to row restrictions, then to first and last characters, distances, subdivisions and transition counts **after inspecting results**. No independent transcription, new held-out manuscript, adjusted significance test or randomized historical mechanism is claimed. Conditional shuffle ranges describe hypothetical reorders of observed lines. They are not confidence intervals on the manuscript. [Replay notes](Replay.md)
