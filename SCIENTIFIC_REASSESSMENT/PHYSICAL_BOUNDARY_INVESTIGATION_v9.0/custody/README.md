# Form choice | Blinded capacity check

**At most 19 disjoint sets** can be formed from Step 4A herbal paragraph interiors outside quire A. This assumes any four matched rows can fill the four required cells. A requirement of 20 sets or more fails before any physical measurements. A lower requirement would still need independent verification. No choice or response was scored.

| Population | Quire A | Rows | Strata with ≥4 rows | Distinct sheets in those strata | Disjoint sets at most | Four on one page |
|---|---|---:|---:|---:|---:|---:|
| Herbal interiors | Reserved | 976 | 21 | 23 | 19 | 0 |
| All herbal roles | Reserved | 1,408 | 21 | 23 | 19 | 0 |
| Herbal interiors | Included | 1,108 | 23 | 26 | 21 | 0 |
| All herbal roles | Included | 1,602 | 23 | 26 | 21 | 0 |
| All Step 4A prose | Reserved | 3,768 | 256 | 39 | 253 | 22 |
| All Step 4A prose | Included | 3,986 | 258 | 42 | 255 | 22 |

The last column is a diagnostic. The v0.2 choice design allows crossing pages. Broader populations are checks only. Section and paragraph role remain exact in every row of this table.

## Why 19 is a ceiling

The 976 rows span 113 pages on 29 physical bifolios. Of 1,696 pooled sites in 1,451 strata, just 96 sites in 87 rows on 51 pages and 23 sheets belong to strata large enough for four rows. Twelve strata have four rows, seven have five, one has six and one has seven. Each supplies at most one set. Two strata together have only six distinct rows. Two other strata together have only seven. Each of those pairs must lose at least one set, since taking both requires eight rows. A feasible integer assignment reaches the remaining 19.

Every 19-set assignment uses 21–23 bifolios and 11–12 bases. One base always contributes five sets (26.3%). Five of the 12 candidate bases occur in multiple eligible strata. Only nine stratum–page combinations have two candidate rows and none have more. No stratum has four rows on a single bifolio. **Every possible set links physical sheets.** Sheet counts alone therefore overstate how much independent replication can be assumed.

## Scope and reproducibility

Step 4A v0.6 identifies the herbal section by `illustration_code=H`. All 1,602 H rows across 128 pages were available for the broad check. All Step 4A prose locus types are admitted. On all 707 indexed paragraphs, `paragraph_start` and `paragraph_end` coincide with the first and last row, and `paragraph_last` agrees with the latter. Interior rows have neither flag. The reservation removes all `quire_code=A` rows.

Every position from 2 onward, including the final one, is eligible for pooling when the transcribed group starts with `o` or `qo`. Remove the optional leading q immediately. Match the entire resulting base, preceding group's final EVA character, hand, illustration section, one-based ordinal and both paragraph flags. Each row can contribute at most once across all strata. No filter uses marked cuts, actual approach, illustration geometry, cue, reference availability, reading quality, width ordering or historical exposure. Each additional restriction can only remove matches under this fixed transcription. Real and imaginary assignments and room classes are unknown. The bound is specific to these row identities, readings and ordinals.

Run `python bounds.py path/to/01-voynich_step4a_line_records_v0.6.jsonl` with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0 as tested. The script checks the source SHA-256, assigns binary row–stratum incidences with at most one per row, and maximizes the sum of nonnegative integer set counts with exactly four incidences per set in each stratum. It verifies integer feasibility, optimality and the separate herbal conflict certificate. The script reads no images and emits no row IDs, spellings or alternative counts.

- [support.csv](support.csv) gives ceilings. Columns ending in `_ge4` count support before resolving overlaps. `sum_floor` sums the integer parts of stratum size divided by four. Extrema after `max_sets` are conditional on attaining that maximum and were calculated only for herbal populations.
- [base_clusters.csv](base_clusters.csv) gives anonymous primary base counts. Standalone maxima share rows across bases and cannot be added.
- [bounds.py](bounds.py) regenerates both tables.
