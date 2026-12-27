# Measurement and replay

[Findings](README.md) · [Epilectrik reconstruction](epi_review/README.md) · [Held-out checks](priorword/README.md) · [Checksums](SHA256SUMS) · [Replay log](verification.txt)

## Sign attribution

The analysis follows the [original reconstruction](../2026-12-27_SHEET_AND_DEPTH/hand1.py). We keep the original 95 Hand 1 herbal pages, 12 weighted focal sheets, 24 focal leaves and both readings. Currier B and the earlier frozen material are outside our new experiments. The manuscript data and prior findings are exposed. The attribution is an exploratory accounting of an already known statistic.

For each normalized spelling append opening and closing markers. For each adjacent pair g let Cₚ(g) be its occurrence count on page p, N(g) the total across the reference pages and m(w,g) its multiplicity in spelling w. On pages p and q its weighted shared count is Cₚ(g)Cq(g)/√N(g). The contribution for identical spellings is the sum over w of countₚ(w) countq(w) m(w,g)² /√N(g). Subtract this part for different spellings. Preserve the same partition in the paragraph-matched reference. Two independent implementations share one parser. [pairs.py](pairs.py) computes totals and subtracts identical terms. [check_pairs.py](check_pairs.py) directly counts other spellings at the leaf level. The [independent table](checked_pairs.csv) agrees within 1e−11 on 289 ZL and 275 IT rows for both terms.

Let A and B be the pooled partner observation and expectation, C and D the analogous neighbour totals across all spellings. Use the original pair-specific exclusions, position matching and harmonic weights. With subscript g referring to the different-spelling part for a single pair, its signed term is

    ((A_g − B_g)/B − (C_g − D_g)/D) / (C/D).

The partner and neighbour columns report these two components before subtraction. The ranking divides the difference by the sum of all different-spelling terms, approximately .05982 (ZL) and .05897 (IT). The sum over both identical and different contributions is R−1, where R = (A/B)/(C/D). The separate filtered ratio in sensitivity.csv is (A_diff/B_diff)/(C_diff/D_diff). It uses different denominators and should not be obtained by adding a percentage to one. The sheet-specific file allocates this same sum to focal sheets, with global denominators fixed. Other sheets can also enter as neighbours or references.

The omission runs rebuild all weights, references and neighbour sets. The first six remove entire contributing gatherings one at a time. The seventh removes A3 only, selected after inspecting contributions. Ranking minima, maxima and positive counts use only the first six. The earlier project synthesis discusses final m at a line ending. Here we measure group-final m inside lines. The information needed to show that those are the same mechanism is unavailable here.

Other filters were selected after inspection. Exclude the 30 most frequent normalized types, keep only the first occurrence of each normalized type per page, remove groups with particular endings or starts, or remove any group with one of final m, initial d or ch, ch–e or a–m. These exclusions change the text budget and reference weights. They test sensitivity. They are not additive causal estimates.

## Across a space

The [Phase 825 implementation](epi_review/rebuild.py) uses ZL and the original processing decisions. The [alternative reader](priorword/previous.py) reproduces the sheet reader’s normalized groups and also supplies unnormalized certain-boundary pairs on ZL and IT. The two treatments of initial q and the sequences involving i differ. Do not merge their denominators.

[link.py](link.py) partitions the pooled Phase 825 conditional information. Each row u of the contingency table is the pair of previous units (penultimate and final), with a separate one-unit case. Each column v is the following initial. For fixed final sign l, expected count E(u,v) is the row total times the total for (l,v) divided by the total for l. Sum

    n(u,v) log₂(n(u,v)/E(u,v)) / number of pairs

over nonempty cells. Recompute for every shuffle. Subtract the mean shuffled contribution to each row or column from the observed contribution. All relevant margins remain fixed. Summing by the previous final, previous tail or following initial gives three different partitions of the same quantity. Shares can exceed 100% or be negative. Do not add across partitions. Tail labels separated by a middle dot represent transcription units. The empty-set symbol denotes a missing penultimate unit. The upper fraction uses the original 1,000 draws with a plus-one adjustment. The main sum agrees with the independent entropy calculation to 1e−10 bits. A zero selected count means no support.

The signed share for y is descriptive. Among the 5,487 observations, 719 of the 1,063 potentially variable rows belong to that class. With length matched it has 215 of 333. A disproportionately large share of the excess is possible even without a unique role for y. Other groups may have much less opportunity to vary. Exclusion rows recompute from scratch, preserving the original eligibility and zone at each retained boundary. Removing a word never creates a new boundary across it.

[tails.py](tails.py) asks whether the number of following k initials differs for particular previous endings. We picked dy, ey and k after scoring the full set. Within each fixed page, opener status, pair zone and previous first/last unit, hold the number of k starts fixed. Some checks also fix exact previous length. With n observations of which k have that initial and m have the chosen ending, the conditional count has probability

    P(X = i) = choose(k,i) choose(n−k,m−i) / choose(n,m).

Convolve these distributions across groups, including deterministic counts. The all_y comparisons use all y endings. The head_to_head rows restrict the comparison to dy and ey, so their gains are equal and opposite. Movable counts include only groups with variation both in the selected ending and in the k outcome. Exact tails assume exchangeability within these groups. We report both directions without multiplicity correction after a broad search. These are leads, not confirmatory tests.

The alternative raw readers give 70/485 and 70/497 k starts after ey, against 6/264 and 6/276 after dy. Requiring both words to satisfy the interior filters yields 36/235 versus 2/115 in ZL and 38/246 versus 2/121 in IT. Shared manuscript material, possible word families, local runs and unequal lengths limit inference. Holding out a sheet during prediction does not turn an already inspected collection into an independent sample.

## Replay

Use Python 3.12 with NumPy 2.3.5 as tested. From this directory run

```sh
python3 -B replay.py /path/to/voynich_transliteration_corpus_pack_v1.txt ../2026-12-27_SHEET_AND_DEPTH
```

The [replay program](replay.py) requires the existing project pack and the prior study directory containing hand1.py and decomposition.csv. It builds all 18 tables in temporary space, checks the published values within absolute or relative tolerance 1e−9 and reconciles both full partitions with the previous study. The original input hash is enforced. No external transcription, model or private URL is republished. All author-reported generated-text numbers remain external. The project corpus and authority are unchanged.
