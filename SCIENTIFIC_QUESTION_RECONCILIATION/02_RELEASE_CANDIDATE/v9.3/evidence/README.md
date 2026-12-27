# Shared manuscript evidence for the Senior v9.3 candidate

An address index for the eleven investigations registered after v9.2. This records shared source material and helps trace results back to their tables. It grants no scientific or publication authority. All counts refer to selected main-reading material, so an empty result says nothing about appearances elsewhere.

## Four ways to find the same material

| Example | Record keys | How to read them |
|---|---|---|
| Exact M-1 pair | QM-49, QM-1739, M16-9, M16-12, N16-1717, IPR-901 | Six records from three studies use the very same two four-group spans on f75v.47 and f84r.22. The older catalogue labels the pair 10631. The retrieval key labels it 901. |
| Three occurrences on f75v.44 | O13-1 to O13-3, P15-75, P15-76 | The standard openings were 25, 25 and 4 px. Study 15 S02 revisited the last two sites in windows extending one character farther left. They overlap even though their complete span keys differ. |
| f108v.52 groups 3–6 | BLANK-8784, DONOR-16, CHAIN-1, C4-3 | The only positive inclusion among the clean historical blanks overlaps comparison arms and an observed corner. The ordered donor locations are f108v.33 group 8 and f108v.38 group 3. No fresh answer was constructed. |
| f113v to f82v | IPR-592, TEST-39, TEST-40 | A single direct pair was tested in two directions. Its graph support used other addresses in IPR-591 and IPR-1053. These preceding lines are a contextual dependency that a pure overlap filter cannot see. |

The last case illustrates a limit on interpretation. The 43 component contributes one support edge through f78r.40 and the 198 supplies another through f78r.24. They use distinct lines. Removing marked support in a separate diagnostic erased the path. A rank for an address, a link between faces and a repeated interval are different outcomes.

## Coverage and source keys

The 58,615 selected rows cover 3,593 of 3,986 retained lines. They include 54,890 distinct unordered collections of spans. A collection can be a single location, a comparison, a group of frame members or several arms. None of these totals estimates a number of independent trials. In particular, the large historical blank screen includes the locations of failures, and the IPR reference inventory includes exclusions.

| Study | Codes | Rows | Lines touched | Selection |
|---|---|---:|---:|---|
| Quire M | QM | 283 | 199 | Primary and strict maximal comparisons, including unassigned alternatives |
| 12 | X12, L12, S12, T12 | 1,607 | 744 | Exact spans from 16, long representatives, shortlist, continuation examples from 25 characters |
| 13 | S13, T13, O13 | 27 | 29 | Photographed shortlist, selected turn, olchedy cases |
| 14 | O14, X14, E14 | 37,761 | 3,260 | olchedy occurrences, selected exact spans and all edited winners |
| 15 | P15, E15 | 184 | 77 | Site probes including reuse, plus edited comparison pairs |
| 16 | M16, N16 | 546 | 324 | M-1 comparisons and local network representatives |
| f108 | N108, F108, T108 | 2,430 | 619 | Group, exact and long character comparisons, flanked doubles and turn checks |
| Missing Fourth | C4, FRAME | 687 | 729 | Observed A, B and C, plus all 684 qualifying within-line frames, three complete |
| Local placement | LOC, FIVE, WIN | 2,578 | 1,388 | Two-change inventory, selected five and placement cases |
| M-1 to f108 | REG, COPY, CHAIN, BLANK, DONOR | 11,240 | 2,830 | Regional links, exact triples, coordinated chain, historical blank screens and ordered donor assignments |
| IPR-1 | IPR, TEST | 1,272 | 802 | Entire 1,196-link reference key and 76 directions for its 38 strict test links |

The X14 extraction retains all main exact placements of 12 or more characters, all shorter same-line comparisons and all shorter pairs with exclusive cuts on both sides. The source contains 1,194,223 placements from seven characters. The shorter bulk rows outside these selections, repeated simulations and alternative readings remain in their archives. N108 includes the main group and exact modes and both approximate character modes at widths of 30 or greater. Sources.json identifies every member, its expanded hash, original row count and selection. Archives.json gives complete ZIP names, repository paths and hashes. The archive SHA-256 applies after joining any numbered parts.

## Use the address index

Python 3.10 or newer and its standard library suffice. Run these commands in the directory containing this file. The lookup needs no archive downloads.

