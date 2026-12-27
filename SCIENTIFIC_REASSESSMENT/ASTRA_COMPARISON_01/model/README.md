# ASTRA 500–503 · What carries across a word boundary?

**The preceding ending strongly predicts whether a selected next word has a prefix. Most of the observed Currier B difference comes from plain `o`.** The count of frequent triples is close to what local adjacent pairs already predict. The apparent preference for a particular middle family in one frame weakens sharply when comparison stays on the same sheet.

## Manuscript measurements

We independently counted adjacent words and triples from both source files. For [500](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/experiments/500), the observed ZL B prefix difference after `n` versus `l` is 41.71 percentage points using the V1 selection and 40.93 with the V6 parser. The V1 selection excludes G2. V6 includes it, uses [Bouchard’s transcription rules](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/research/2026-12-26-debuts-de-ligne/debuts.py) and can admit a pair across a drawing interruption. These separate observed baselines are in [baseline500.tsv](baseline500.tsv).

[501–503](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/experiments/501-503) include G2 and treat drawing interruptions as barriers. Only within-line pairs whose second member fully matches `(qo|o)?[ktl][a-z]+` enter the denominator. Each difference below uses the same denominator for both prefixes within each ending. The sum uses unrounded numbers. This reproduces the [BTTP follow-up split](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/collaboration/bttp).

| Sample | Plain o | qo | Either prefix | Repeated triple occurrences | Frequent types | Exact expected frequent types |
|---|---:|---:|---:|---:|---:|---:|
| ZL B, split | +41.06 | +0.61 | +41.68 | 230 | 12 | 11.47 |
| IT B | +41.21 | −0.56 | +40.65 | 198 | 10 | 9.81 |
| ZL B, join | +36.21 | −2.05 | +34.16 | 139 | 5 | 7.31 |
| ZL B, break | +36.43 | −2.09 | +34.34 | 167 | 7 | 8.00 |
| ZL A, split | +6.63 | +6.44 | +13.07 | 46 | 0 | 2.31 |
| IT A | +4.23 | +6.61 | +10.84 | 40 | 0 | 2.75 |

Triples are contiguous windows. A repeated occurrence has at least one other exact match in that sample. A frequent type occurs at least three times. Across 16,649 ZL B windows, the [12 types](triples.tsv) account for [42 occurrences](windows.tsv) on 38 different lines. IT has 33 occurrences of those types. Only 32 match the original lines. For example, `ol shedy qokedy` occurs five times in each transcription but loses f78v.23 and gains f84r.18 in IT. Ignoring spaces recovers the letter string on 41 of the 42 source windows' lines. This allows matches inside longer groups.

## Two checks without simulation noise

1. **Frequent types.** Following `phase503/control.py`, shuffle the right neighbour of each eligible triple within page and middle word. The two sets of adjacent pairs in these windows are preserved, without reconstructing continuous lines. For left count m and right count k among n windows in a bin, the triple count is hypergeometric. Convolve the counts across pages and sum the probabilities of reaching three over all possible triples. This gives the exact expectation up to floating-point precision. ASTRA's 500-run means were 11.42 in ZL B and 9.892 in IT B. A near match in total counts leaves the identities and positions of the triples open. [All samples](totals.tsv) · [Prefix counts](prefix.tsv)
2. **Variable middle.** In Hands 2 and 3 in B, `shey … chedy` contains a member of `q?okai{1,2}n` in 6/8 cases. The `chey` frame has 0/10 in ZL and 0/9 in IT. Following `phase503/robust.py`, we condition on the final word and hand, optionally also sheet. For each final word, convolve the hypergeometric counts of family hits following `shey` across strata. Use the two-sided Fisher value to rank contrasts. Combine the independent ending-specific tails by taking one minus the product of their complements. The scan covers 37 endings in ZL and 39 in IT. At the observed threshold only `chedy` can be as extreme. The exact scan tails are 0.00142 and 0.00213 using hand alone. Adding sheet raises **both to 1/9**. Only M1, M5 and T6 permit changes in the `chedy` contrast. The probability of all their family hits falling after `shey` is 1/2 × 2/3 × 1/3. Joining ZL commas loses both examples on f75r.22 and raises the sheet-conditioned tail to 1/3. These calculations condition on the frame and family selected by ASTRA after inspection. Overlapping windows and untested alternative families limit inference. [Addresses](frames.tsv) · [Exact scans](exact_scan.tsv)

## What the source simulations establish

We verified the published summary rows, without rerunning third-party generators. In `phase502/summary.csv`, the separate-pool four-word model (group, 4, 10 per thousand) averaged 310.08 repeated triple occurrences over 12 runs versus 310 observed across A and B. Only 5 on average matched across A and B versus 39 observed. In `phase503/summary.csv`, the learnslot model (8, 3 per thousand) averaged 236.5 in B versus 230 observed. Within Hands 2 and 3 it averaged 85.17 and 88.83 versus 127 and 44. The within-hand counts require a repeat inside that same hand and do not partition the total.

The later [571 comparison](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/experiments/571-572/phase571) uses a different outcome, shared triple types per bath–star entry pair. Its `pairs.py` converts drawing interruptions to separators, allowing matches across them, and permutes right neighbours only in the starred entries. The published page-conditioned means of 28.38 and 22.85 concern that design. They cannot be substituted for the 503 expectations.

## Replay

Run `python check.py PATH_TO_PACK` with Python 3.10+ and `voynich_transliteration_corpus_pack_v1.txt`. Both input hashes must match ASTRA's `phase503/inputs.sha256`. The script writes its TSVs next to itself. The main parser uses P lines with A/B headers, inline hand changes and lowercase EVA fields. Other fields block windows. Commas separate fields in split mode, disappear in join mode and insert a barrier in break mode. Positions count barrier placeholders as fields and begin at one. IT gives identical results across these modes. In totals, B2 and B3 mean repetitions counted within those hands in B. The cross-Currier column counts occurrences whose type also exists in the other variety anywhere. The two transcriptions describe a single artifact.
