# r73 · What remains after balancing candidate size?

**An exact spelling inventory helped identify the correct physical block. The tested residual order score failed, including against shuffled queries.** Requiring the inventory to come from the other leaf of the sheet produced weaker positive tendencies that missed the frozen practical threshold.

## Stage 7C · Block recognition with equal context budgets

Each paragraph faced its own bifolio and a matched decoy. ZL was primary. RF was a second reading of the same material. The values below are equal-stratum macro accuracies except for the difference row. Positive pairs exceeded 0.50, or zero for a difference. The p values use the prespecified positive direction.

| Saved comparison | ZL | RF | Positive pairs of 17, ZL / RF | One-sided p, ZL / RF | Status |
|---|---:|---:|---:|---:|---|
| LENGTH_ONLY | 0.500000 | 0.500000 | — | — | Structural tie required by H0 |
| Residual adjacency | 0.234039 | 0.247410 | 1 / 1 | 0.99990845 / 0.99998474 | H1 failed |
| Within-line query shuffles | 0.251085 | 0.253133 | — | — | Paired comparator |
| Actual minus shuffled | −0.017047 | −0.005723 | 5 / 6 | 0.94647258 / 0.68094115 | Required advantage ≥0.050 |
| Exact-token inventory | **0.660152** | **0.666255** | 14 / 13 | 0.00339505 / 0.01753984 | H2 passed |
| Formal-family inventory | 0.777829 | 0.755872 | 15 / 14 | 0.00003815 / 0.00024414 | Descriptive secondary control |

### Construction and inference

- **Population.** 468 queries on 34 physical bifolios in 17 matched pairs. In B_B2, H_A1, H_B2 and S_B3 respectively there were 2, 10, 2 and 3 pairs with 65, 151, 30 and 222 queries. Each block had ≥5 paragraphs meeting the ≥3 ordinary lines and ≥20 strict ZL tokens rule. Pairing within stratum required equal eligible page counts, prioritized same quire and minimized standardized distance in paragraph count and log token count. No prior carrier outcomes entered pairing.
- **Candidate budget.** Remove the query paragraph from its own candidate. Each of five deterministic samples per candidate supplied four paragraphs, 64 within-line transitions one token apart and 48 two apart, selected by hash ranking. Inventory used both endpoints of these events, hence 224 slots with possible repeated positions. The fixed budget removes a size shortcut. It does not equate distinct types, all layout features or distance from the query. Text on the query leaf could still contribute.
- **Order.** For each candidate, average log conditional probability of the second item minus log marginal probability of that item over query transitions. Both use additive 0.5 smoothing with a common vocabulary across query and candidates per feature. Features were exact-token lags 1 and 2 and family lag 1. Each query had 64 saved within-line shuffles preserving token inventory, line lengths and paragraph format against unchanged candidate contexts. Across both readings there were 4,680 actual and 299,520 shuffled pairwise comparisons. No shuffles were generated in recovery.
- **Inventories.** Exact types used binary cosine, Jaccard and coverage of query occurrences. Families used count cosine, type Jaccard and negative Jensen–Shannon divergence. The frozen Step 4B family combines three-layer profile, soft/hard pattern and occupied-slot vectors across retained parses, with explicit unparsed values. A formal family need not be a historical category.
- **Weighting.** Each feature win earned one and ties earned half. Average the three wins over five samples, then count a query win above 0.50, loss below and half for a tie. Apply that decision separately to each shuffle before averaging the 64 outcomes. Average queries within bifolio, both bifolios equally within pair, pairs within stratum and strata equally. Inference used all 131,072 sign assignments on 17 pair effects, preserving those stratum weights.

The saved central 95% **null** ranges in ZL were [0.308173, 0.691827] for adjacency, [−0.020269, 0.020269] for its shuffle difference, [0.372071, 0.627929] for inventory and [0.312547, 0.687453] for families. These are reference distributions under sign flips. Neither 7C nor 7D supplied confidence intervals for the corresponding effects. Both used one-sided p = (1 + null count at least as large as observed) / (1 + assignment count).

**Frozen decisions.** H0 passed. H1 and H2 separately required ZL ≥0.580, ≥3/4 positive strata, ≥11/17 positive pairs and p <0.05. H1 also required a ZL gain over shuffling ≥0.050, positive in ≥3/4 strata with paired p <0.05, and positive RF accuracy above chance and RF gain. ZL had 0/4 positive adjacency strata, 1/4 positive gain strata and 4/4 positive inventory strata. Preserve `ADJACENCY_LEAD_NOT_SUSTAINED_AFTER_STRONGER_DISAMBIGUATION` and `H1_fail_H2_pass`. H2 was separately authorized regardless of H1.

