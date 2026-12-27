# Mirrored endings and changes within a line

Independent structural counts against [Valery35’s ASTRA snapshot](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839). Upstream references are [experiments/review/stages.tsv, row 383](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/experiments/review/stages.tsv#L101) and [docs/studies/542.html through 548.html](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/studies). ZL and IT are two readings of one manuscript. All comparisons are exploratory.

## What repeats

The most consistent directional difference involves **d within repeated forms in the same line**. For each of chey, cheey, shey and sheey, allow d immediately before y. Compare first and last occurrences of each family on the same line, keeping ch/sh and the number of e fixed. A gain means the last form has d and the first lacks it.

| Scope | ZL gains / losses / same | IT gains / losses / same |
|---|---:|---:|
| Hand 2, all lines | 19 / 20 / 55 | 25 / 23 / 78 |
| Hand 3, all lines | 27 / 7 / 42 | 28 / 14 / 47 |
| Hand 2, excluding paragraph openers | 17 / 17 / 49 | 24 / 21 / 70 |
| Hand 3, excluding paragraph openers | 26 / 6 / 33 | 27 / 11 / 38 |

The first two rows reproduce 547. The last two are our extension. Excluding openers, six of seven Hand 3 sheets favor gains in ZL, with one tie. All seven favor gains in IT. Flipping the sign of each sheet’s net change independently, the two-sided fractions at least as extreme are 2/64 and 2/128. With openers included they are 2/32 and 2/64, as in ASTRA. This check assumes sign symmetry by sheet. Few sheets, exploratory selection, correlated transcription choices, line position and differences between sections prevent a general claim about scribal habits. These are separate within-hand summaries, not a formal test of the difference between hands.

**548 measures a different feature.** Take each family’s first occurrence per eligible line. In Hand 3, Quire 20, d is present on 74/95 opening observations versus 198/420 elsewhere in ZL and 81/109 versus 207/465 in IT. Hand 2 in the bathing quire gives 19/28 versus 342/511 and 26/40 versus 387/589. These four contrasts reproduce ASTRA. The directional imbalance above survives removal of the opening lines that show this elevated prevalence.

## What changes together

| Study | Independent check | Limit |
|---|---|---|
| 383 | f77r.35 `qokain sheedy qokaiin` and f80v.8 `qokaiin shedy qokain` reverse the outer forms. Middle e length follows the right i length in both. | One candidate pair in each reading. The archive note gives no addresses or full search rule. This reconstructs a compatible example. |
| 542 | f84v.12 and f76v.11 differ by one e in the second position of four. At f76v.7 and f108v.8, the final two positions of three gain an e together. | In the wider ot(e/ee)dy + qok(e/ee)dy search, equal e lengths occur in 9/14 ZL and 11/16 IT, dropping to 3/7 in both after excluding sheets 76/83 and 108/111. |
| 543 | Two short endings versus two long endings on different sheets retain the exact third form in 2/387 ZL and 6/511 IT comparisons. Changing only one length gives 10/1,802 and 17/2,502. | Both ZL hits reuse f84r.19 against f77r.11 and .14. Removing 77/82 gives 0/314 and 3/405. The two shared hits represent one distinct pair of triples. |
| 544 | Outside M1, M3 and T1, matching lengths precede 12/22 ZL and 11/20 IT occurrences of shedy. Overall, lengths match in 824/1,456 and 1,032/1,793 eligible windows. | No clear distinction. Unequal lengths precede 6/8 and 5/9 cheedy occurrences. |
| 545 | After a length gap of two, chedy follows in 2/13 ZL and 3/20 IT Hand 3 cases, versus 0/12 and 0/16 in Hand 2. | Sparse, selected after searching many continuations. ASTRA reports no surviving corrected association. |
| 546 | The fixed outer pair qol … qol includes chedy, shedy and sheedy. The frame qokaiin … qokeedy contains shedy at f77r.14, chedy at f83r.6 and f107v.35, and chey at f105r.8. | The last case broadens the comparison to dropping d. The final qokeedy at f105r.8 is also the first group of our Passage Networks 03 route 252 window on that line. Only one group overlaps. |

For 543, we also counted length changes in **opposite directions**. None of 195 ZL or 265 IT pairs retained an identical third word. Exact continuations are rare in all three comparisons. Zero here gives little evidence of a directional constraint. The test conditions on changes and measures retention of the third word. It cannot establish how often changes arise together.

## Reproduce

Run `python structural.py /path/to/voynich_transliteration_corpus_pack_v1.txt` with Python 3.9+ and the supplied pack. No external modules are required. Tables are replaced in the script directory.

- [Summary](summary.tsv), [anchor passages](anchors.tsv), [383 reversals](reversals.tsv), [543 comparisons](paired_changes.tsv), [alternate parses](paired_sensitivity.tsv) and [545–546 continuations](continuations.tsv) document the primary counts. [Within-line changes](within_line.tsv), [sheet sign checks](sheet_signs.tsv) and [first occurrences](first_per_line.tsv) support the d results.
- Read ZL3b-n and IT2a-n P loci. Keep commas inside forms, with a separate ZLsplit run at commas. Use literal lowercase EVA groups for eligible windows. Sheet = Q plus B from IVTFF. Follow inline hand switches on f115r. Paragraph openings use the current start or preceding end marker. For 548 require consecutive line numbers on the same page in the same hand. The denominators are family occurrences, not line counts.
- Primary parsing treats the drawing marker `<->` as a separator and leaves `<~>` inside the marked field. This choice was reconstructed from the published tallies. ZLhard and IThard break contiguous windows at both marks, counting the marker as one slot in those runs only. For 543 the parallel results then become 2/384 and 6/506. The within-line comparison spans the full numbered line, with a separate gap exclusion in the hard runs. Slots begin at 1.
- For 383 search Hand 2 line triples with unequal i counts in outer a(i…i)n forms, one to three i. Reverse exact outer forms and change e count in the same middle family with d status fixed. For 543–546 compare adjacent distinct bases, stripping the e run before terminal dy or i run in terminal a(i…i)n while retaining the ending class. Use lengths 1–2 for 543–544 and 1–3 for 545–546. For 543 pair windows on different sheets with identical ordered bases. One position can recur in many comparisons.
- The checks reproduce selected descriptive counts and the 547 sheet sign diagnostic. No manuscript image adjudication or full rerun of ASTRA’s permutation studies is implied.
