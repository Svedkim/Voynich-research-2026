# Four passage witnesses

**All four changes occur at an edge of the compared passage.** None has an unchanged whole group on each side of the join. Exactness means agreement within a transcription after joining the indicated pair and retaining all other group boundaries. A dot records a separator, a comma a doubtful separator, and `/` an ordinary line turn at an existing group boundary. The turn itself is never the gap being joined. RF expanded and reduced are two representations of RF. The five readings concern the same ink.

| Pair and physical sheets | Status in the saved search | Reading that gives the match | What changes |
| --- | --- | --- | --- |
| 1 · f75v.46–47 / f80v.31 · M-1 / M-5 | Discovery pair. Both sheets excluded. Its shorter nested window repeats the same event. | ZL and IT · `olchedy / qokain.olshey.qokain` vs `ol.chedy.qokain.olshey.qokain` | 4 vs 5, first group. Turn **after** `olchedy` on f75v only. |
| 2 · f79v.8 / f81r.12 · M-5 / M-4 | Additional ZL and IT pair. Excluded because f79v shares f80v’s sheet. | ZL, IT and reduced RF · `tedyol.sheedy.qokeey` vs `tedy.ol.sheedy.qokeey` | 3 vs 4, first group. Both within lines. |
| 3 · f99v.34 / f81r.5 · S-1 / M-4 | Outside both discovery sheets. Found only in the later IT census. | IT · `ol.ol.olaiin` vs `ol.ol.ol.aiin` | 3 vs 4, final group. Both within lines. |
| 4 · f111r.4–5 / f113r.43 · T-6 / T-4 | Outside both discovery sheets. Found in the later IT census, absent from ZL. Other readings support the comparison conditionally. | IT and both RF forms · `ar.al / saiin` vs `ar.al.s.aiin` | 3 vs 4, final group. Turn **before** `saiin` on f111r only. |

The IT search used the same manuscript after the ZL results and the first two witness checks. “Outside” denotes eligibility in that sensitivity analysis. Neither of the last two pairs confirms the primary four-versus-five comparison.

## Native variants and photographic observations

The distances below are the original readers’ approximate horizontal ink gaps in source pixels. Nearby spaces on the same row provide scale. The values come from selected examples and cannot define a general threshold.

**1 · A spacing contrast with additional character differences.** In expanded RF, f75v agrees with ZL but the matched span on f80v opens `@221;l.che@152;y`. Reduced RF gives `al.chedy` there. Both retain the three following groups. GC gives `oe1c69 / 4ohan.oe2cc9.4ohan` vs `Ae.1c79.4ohan.oe2c9.4ohan`, differing even in the later `oe2cc9` / `oe2c9`. Yale 1006209 and 1006219 show tight spacing at the right of f75v.46 and roughly 20–25 px on f80v.31. No drawing divides the target. The tail resumes at left on f75v.47.

**2 · A clear mid-line difference, sensitive to sign coding.** Expanded RF gives `te@152;yol.shee@152;@222;.qokeey` vs `tedy.ol.sheedy.qokeey`. GC gives `kc79oe.2cc7(.4ohC9` vs `kc89.oe.2cc89.4ohC9`. Both distinguish the opening and the next group. Yale 1006217 and 1006220 show roughly 7 vs 30 px before `ol`, the latter like neighboring spaces. No drawing intervenes.

**3 · The photographic comparison runs against the IT division.** ZL has `yoiin,ol.ol.olaiin` on f99v, with the doubtful preceding separator shown for context, and `ol.ol.olaiin` on f81r. Both join the final form. Both RF forms give `ol.ol.olaiin` vs `ol.ol.ol,aiin`. GC gives `oe.oe.oe,am` vs `oe.oe.oe.am`. The disputed gap is uncertain on opposite sides in RF and GC. Yale 1006247 and 1006220 show roughly 15–20 vs 7–11 px after the third `ol`. Both intervals are smaller than the preceding spaces between the repeated forms. IT splits at the smaller interval. ZL joins both. The separate f99v.31 label comparison is outside this pair.

**4 · A visible gap difference with a disputed preceding sign.** GC also matches after one join, `ay.ae / sam` vs `ay.ae.s.am`. ZL gives `ar.am / saiin` vs `ar.al.s.aiin`. The difference in `am` / `al` survives joining. Yale 1006266 shows a descender touching the terminal sign of f111r.4. The sign remains unresolved. On the next row the hooked initial and following strokes are about 5–7 px apart, against 19–21 px on f113r.43 (Yale 1006270), where nearby full spaces are about 22–35 px. The archived review records both terminal readings and both f113r divisions in Stolfi’s 1999 concordance. This is a previously documented variant.

## Source trail

- *Voynich Roles and Layout*, pp. 4–5 and companion ZIP. The following paths are relative to `roleround_nov24/` inside that archive.
- `spacing/lock.md`, `spacing/maximal_all.json`, `spacing/it_sensitivity.md` and `spacing/it_sensitivity.json` provide the rules, sheets, one-based locators, turns and overlap status. `spacing/source_witnesses.json` gives verbatim rows. Use those rows also for pair 3, which has no separate equality flag.
- `plates/README.md`, “Four photographic comparisons”, `plates/source_photographs.csv`, `plates/crop_manifest.csv` and `plates/spacing_strips/` preserve the observations, image identities, coordinates and crops. `evidence/constraint_review.md` records the concordance precedent.
- Retrospective check · `python check_witnesses.py Voynich_Roles_and_Layout_Evidence.zip` matched the ten specified rows in each of ZL3b-n, IT2a-n, RF1b-e, RF1b-er and GC2a-n against the archive’s hash-checked transliteration pack (50/50). It prints only the selected passages and the preceding f99v group for context. No census or image measurement was repeated.
