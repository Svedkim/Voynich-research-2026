# Exact recurrence · What does zero distinguish?

**The strict transcription contains no repeated five-token sequence within lines.** This fact has little power to choose among the eleven implementations. Even the two simplest token bags reproduced it in every saved draw.

## What was counted

Within each of the 3,986 retained ZL 3b ordinary lines, take contiguous windows of the given length. A line of length L contributes max(0, L − k + 1) opportunities at length k. Pool the resulting sequences over the manuscript. A type counts once if it appears at least twice, whether on the same line or different lines. Windows can overlap. No window spans a line break. The result is sensitive to tokenization and eligibility.

| Length | Windows | Distinct types | Types appearing twice or more | Highest count |
|---:|---:|---:|---:|---:|
| 2 | 28,066 | 24,616 | 1,720 | 27 |
| 3 | 24,085 | 23,983 | 95 | 3 |
| 4 | 20,161 | 20,160 | 1 | 2 |
| 5 | 16,383 | 16,383 | 0 | 1 |
| 6 | 12,857 | 12,857 | 0 | 1 |

The sole recurring four-token sequence is `ol shedy qokedy qokeedy`. The five- and six-token denominators use the corrected Step 4C inventory. NOV26-R119 preserves that earlier repair. Step 4D used three through five in its phrase score. Counts of distinct repeated types differ from counts of matching pairs or all tokens in repeated phrases.

## What the saved generators produced

All draws share the observed line lengths and therefore the same number of opportunities. The table gives the number of original draws yielding each count of **distinct repeated five-token types**. The intervals are the original empirical simulation percentiles. Fractional endpoints reflect interpolation across 30 draws.

| Implementation | Zero | One | Two | 2.5th–97.5th percentiles |
|---|---:|---:|---:|---:|
| Global bag, page bag, RZ and position, independent slots, dependent slots, hierarchical local, Pitman–Yor slots, boundary kernel, kernel with weak bigram | 30 each | 0 | 0 | [0, 0] each |
| Token bigram | 24 | 5 | 1 | [0, 1.275] |
| Plain copy and modify | 29 | 1 | 0 | [0, 0.275] |

**Zero lies inside all eleven ranges.** In nine cases it was the only outcome seen. These finite draws give no population certainty and no probability of historical intent. The copy proxy can reproduce scarcity even while deliberately reusing individual forms. There is no need to posit a five-token veto to account for this observation. The extra repeat-handling code in the dormant `full_hierarchical` branch was outside the tournament.

The **full phrase family** tells a different story. Ten implementations failed and the kernel with a weak bigram was partial. The five-token contribution to the family error was the excess of the 97.5th percentile over one, floored at zero. Even its largest value, 0.275, is below the match tolerance of one. Shorter sequences matter. The kernel generated 8.82 repeated trigram types per 10,000 windows against 39.44 observed. The token bigram generated 95.04 and averaged 6.2 recurring four-token types against one. Preserving the five-token observation cannot reverse those misses.

## A separate repeat deficit at line boundaries

These measurements compare **one token with the next**. They use different denominators from the phrase inventory.

| Comparison | Identical neighbors | What the comparison means |
|---|---:|---|
| Within the retained lines | 249/28,066 (0.887%) | Reference rate for both analyses |
| All successive retained lines on the same page | 6/3,782 (0.159%) | Step 4D and MGML1. 3,986 lines minus 204 page starts, including 503 paragraph crossings. Within divided by across is 5.59228. |
| Same paragraph only | 6/3,279 (0.183%) | Step 4A and NOV26-R110. Across minus within, original 95% bifolio interval −0.8673 to −0.5265 percentage points. |
| Same paragraph and adjacent in raw record | 6/3,240 | Existing sensitivity excludes 39 joins spanning 40 omitted loci. |

Fewer exact final-to-first repeats survive under these definitions. [Recovery 1-04](../1-04_Threshold_Misses/README.md) found too few such events to establish a trend with line length. The adjusted overlap of the next opening **anywhere** in the preceding line increased by 0.004075 per additional token across 3,229 boundaries, a different endpoint. The deficit constrains models at this scope. Neither the deficit nor the five-token zero identifies an intended prohibition. Neither rules out shorter dependencies, changed forms, line-spanning relations or semantic recurrence.

**Evidence.** Step 4C v0.8r1 `exact_phrase_inventory`, November audit ZIP `audit/package/grammar_local/local-results.json` → `phrase_counts`, Step 4D `corpus_metrics`, raw simulations and published metric and family tables. See NOV26-R110, R119, R121, R123–124. [Bounded readout](check_phrases.py) tabulates the archived July values. The original two copy-model streams have known replay limitations, detailed in the [tournament](tournament.md). No generator was run here.
