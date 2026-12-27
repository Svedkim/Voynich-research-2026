# Independent evidence review · Networks and overlapping passages

**Assessment.** Short approximate matches recur in overlapping positions. Their combined reach can far exceed the length of a passage with a single aligned partner. The same recorded groups contribute to several studies, sometimes in different roles.

## Four questions, four counting units

**06 · Can intermediate passages account for the differences between two endpoints?** The 37 starts are a subset of the 198. The 57 and 43 are complete components. Respectively, 45, 51 and 81 routes spend exactly the endpoint edit distance across successive four-group links. Only 20 of these 177 routes can coexist without reusing groups. The archive supplies a selection of 20 and a matching upper bound. Extending every passage together gives three successful five-group placements representing two distinct triples, sharing eight positions across f80r.35 and f77r.15. No complete route reaches six. Individual links can reach six, including 15886 extended to 15888.

See `P06/chains/README.md`, `P06/chains/routes.csv`, `P06/chains/joint_weights.csv` and `P06/chains/physical_extensions.csv`.

**07 · How far does f103r reach?** Within the 23 retained Quire 20 pages, lines 19, 36 and 50 together reach all 13 destinations of f103r through 23 four-group links. Requiring disjoint placements reduces their reach to five destinations, or nine using the whole page. Separately, requiring unchanged wording across four readings leaves 11 destinations for the three lines. Paragraphs admit equally long ascending and descending chains of five destinations. Of 5,040 arrangements of seven active paragraphs, 4,509 allow at least five ascending. The evidence supports concentrated reach. It supplies little leverage on an ordered preview.

See `S07/checks/contacts.csv`, `S07/three_lines.csv`, `S07/literal_summary.csv` and `S07/order/order.csv`.

**08 · How far do matches overlap?** Allowing approved line turns, 211 between-page Quire 20 matches yield 177 maximal alignments at fixed offsets. These form 197 overlapping pairs on 90 central spans. At most 30 pairs avoid group reuse across all roles. Including longer paths gives 98 spans, or 84 when recomputed within lines. Of 57 spans at least six groups long, only f111v.5 groups 5–10 has a full approximate partner, at f82v.8 groups 3–8.

See `O08/inventory/summary.csv`, `O08/paths/summary.csv` and `O08/full.csv`.

**09 · Does sliding return to the first component?** Of 11,019 within-line six-group opportunities, 143 have links at all three four-group starts. Five return after changing component. None shares one aligned partner across all three windows. One has a qualifying six-group partner under the longer allowance. For f80r.35 starting at group 3, alignment 12910 costs six overall, yet its last four cost five, above the four-edit limit. The separate alignment 15888 begins two groups later and passes all three windows.

The opposite returns on f80r.35 and f103r.19 persist across four readings at budget four. Their uniqueness varies. At budget three each visits three components. At five all six windows belong to one component. Removing just link 22987 preserves both returns but breaks the shared component pairing. Bridges 22987 and 22993 are overlapping views of alignment 22988 between f103r.19 and f103v.6.

See `R09/scan/summary.csv`, `R09/partners/summary.csv`, `R09/partners/comparison.csv`, `R09/readings/summary.csv`, `R09/choice/summary.csv`, `R09/choice/opposite_links.csv`, `P06/paired_shifts.csv` and `P06/whole_spans.csv`.

**Limits.** This review checked archive checksums and published tables. All four archives share byte-identical `input/groups.csv` and `input/pairs.csv`. Disjointness measures reuse. Neither disjoint placements nor repeated reporting establish independent replication. No experiment was rerun. These observations establish no sequence of production or page function.
