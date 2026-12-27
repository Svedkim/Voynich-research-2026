# Two page openings on different sheets

**Turn from f18v to f21v.** The top lines begin `told.shor` and `toldshy` in ZL. The next lines begin `qoeees.or` and `oeeesoy`. The second page supplied a surprise when we looked for the same group pairs on sheets C2 and C4. Both shared pairs fall on consecutive rows of f21v. They come from the two drawings previously associated with `qokeees`, one from each page.

[![Two shared pairs and the first two lines of f18v and f21v](comparison.jpg)](comparison.jpg)

## What the exact search found

C2 has 17 of 46 regular prose rows ending in `g` or `m` in ZL, C4 none of 44. The [earlier sheet comparison](../../CONTINUATION_03/sheets/README.md) explains the limits of those counts. We asked whether a passage crossing that contrast retained its form.

* **f18v.9 and f21v.2** share `qotchy.qokchy`. On f18v it sits between `okchor` and `ytol`. On f21v the flanks are `chody` and `choty`. The pair occurs five times in the [strict ZL search](other_hits.csv) across the pack.
* **f23r.9 and f21v.3** both end `daiin.dal`. On f23r the pair occupies the far side of the blue flower, on the same row as `qokeees`. On f21v it follows `qotol` without a drawing break. Six strict ZL occurrences include the two at these line ends. The [earlier assessment, p. 4](../../INDEPENDENT_ASSESSMENT_02_03/Assessment_02_03_reading_copy.pdf) already discussed f21v.3.

These are the only two shared two-group types between the 209 on C2 and 215 on C4 in ZL. Each matches once across the sheets. All five renderings give the same two correspondences under the strict rule. The number itself is unexceptional. The other quire 3 sheet pairs share one, three, two, five and six types respectively in C1/C2, C1/C3, C1/C4, C2/C3 and C3/C4 order.

**The sought longer control is missing.** Within quire 1 and separately within quire 3, no two distinct sheets share a strict three-group sequence in any of the five files. The two shared pairs on C2/C4 are separated on f21v and occur on different C2 pages. They cannot be joined into a passage. The last pair shows that one line ending survives a change of sheet and approach. It gives no direct instance of a writer adapting a sign to another sheet’s habits.

## What caught the eye afterwards

The two opening rows deserve comparison precisely because a group-by-group search misses them. The first six letters agree as `toldsh` if dots are closed. On the next line one must set aside the initial `q` on f18v as well as close a division to get `oeeeso`. Both second rows include `qokchy`. Their endings diverge, `s.g` on f18v and `tchol.daiin` on f21v. The [full readings](readings.csv) show that GC distinguishes the first-line details, `koe8.!oy` and `koe829`. Its second openings are `4ods.oy` and `odso9`. The extra initial sign and the spacing are visible on the photographs. No equivalence is assumed.

We checked how easily the **chosen** comparison could be repeated among 174 ZL page IDs with both .1 and .2 regular prose rows. For each of 14,796 cross-sheet pairs, count the common opening letters on each line and take the shorter count. Give every pair the same flexibility.

| Treatment | f18v / f21v, first and second | Best shorter count elsewhere |
|---|---|---:|
| Close dots, align both starts exactly | 6 and 0 | 3 |
| Close dots, allow one leading letter to be skipped on either copy of line two | 6 and 6 | 3 |
| Allow the same flexibility on line one too | 6 and 6 | 3 |
| Keep dots in place, allow the skip only on line two | 4 and 5 | 3 |

The gap between this example and the rest depends on a specific allowance chosen after looking. A common opening formula, local imitation, coincidences among familiar forms and different readings survive. The 14,796 comparisons reuse pages. The table gives no discovery probability. The row numbers, shared face of C2 and nearby curve sequences were all noticed with the writing visible. None provides an independent confirmation or an object identification.

## What if we let the resemblance begin anywhere near the start?

A second retrospective check removes dots and compares the longest shared contiguous stretch anywhere within the first 8, 10, 12 or 16 available alphanumeric characters of each corresponding line. As before, score the shorter of the two matches. Stop at the first mark other than a letter, digit or dot after removing the paragraph opening. Do this separately in each file. The span lengths were chosen after inspection.

* At eight characters f18v and f21v stand alone in ZL, both RF files and IT. GC gives four and four, tied with another pair. A GC character need not equal one EVA letter.
* At ten and twelve characters f32v and f54r tie them in ZL, sharing `odaiin` and `daiino`. At sixteen, f33r and f106r go ahead with `shdarsh` and `ytchedy`. Those rivals are transcription comparisons only.

The strongest description is a striking resemblance specifically **near the two starts**. A generic search for matching material anywhere in two lines is much less selective. Run `python -B sensitivity.py PACK` here for [all treatments](sensitivity.csv) and [high-scoring comparisons](rivals.csv). The latter retains scores at least four and at least the lower of the focal and best other score in each treatment.

## Replay

Run `python compare.py PACK TIFF_DIR` here with the project v1 pack, original numerically named [TIFFs](hashes.txt), Python, Pillow and DejaVu Sans. The code uses ZL quire and bifolium metadata, regular P0 lines, explicit dots and wholly ASCII alphanumeric groups, removing paragraph tags and stopping at line or drawing breaks. [Inventory](inventory.csv) distinguishes types and combinations of occurrences. [Locations](shared.csv) retain all ZL matches and the C2/C4 comparison in every rendering. Segment and group numbers begin at one. All five files describe the same manuscript.

For the [opening comparison](starts.csv) strip initial paragraph marks, read lowercase letters and dots up to the first other character, and count matching letters, with dots either removed or retained but uncounted. Allow at most one omitted initial letter on one member per eligible row. [Controls](controls.csv) lists all pairings reaching six letters on either line with the second-line allowance. Page IDs are editorial and need not correspond to complete physical pages. The photograph uses native crops with manually placed bars indicating group spans. Images courtesy of Beinecke Library, Yale, MS 408.