```sh
python3 -B lookup.py --edge 901
python3 -B lookup.py --edge 592 --level covered
python3 -B lookup.py --at f75v.44@30-37 --series O13,O14,P15
python3 -B lookup.py --at f108v.52:3 --series CHAIN,BLANK,TEST
python3 -B lookup.py --reuse TEST-57
python3 -B lookup.py --source-id 10631 --series QM,M16 --json
python3 -B lookup.py --study passage-missing-fourth --series C4 --limit 0
```

Filters intersect. Add `--json` for the archive name, member, record number, group addresses and reference-edge sets. Add `--limit 0` for every hit. With `--at`, the optional `--photos` argument accepts the path of the companion Photographic_Observations.csv and lists every observation ID on that line. This is a same-line join only. For place-specific attribution compare the original placement, offset, scan and crop. Join by full study ID to review limitations and negative results. Do not assign a study-wide conclusion to each site individually.

## Data dictionary

- Groups.csv.gz lists all 31,830 eligible groups with stable zero-based IPR indices. A colon marks a one-based original group number. A span such as f75v.47@21-41 starts at zero-based character offset 21 and excludes offset 41. Coordinates refer to the main transliteration with spaces removed, including the original offset lengths before excluded text. Gaps in coverage are intentional. A plus sign links pieces crossing lines in an admitted turn. Characters are transcription positions and need not be independent glyphs or strokes.
- Records.csv.gz gives one row per selected source record. The record ID combines the series code and one-based source data row before filtering. A local source identifier is kept where available. P15 uses the original comparison, side and probe. Most records preserve endpoint order, while FRAME lists actual positions in A to D order with labels in the scope field. The source row defines the task, including its exclusions. A one-span P15 probe describes the surrounding placement. Its scope specifies the exact tested cut.
- Dependencies.csv.gz joins one-to-one on record. The groups column includes any clipped group. The first record with the same unordered list of full spans gives the same_locations key. Multiplicity of repeated spans is preserved. Uses counts source rows with that key. Studies counts distinct investigations. These fields do not imply that two measurements or criteria agree.
- The exact_edges field means that the two spans coincide exactly with the addresses of a four-group reference edge in either order. This includes modified pairs. The kind column of Edges.csv.gz distinguishes exact text from modified text. Covered_edges requires each endpoint to be contained in a different span in the record. Touch_edges requires just one shared transliteration character. Neither containment nor touch proves an aligned relationship, and two frame members need not have been compared directly. These three sets are nested.
- Edges.csv.gz preserves the IPR-1 split, sensitivity flags, costs and dependence identifiers. The component field merges linked material, shared groups and copied fours. The line_component and block fields additionally join shared lines. Any reading of the strict flag must also check part. The primary cohort requires part equal to test and strict equal to 1. The 37 is a subset of the 198, with 56 induced links and eight boundary links. Use within37 for the induced subset. Retain 57 and 43 as their own separate components. An edge ID is local to this key, and its ID can differ from earlier catalogues.
- Lines.json is keyed by all 3,986 retained lines, including unrepresented ones. Each line counts a source row at most once and gives per-series counts. Edges lists direct IPR addresses on the line. Shared_Evidence.json reports distinct lines, groups, character positions, span collections and two-span collections (pairs) by study and by series. Its 55 study-pair rows count set intersections, not matching trials. A shared edge in the touch column can be touched in two different places. Only the characters column requires actual overlap of character positions. Reused_records counts rows with a matching full span collection in at least one other study.

## Validation and reproducibility

The location tests in build.py confirm that all 686 X12 exact placements and all 517 L12 long comparisons recur in the selected Study 14 tables. The entire 14-pair shortlist was photographed in Study 13. All 12 E15 edited comparisons are also E14 winners. All nine distinct M16 links and all 36 four-group REG comparisons have IPR reference edges. The two-way TEST records collapse to 38 distinct edges. The tests check shared material. They do not independently validate transcription, intended grouping, historical identity or causation.

To reproduce the derived tables in a working copy, run `python3 -B build.py`. To audit source extraction first, put the eleven complete evidence ZIPs named in Archives.json in one directory, joining numbered files according to their published instructions. Run `python3 -B extract.py /path/to/archives`, then `python3 -B build.py`. The extractor also accepts the full repository path layout with joined archive files. It checks each ZIP hash, verifies group coordinates and compares mapped spans with the source text wherever included by that series. The scripts replace generated files in their own directory. Use Python assertions. Expanded CSV hashes are more portable than GZip container hashes across library versions.
