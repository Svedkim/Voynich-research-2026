# Ordered survey centres and descriptive bounds

**Part 13 has 141 changes in 142 adjacent pairs on the same side.** The one repeated pair, D–D at positions 5–6 on f115r, divides that side into runs of five and eight. Alternation resumes at 6–7. Neither run reaches ten. This explains why a single repeated pair excludes all 13 markers on that side from the qualifying count.

The table uses the saved dotted (D) and plain (P) labels. A run is a maximal stretch of consecutive alternating labels on one side, split between equal neighbours. Singletons count as segments. P12-01 requires at least ten consecutive alternating left-margin stars aligned with new visual entries, starting either way. This recount takes survey eligibility as recorded. It does not recheck alignment. The [survey account](survey.md) covers selection, dependence and other attributes.

| Part | Side | Recorded order | Changes / pairs | Segment lengths | Qualifying markers |
|---|---|---|---:|---:|---:|
| 12 | f105r | `DDPDPDPDPD` | 8/9 | 1 + 9 | 0 |
| 13 | f111r | `DPDPDPDPDPDPDPDPD` | 16/16 | 17 | 17 |
| 13 | f111v | `DPDPDPDPDPDPDPDPDPD` | 18/18 | 19 | 19 |
| 13 | f112r | `DPDPDPDPDPDP` | 11/11 | 12 | 12 |
| 13 | f112v | `DPDPDPDPDPDPD` | 12/12 | 13 | 13 |
| 13 | f113r | `PDPDPDPDPDPDPDPD` | 15/15 | 16 | 16 |
| 13 | f113v | `DPDPDPDPDPDPDPD` | 14/14 | 15 | 15 |
| 13 | f114r | `DPDPDPDPDPDPD` | 12/12 | 13 | 13 |
| 13 | f114v | `PDPDPDPDPDPD` | 11/11 | 12 | 12 |
| 13 | f115r | `DPDPDDPDPDPDP` | 11/12 | 5 + 8 | 0 |
| 13 | f115v | `DPDPDPDPDPDPD` | 12/12 | 13 | 13 |
| 13 | f116r | `PDPDPDPDPD` | 9/9 | 10 | 10 |

## Limits of the count

**Retrospective arithmetic.** Each position above has exactly one saved centre label. The minimum and maximum therefore coincide for all displayed counts. In Part 13, 153 markers on 11 nonempty sides give 142 within-side pairs, **141–141** changes, **12–12** maximal segments, **10–10** qualifying runs and **140–140** qualifying markers. f116v has no markers. The ten joins between sides lie outside the rule. Only five change label. For the f105r string alone the bounds collapse to eight changes, two segments and zero qualifying runs.

These are bounds conditional on the record. They give no uncertainty interval for what a different observer might see. Ambiguous point counts and tail attributes provide no alternative centre assignments. The later reliability studies supply no permissible per-position alternatives for these strings. Neither D–D pair has been repaired.

**Part 12 completeness.** P12-F01 reports seven fully alternating sides covering 95 of 169 markers. Only the near-miss f105r has a literal string in the retrieved Part 12 record. The [register](order.csv) names the seven qualifying sides and flags unavailable sequences. Blank counts there mean unavailable. The combined **17 sides and 235/322 markers** follow by adding the two surveys' reported totals. No complete combined transition count or uncertainty range can be recovered from those totals.

## Reproduce

Use the source synthesis listed in the manifest as `Survey.json`. [check_order.py](check_order.py) reads the embedded Part 12 inventory, P12-F01 and P12-01, and the Part 13 `star_marker_inventory.page_sequences`. It checks the source hash, run lengths, violation ordinals, qualifying sides and totals. Ordinals count from one. The CSV identifies the second marker of each repeated pair.

```sh
python3 check_order.py Survey.json > order_check.csv
cmp order_check.csv order.csv
```
