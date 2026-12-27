# Passage Networks 04 · Can adjacent pairs rebuild the 198-passage network?

**20 December 2026 · Exploratory structural comparison for review.** Preserving the order and frequency of adjacent pairs within each page, while rearranging longer sequences, often produces a network with branches, bridges and gradual routes. Among networks of comparable size, the manuscript’s 341 gradual routes are close to the median of 330. A large split that separates the two character classes perfectly is much harder to reproduce.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json) · [Network structure](../PASSAGE_NETWORKS_02/README.md) · [Gradual routes](../PASSAGE_NETWORKS_03/README.md) · [ASTRA comparison](../ASTRA_COMPARISON_01/README.md)

| File | What to inspect |
| --- | --- |
| [Six-page report](Voynich_198_Pair_Test.pdf) | The main results, sensitivity to the matching rule, a worked example and the joint comparison |
| [Interactive comparison](Voynich_198_Comparison.html) | Download the raw HTML and open locally. Compare the original with fixed-length draw 3,272 or variable-length draw 5,919. Choose **Remove both junctions** to recompute the connected pieces. |
| [Evidence and replay](Voynich_198_Pair_Evidence.zip) | All 21,496 simulation records, inputs, code, control definitions, audit tables, selected reconstructed texts, report and viewer |
| [SHA-256 checksums](SHA256SUMS) | Digests of the three files above |

## What a reconstruction must reproduce

The search begins afresh in each text. On the original transcription it recovered all 1,196 direct links across 18,168 eligible four-group starts. The largest connected component contains 198 passages and 325 links. Each direct comparison uses disjoint positions, with at most two character edits in each aligned group and four overall. A gradual route connects indirectly related endpoints without spending extra edits along the way.

Removing f84v.14 groups 5–8 leaves pieces of 138 and 59 passages. Every passage in the smaller piece contains `ch` or `sh` in group three. None in the larger piece do. We searched every single-passage deletion that left exactly two pieces and recorded the largest smaller side that met this condition, allowing either side to carry the marker.

| Result in one reconstruction | Variable fragment lengths | Fixed fragment lengths |
| --- | ---: | ---: |
| Reconstructions preserving directed pairs within page and hand | 9,999 | 9,999 |
| At least 198 passages | 530 | 425 |
| At least 198 passages, 325 links and 341 gradual routes | 305 | 225 |
| Clean group-three split with at least 59 on the smaller side, regardless of graph size | 2 | 11 |
| Both the three count thresholds and that split | 0 | 3 |

The variable-length control retains each starting form and the terminal counts. The fixed-length control retains every fragment length and boundary counts. Its returns share one intermediate arrangement and explore a restricted set of possibilities. The two series should be read separately. Additional comparisons use 999 sheet-and-hand pair reconstructions and 499 page-and-hand frequency shuffles that break pairs.

## How close was the closest-looking example?

Fixed-length draw 3,272 has 198 passages, 340 links, 45 branches, 81 bridges and 349 gradual routes. Its two crossing links end at two occurrences with identical text. In the manuscript they end at different texts on f111v. The simulated junction reads `ychedy qokedy okedy qokeey`. This wording occurs at f103r.4 groups 1–4 with one partner in the manuscript. One extra allowed edit lets it connect to f41r.7 without passing through f84v.14. We selected the example after examining the results. The displayed layout separates the marker classes for clarity.

None of the 19,998 page-pair reconstructions fell within 25% of all thirteen chosen measurements at once. This exploratory tolerance also left roughly one in five pooled targets without a close neighbour when each was used as the reference in turn. The matching rule itself excludes 7,918 of 8,179 possible cross-class comparisons on third-position distance alone. The result depends on the marker, threshold, size criterion and choice of measurements. It establishes no historical mechanism or meaning.

The work reuses the ZL3b-n group table from Passage Networks 02 and 03. The ASTRA comparison motivated the local pair control. The study counts shifted contacts with other components without tracing them. The **37/57/43 investigation remains separate**. The approved v9.0 corpus is unchanged.

## Verify and replay

Download the three files and SHA256SUMS together. The archive includes the source data needed for an offline replay. See `PairTest/README.md` for software versions, seeds, sampling limits, table definitions and verification details. Use a fresh extraction because the replay rewrites generated outputs.

```sh
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_198_Pair_Evidence.zip extracted
cd extracted/PairTest
sha256sum -c SHA256SUMS
bash replay.sh
```

For a short audit, start with `events.tsv`, `rare.tsv`, `closeness.tsv` and `neighbours.tsv`. Two full simulation passes produced identical sorted draw and summary tables. The viewer’s interactive logic passed the included Node.js checks. Browser layout was not independently verified.