The 14 same-quire pairs retained equal-pair exact inventory means of 0.611745 / 0.613415 (ZL / RF), family means of 0.743811 / 0.732280 and residual adjacency of 0.316843 / 0.287221. This secondary subset changes the weights and reuses observations. The strongly below-chance order score also occurred after shuffling. It supplies no basis for an inverse-order rule. A separate diagnostic of exact bigram coverage above shuffle showed a small authentic-minus-decoy margin (+0.001708 / +0.001743), with no promotion role.

## Stage 7D · Transfer to the other leaf

Both sides of the query folio were barred. The authentic candidate used only the opposite folio of its bifolio. The decoy used the corresponding opposite folio of an oriented same-quire, same-stratum pair, matched by folio paragraph and token counts. Of 40 blocks examined, 39 were eligible and 30 entered 15 pairs. The four strata in the order above contributed 2, 9, 1 and 3 pairs, with 52, 136, 16 and 222 queries. One pair therefore carried the H_B2 quarter of the macro.

Each of 426 queries had 16 deterministic replicates. Both candidates supplied two distinct eligible paragraphs with one 20-token window each, using common paragraphs and analogous relative window locations in ZL and RF. There were 6,816 replicates per reading and arm, 54,528 score rows in total. The co-primary scores used binary cosine, Jaccard, query type coverage, count cosine and one minus base-2 Jensen–Shannon divergence. **7D averaged feature wins directly**, with half for ties, averaging replicates per query, queries per folio, folios per bifolio, bifolios per pair, pairs per stratum and the four strata equally. The saved “accuracy” is a mean win fraction. 7C instead took a query winner. Changes in population, budgets, weighting and scoring preclude a common effect-size subtraction.

| Saved arm | ZL | RF | ZL positive pairs / 15 | ZL positive strata / 4 | ZL raw p / Holm p | Formal result |
|---|---:|---:|---:|---:|---:|---|
| H1 exact inventory | 0.554878 | 0.565174 | 10 | 3 | 0.02194147 / 0.02194147 | 0.025122 below gate |
| H1 family inventory | 0.576036 | 0.569731 | 14 | 4 | 0.00027465 / 0.00054930 | 0.003964 below gate |
| H2 families after exact matches removed | 0.563848 | 0.549406 | 15 | 4 | 0.00006103 / 0.00012207 | Inactive |
| H3 exact identity given shared families | 0.525409 | 0.516310 | 10 | 4 | 0.01406817 / 0.01406817 | Inactive and underpowered |

H0 passed. H1 required one co-primary arm to meet **all** conditions. ZL needed ≥0.580, ≥3/4 positive strata, ≥10/15 positive pairs and Holm-adjusted p <0.05 across the two arms (32,768 pair sign assignments). RF had to exceed 0.50 overall and in ≥3/4 strata (observed 4/4 exact and 3/4 family). RF family mapping had to reach 90% and reached 547,978/565,696 or 96.868%. Both arms missed only the practical threshold. Preserve `NO_CONTROLLED_CROSS_LEAF_REPERTOIRE_TRANSFER_ESTABLISHED_STOP_FORMAL_LOCALIZATION`.

The archived H2 and H3 diagnostics remained formally inactive. H2 required ≥10 residual query tokens and ≥16 matched-budget candidate tokens after removing exact overlaps. It retained 6,808 / 6,799 replicates in ZL / RF. H3 required ≥10 query occurrences from families present in both contexts and retained 2,558 / 3,140, below the 60% coverage gate in both readings. Unusable replicates contributed ties. Neither diagnostic rescues H1. The original positive directions constrain a zero-effect interpretation, while the size and spatial reach of any shared repertoire remain unresolved.

## Evidence pointers

7C used the earlier block material in a targeted follow-up. Its balanced comparison cannot activate 7B or explain the whole 7A classification. 7D likewise reuses manuscript material. A block may be recognizable from locally concentrated inventories even when transfer across its two leaves is weak.

- **7C.** Frozen preregistration and matched-pair manifest, 7C1 execution record, 7C2 implementation clarification and validation, 7C3 execution record, aggregation implementation, inference results, gate evaluation and stratum outcomes. 7C1 records four unavailable provenance references at generation time and exact reproduction of all 34 block paragraph counts and token totals from Step 4A. Corpus root `stage7c_length_balanced_adjacency_disambiguation_v0_1`.
- **7D.** Frozen preregistration, 7D2 implementation clarification and blinded score summary, 7D3 inference results, gate evaluation and stratum summary, 7D4 append-only synthesis and closeout report in the compendium merge bundle. Corpus root `stage7d_cross_leaf_repertoire_localization_v0_1`. These are saved results throughout, with no rescoring or new inference.
