# A second row in the f23 comparison

**H05 extends to the end of the next row on both faces of f23.** After [the two row 6 openings](../../CONTINUATION_08/herbal/README.md) with `tshol` and later `okol`, row 7 ends in `ol.daiin.alg` on the recto and `sol.daiin.ylg` on the verso. The latter three groups occupy the stretch beyond the flower. The recto row runs uninterrupted. ZL, both RF versions and IT agree on both tails. GC gives `oe.8am.ae*` and `soe.8am.9e*`. These are readings of the same ink. The intervening groups differ.

![Row 7 on each face, at the same enlargement](tails.jpg)

The marks indicate where the search for ink begins. From recto to verso, the gap before `daiin` contracts from 36 to 21 scan columns and the gap after it grows from 16 to 33. Both directions hold in [48 paired measurements](gaps.csv). At the displayed setting the totals look remarkably close at 52 and 54. **Exact compensation fails.** Even with the central band fixed the difference in sums ranges from −1 to +21. The projected span of `daiin` itself grows from 121 to 144. The signs flanking it also change. The opposite movements resemble the f18 opening comparisons, but these cuts surround a different group and the scans lack a shared physical calibration.

## Does the connection survive controls?

- Of [five ZL P0 rows beginning with tshol](next.csv), f11r.1, f20v.5 and f50r.3 lack the next-row return. Among 3,885 P0 rows, 12 end in `lg`. The three with penultimate `daiin` are f23r.7, f23v.7 and **f23v.3**, where the last group is `qotcholg`. [Including lm](wide.csv) adds two rows, neither after `daiin`. The earlier occurrence on f23v allows local reuse without the opening.
- ZL places final `g` at rows 2, 3 and 7 on f23r and 2, 3, 7 and 9 on f23v. These are the only same-number literal `g/g` matches in [1,463 paired rows on 84 simple leaves](pairs.csv). Both f34.8 endings allow `[m:g]` in ZL, so permitting alternatives adds at least that rival. IT reads `m` on f23v.2 and .3. Allowing either letter yields many rivals, including f18.3 and .5. Matching row numbers indicates order only. In particular, f23r.3 ends a paragraph and f23v.3 continues one.
- Relax the search to **any** shared lowercase penultimate field and matching final two lowercase letters of the last field. With dots and drawing breaks as boundaries, f23.7 alone qualifies among 1,073 eligible ZL pairs. Splitting commas too adds f84.19 and f103.7. Other EVA files each give a rival. [Offsetting verso rows](variants.csv) by −2, −1, +1 and +2 yields 0, 1, 1 and 2 matches respectively under the original ZL rule. The criterion was chosen after inspection. The same-number count supplies little evidence of general alignment.

## S01 and H02

All three paired `g` rows run across a drawing break on the verso and none on the recto. Across [C2](sheets.csv), 6/17 rows with breaks and 11/29 without breaks end in `g` or `m`. C4 gives 0/2 and 0/42. Removing all interrupted rows therefore leaves the sheet contrast in place. A break is neither necessary nor sufficient. The four selected f18 split openings also divide by face. Both f18v examples end in `g`, neither f18r example does. A common opening-to-ending rule remains open. Local clustering and shared page history remain live explanations.

## Replay

Run `python measure.py TIFF_DIRECTORY PACK.txt` here with NumPy, Pillow, DejaVu Sans, the [native pack](../../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) and Yale 1006118.tif and 1006119.tif [as previously hashed](../../CONTINUATION_08/SCANS.sha256). Use exact P0 IDs, stripping comments and paragraph marks. Simple leaves have matching f-number-r/v IDs with at least one shared P0 number. The plate doubles original pixels. For measurement use original luminance ≤155 and at least three pixels per ink column in a 25-pixel band. Count blank columns between nearest qualifying columns on opposite sides of each cut. Vary cutoff 135–165 by tens, minimum two or three, raw or 3×3 median, centre or ±8 rows. Each band and cut was placed by eye.
