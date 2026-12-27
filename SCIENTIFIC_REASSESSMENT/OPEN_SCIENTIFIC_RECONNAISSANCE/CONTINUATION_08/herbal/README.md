# The two sides of f18

**The first two rows of f18v led back to the other side of the same leaf.** At the beginning of two more lines on f18r, a divided opening ending in `r` has a shorter counterpart ending in `y` elsewhere. The two new comparisons reach different pages. Neither supplies a copied continuation.

![Four pairs at the same scan pixel scale](openings.jpg)

## H02 · Which gap changes?

The first tick marks the gap before the second group on f18 and the corresponding position on the other page. The second tick marks the gap after the compared passage. These are projected gaps across the bodies of the signs in original Yale pixels. The arrows in the table describe comparisons in left-to-right table order only.

| f18, ZL | Counterpart, ZL | Internal gap | Following gap |
|---|---|---:|---:|
| f18v.1 `told.shor` | f21v.1 `toldshy` | 30 → 9 | 35 → 40 |
| f18v.2 `qoeees.or` | f21v.2 `oeeesoy` | 23 → 10 | 23 → 33 |
| f18r.6 `ychy.kchor` | f16r.2 `ychykchy` | 17 → 8 | 41 → 57 |
| f18r.10 `dar.shor` | f106v.19 `darshy` | 38 → 17 | 34 → 39 |

The internal gap is tighter on the right in every pair across all 16 [image settings](gaps.csv), also after scaling each line by the height of one nearby `o`. The following gap goes the other way under 15, 16, 12 and 16 settings respectively in raw pixels. This weakens simple uniform resizing. **There is no reliable one-for-one redistribution.** Different signs face one another at the second gap. No independent right limit fixes the available length. No claim about a meaning or a writer making edits follows.

The two versos and f16r and f18r are coded Herbal A, hand 1. Their sheets are C4 for f21v, B1 for f16r and C2 for f18. The f106v comparison crosses to T4, hand 3, Currier B. This last case is instructive. RF reads `dar,shy`, IT reads `dar.shy` and GC prints a division too. The gap contrast survives even where both passages have editorial breaks. GC marks the f18r.6 division as uncertain, and IT reads `told.shar` on f18v.1. See [all five readings](readings.csv).

## How strongly does this depend on f18?

The [original opening pair](../../CONTINUATION_06/sheets/README.md) was known. The search was designed around it with no hidden outcome. In 3,885 ZL P0 lines, 3,394 have an all-lowercase first field. Take the first two whole lowercase dot-separated fields before a drawing. Require the second to have at least two letters and end in `r`. Join the fields, drop the final `r` or `or`, optionally drop a leading `q` before `o`, and keep at least five characters. Seek this stem plus **one** letter as a complete first group on another page ID. These operations describe transcriptions. They are not proposed historical rules. In particular, the second row on f18v needs a different operation from the first.

Of 473 eligible starts, seven are on f18. [Thirteen matches](twins.csv) result, seven ending in `y` and six in `l`. Four of the seven `y` matches use f18 on the split side. Both known verso examples helped set the rule. All comparisons with f18 were measured after these matches had been selected by editorial spacing. Hence physical agreement with the selected gap direction is partly built in. The next gap was inspected during exploration.

| Split position in ZL | Counterpart may start | f18 source positions with a match to y | All source positions with a match to y |
|---|---|---:|---:|
| Row opening | At row opening | 4/7 | 7/473 |
| Later | At row opening | 0/12 | 12/2,410 |
| Row opening | Anywhere | 4/7 | 19/473 |
| Later | Anywhere | 0/12 | 66/2,410 |

[Count each qualifying source position once](position.csv). Later includes starts after drawings. No pair crosses a drawing. Different page IDs can share a sheet. This is a possible local opening habit. The matching counterparts may also owe much to the familiar endings available elsewhere.

- [Other final letters](rivals.csv) give rivals. Replacing the split-side `r` criterion with `l` gives 13/496 and with `s` gives 1/71. No f18 source qualifies in the latter comparison. Without `shor` two of five `r` matches are on f18. Keeping every initial `q` leaves three of six there.
- [Changing the minimum stem](sensitivity.csv) from five to seven leaves just one match. [Other EVA files](robustness.csv) give three of seven in each RF version and two of eight in IT. Only f18r.6 and f18v.2 survive on the split side across these four files. GC has a different alphabet. These are multiple encodings of the same ink.
- Removing f18 altogether eliminates the seed observations and both newly measured extensions. No statistical discovery probability, causal sheet effect or general transformation is warranted.

## H05 and S08 · Two checks on an attractive connection

On C2, f23v.6 also begins with a group followed by `shor`. Among [22 ZL starts](shor.csv) with that second group, only `told.shor` and `dar.shor` yield the corresponding single group ending in `shy` at the start of a row elsewhere. No `tsholshy` opening appears. In [five initial occurrences of tshol](tshol.csv), only the two f23 rows reach whole `okol` before a drawing on that row. The distant f11r and f50r starts do not supply that return. The f23 pair remains inseparable from a common leaf and row number. Paragraph classification is not used for this check.

Follow f18v.2 to its [end](../../CONTINUATION_02/terminals/README.md). It also supplied the double `qokchy` and the `y.s.g` comparison. At the body of the writing the [gap before s](endings.csv) is 22 columns on both f18v.2 and f21r.9 at the displayed setting. Extend the top of the band by 25 pixels and the figures become **22 and 11**. The larger curl on f21r projects leftward above the body. Matching a single projected gap would conceal that difference. Neither this measurement nor the preceding-row reach isolates a sheet effect.

**Decision.** Keep H02, H05 and S08 open. The r/y pattern is a new conditional observation. Check the gap after the opening against matched neighbouring handwriting in an independently chosen passage before attributing it to spacing policy. The three failed forecasts in [H06](../../LIVING_DISCOVERY_REGISTER/HERBAL.md#h06) remain misses.

## Replay

Run `python measure.py TIFF_DIRECTORY PACK.txt` here with Python, Pillow, NumPy, DejaVu Sans, the [native pack](../../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) and the six [Yale TIFFs](hashes.txt) named with their numeric IDs before .tif. The script includes all crop coordinates in unrotated full-scan pixels. For each chosen split count columns between the nearest qualifying columns on each side in a 25-pixel-high band. Displayed values use original luminance ≤155 and three qualifying pixels per column. Also vary cutoff 135–165 by tens, two or three pixels and raw versus 3×3 median. The scale check uses the vertical range of occupied rows in an adjacent oval box. Pigment noise or nearby strokes can enlarge it. The f18v.1 reference alone spans 23–40 pixels, so the scale check has limited precision. The plate is an illustration and is not the measurement input. Positions, bands and rule choices were made with the writing visible. The linked files permit replay, not blind replication.
