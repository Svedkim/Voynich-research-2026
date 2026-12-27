# How unusual was the overlap?

**r155 remains answered at the original exploratory scope.** The upper register and L1 share more exact phrases than any of the 82 comparison pairs. Their overlap also reaches many entries and lines. The location of the strongest match is less precise than the visible break at line 31.

## Adjacent passages

The original benchmark compared 30 consecutive logical lines with the next 15 in the Recipe/Stars section. Both halves vary across the 82 other pairs. It matches line counts. It does not match token counts or require a change in star use. Phrases never cross a logical line. Coverage is the proportion of distinct target types also found above.

| Measure | f116r 1–30 → 31–45 | Other 82 median | Other 82 range |
|---|---:|---:|---:|
| Shared token types | 46 | 32 | 20–41 |
| Target token-type coverage | 46/107 = 42.99% | 29.21% | 18.02–40.59% |
| Shared token types occurring ≤5 times in corpus | 1 | 1 | 0–5 |
| Shared bigram types | 8 | 2 | 0–7 |
| Target bigram-type coverage | 8/138 = 5.80% | 1.48% | 0–5.51% |
| Shared bigram types occurring ≤15 times | 8 | 1 | 0–6 |
| Rarity-weighted bigram overlap | 67.160 | 15.620 | 0–55.676 |
| Shared trigram types | 0 | 0 | 0–1 |

The distinction is strongest for exact pairs. Rare single forms and exact triples give ordinary counts. The target has 140 within-line adjacent positions (155 tokens across 15 lines), of which nine occurrences represent the eight shared bigram types. These are descriptive comparisons with overlapping passages.

The [separate paragraph comparisons](transitions.md) use different windows. Neither the 12 paragraphs nor the 82 comparison pairs count eligible final-star transitions.

## Holding one passage fixed

| Fixed passage | Candidate pool | Recorded outcome |
|---|---|---|
| L1 | 114 external consecutive ten-star-entry windows on f103r–f115v plus its own register | The register ranks first of 115 on the broad composite. Runner-up f111v.16–39 has 249 tokens against 319 locally, six shared bigrams against eight, and higher token TF–IDF cosine (0.44284 vs 0.41855). Other f111v windows lead the external phrase-only comparison. |
| Register, original reciprocal table | 709 contiguous 15-line targets excluding source overlap | L1 ranks first for raw, rare and rarity-weighted bigrams, second on bigram cosine, ninth on token cosine, 203rd on mean construction Jensen–Shannon divergence and 24th on the broad composite. |
| Register, corrected distribution comparison | 732 eligible 15-line targets including L1 | The enumeration audit restored one omitted terminal window on each of 23 sides. L1 remained **tied first** on the distribution composite and its key dimensions. |

The original reciprocal description names 732 candidates but records 709 scored. The later correction kept the scoring definitions. The broad similarity composite and the distribution composite measure different properties. The correction does not turn broad rank 24 into rank one. These are saved ranks. No new ordering was computed.

The five highest original bigram-cosine targets are overlapping f116r windows. Lines 32–46 share the same eight bigrams and rarity weight as 31–45 and score slightly higher on cosine (0.044668 vs 0.044503). That weakens precise localization. See the [bridge register](bridges.md) for frequencies and candidate-window support.

## Distribution and recombination

Seven entries contribute and seven L1 lines contain bridges. The effective count is 6.2403 entries. Three lines have links to multiple entries. **Only line 35 combines distinct bridge types from different entries.** Lines 39 and 40 each have just one bridge, `shey qokain`, shared with both S1 and S10. The [line 35 concordance](bridges.md) shows which fragments overlap.

In nine of ten saved single-entry omissions the distribution rank remains first, including three omissions of entries with no bridges. Omitting S3 reduces eight shared types to five and the weight to 40.527. The composite falls to second, rarity weight to 14th, while six entries and six lines still give first ranks for entry spread, effective diversity and line coverage. Magnitude depends more on S3 than breadth does.

The adversarial **all-star** f111v.5–34 → 35–49 pair was selected for that page's highest adjacent shared-bigram count. It has 33/108 shared token types, 7/127 shared bigram types, six rare, and contributions from seven entries. On f111v.49, the chain `qokain okain`, `okain chey`, `chey qokain` has matches in S9, S14 and S13 respectively. Multiple-entry recombination can occur without a visible transition to unstarred text.

### Construction features

A feature had to occur in exactly one source entry, recur in the target and meet the stated corpus-frequency ceiling. Step 4B fields were three-layer profile, prefix, midfix, suffix and soft/hard pattern. Literal identity and unifix were excluded. Each cell gives **f116r / f111v** for the two adjacent comparisons.

| Ceiling | Distinct features | Entries represented | Target lines hit | Lines linked to multiple entries |
|---:|---:|---:|---:|---:|
| 50 | 4 / 4 | 4 / 3 | 5 / 5 | 0 / 0 |
| 100 | 8 / 5 | 5 / 3 | 8 / 7 | 3 / 0 |
| 200 | 9 / 9 | 6 / 5 | 9 / 10 | 3 / 3 |
| 500 | 12 / 12 | 8 / 6 | 10 / 11 | 4 / 6 |

The multi-entry advantage at 100 disappears at 200 and reverses at 500. These were exploratory sensitivities. None was a frozen confirmation threshold.

### Retrospective arithmetic and sources

[check_bench.py](check_bench.py) reads only the five saved JSON files. Run `python3 check_bench.py SOURCE_DIRECTORY` with the aliases below. The following numerical identities recover the recorded values without assuming access to the generating code.

- Sum `ln(28067 / (1 + corpus count))` once per distinct shared pair. The 28,066 within-line positions come from v8.8.49 `positional_step4a_v0_6.inventory.primary.within_line_adjacent_pairs`. Dividing the natural-log scores 67.159808 and 55.675745 by ln 2 gives the diffusion file's 96.891122 and 80.323122. The scales describe the same comparisons.
- Divide each matching target occurrence equally across its matching entries. The nine hits allocate three to S3 and one to each other represented entry. With entry shares p, `exp(−Σ p ln p)` reproduces the effective counts for the full register and all ten omissions.
- `concord.json` supplies the fixed blocks. `bench.json` gives the adjacent summary and paragraph comparators. `diffusion.json` records bridge positions, construction sensitivities and the cohesive comparator. `specific.json` holds the original competitions. `mix.json` preserves the enumeration correction, distribution metrics and leave-one-entry-out table. These analyses reuse the discovery page.
