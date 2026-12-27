# Where the flowers divide the writing

**Two separate questions have different answers.** The writing on f23v occupies space directly above the broad side petals. A vertical strip left empty for the whole width of the flower is untenable. But the local distance across an interruption cannot be read off the width of the blue paint alone. Even the two flowers on f23r give different results across the same pair of rows.

![Estimated text edges on five pages of Yale MS 408](flowers.jpg)

## A change one can check on the page

Follow f23v down from row 3 to row 4. The last sign before the flower retreats about 234 original pixels. The first sign on the far side moves about 182 pixels farther right. **Both sides move**, leaving about 416 more pixels between them. The narrow upper petal has given way to two lateral ones. The row 3 endpoints at x = 1800 and 1898 both fall well inside the row 4 blue extent, which reaches at least as far as x = 1582 and 2046 under every tested setting. At the nominal setting the exposed blue span also grows by 416 pixels. This numerical equality disappears with other settings. The large widening persists.

| Crossing | Rows | Facing text edges, distance in pixels | Blue span, nominal pixels |
|---|---|---:|---:|
| f18r, large head | 1 → 2 → 3 | 552 → 584 → 574 | 445 → 500 → 493 |
| f23r, left flower | 9 → 10 | 118 → 249 | 14 → 157 |
| f23r, right flower | 9 → 10 | 235 → 250 | 154 → 95 |
| f23v, upper | 3 → 4 | 98 → 514 | 53 → 469 |
| f23v, lower | 6 → 7 | 358 → 332 | 221 → 293 |

- On f23r, the interruption at the **left** flower grows by about 131 pixels. At the **right** one it changes by only about 15. Perturb every hand-picked x by up to 10 pixels in the least favourable way and the left change still exceeds the right by at least 36. The left flower sits lower. A single horizontal stretch of the entire row would also fail here. The right flower's blue span is very sensitive to the band used.
- On f23v, the repeated final `daiin` in `okol.daiin` and `qokol.daiin` reaches roughly 33 pixels farther right on row 7. The far-side start shifts by only about 7. Blue widens by at least 61 pixels across the ranges tested, while the text gap **nominally narrows** by 26. Its sign is sensitive to the hand picks. Even allowing ±10 per endpoint, the gap can increase by at most 14. A constant allowance added to blue width fails. The unpainted outlines, rays, stems and room for the next sign all matter as possible alternatives.
- The broad head on f18r is compatible with a much steadier division. On C4, f20v.7 and f21v.4 have just one crossing each, about 273 and 77 pixels. Both have writing beyond the tip. Neither permits a within-flower change test. On f20r and f21r the text blocks end above the plants. On f18v the text lies alongside the flower. None of those three pages has a ZL P0 drawing split.

## The same forms at different landmarks

![The two herbal occurrences of qokeees underlined in their rows](qokeees.jpg)

The two C2 occurrences of `qokeees` survive a change from **one continuous run to three runs**. On f18v.6 the form is well to the right of the head. On f23r.9 it lies between heads. Neither is the first or last group of its uninterrupted run.

**A precise-looking coincidence depends on the transcription.** Add the [third occurrence](../../LIVING_DISCOVERY_REGISTER/PLANTS.md#p02), f113r.35. Count from one again after each `<->` and use only dots to divide each run. All three occurrences are now third in ZL.

| Count from each run's start | f18v.6 | f23r.9 | f113r.35 |
|---|---:|---:|---:|
| ZL, dots | 3 | 3 | 3 |
| ZL, dots and commas | 4 | 3 | 7 |
| RF, dots, both versions | 4 | 3 | 4 |
| IT, dots | 4 | 3 | 5 |

RF and IT divide `qotor,chor` with a dot and also subdivide the complex opening on f113r. Without resetting at the flower the f23r ZL rank becomes fifth. **Retain interior placement across all four EVA readings. Drop a fixed third position as a robust claim.** This was noticed after inspecting the rows. The multiple transcriptions read the same ink. Recreate [the counts](fields.csv) with `python fields.py /path/to/pack.txt > fields.csv` using the full text pack.

![Unmarked crop containing both dam endings in f23v row 8](dam.png)

One row below the second `daiin`, f23v.8 has `dam<->chor.olol.dam` in ZL. The first terminal reaches the blue tip. The second has a clear upper loop, where the first has no equally clear loop visible. **Keep the first as a contact case** if estimating letter heights or shape variation. Altered formation, obscuration and the precise boundary of the drawing remain unresolved. The visible image alone cannot order writing, outline and paint.

These comparisons weaken a literal copy of the layout around the repeated writing. A shared textual source, a shared broad page design or joint planning all remain possible. A proposed common cause for the f18v and f21v openings must also accommodate that the first two rows are uninterrupted on both pages despite the different positions of the flowers.

## How to check

Use Python 3 with Pillow, NumPy and DejaVu Sans. Run `python measure.py /path/to/TIFFs` here with the eight original [Yale Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046) scans named by [object ID](sources.sha256) or with the original filename prefixes, from canonical parts 02 and 03. [Code and picks](measure.py) and [all settings](edges.csv) reproduce the plates and distances. Positions are in native pixels from the upper left. Labels and breaks use the first (ZL) reading in the [project pack](../../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt).

I selected the blue flower interruptions after inspecting the images. This covers 16 of 21 ZL P0 breaks on the eight pages, counting both crossings on each of f23r.9 and .10. Exclusions are the small bud on f18r.7–8 and the foliage on f23v.9–11. The ticks are approximate manual horizontal limits of the facing signs, with y near the bodies. The ±10 stress is an assumption, without calibrated error. Distance includes all intervening matter. These are descriptive comparisons on two sheets with repeated use of the same drawings.

Within each specified crop, take a 3×3 median per channel. Count a column if at least four pixels have blue above green and blue minus red at least 12 in a band of ±25 pixels. Subtract the first qualifying x from the last. Repeat with half-heights 15, 25, 35 and thresholds 5, 12, 20 in all combinations. Blank denotes no qualifying column. A single column gives zero. This proxy misses much of f21v.4 and f23v.8, and sometimes misses f23r.9's left flower. Its usefulness depends on substantial exposed blue. The projected clearances in the CSV are arithmetic differences only.
