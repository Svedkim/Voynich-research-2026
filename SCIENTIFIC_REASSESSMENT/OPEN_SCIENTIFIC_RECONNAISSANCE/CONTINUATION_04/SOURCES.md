# Sources and reproducibility

[Beinecke Library, Yale, MS 408](https://collections.library.yale.edu/catalog/2002046) · [Light Aries](https://collections.library.yale.edu/catalog/2002046?child_oid=1006202) · [f71v and f72r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203) · [TIFF hashes](hashes.txt)

Use the eight originals ending in 1006200.tif through 1006207.tif from part 08 of the author's canonical set in Dropbox at `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. Extract copies to one directory. The [native pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) has SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. Its five encodings of the same manuscript include two related RF renderings. Agreement is a check on editorial stability. It cannot multiply the number of witnesses.

The baseline is [the preceding commit](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-ae335e3955). We reused the [outer inventory and chosen occurrences](../rings/SECTOR.md), [Aries centres](../CONTINUATION_02/zodiac/README.md) and earlier Taurus comparisons. The screenshot motivated the question. All image measurements use the original scans. For the first pass we added approximate centres for Cancer and Sagittarius. Whole-scan x increases rightward and y downward. Angles increase clockwise from straight up. A strip samples x = cx + r sin θ, y = cy − r cos θ. Local radial scale differs across panels and polar views distort shapes. Bearings are descriptive. The recorded decimal places make the arithmetic inspectable.

## What was counted

- Each panel's outer running inscription uses the first ZL Cc row. Pairs of panels representing one sign count separately. The other 24 Cc rows and 299 Lz figure-label rows are inventoried separately. Unknown groups count as positions. First bracket alternatives are retained, dots divide groups and doubtful commas are joined. Outer structural braces are discarded. Lookups require the complete string unless explicitly labelled as prefix, edit or substring checks.
- The 16° flank comparisons use half-open intervals, lower edge included. [Outer marks](outer.csv) give hand-estimated initial sign positions on strips and include some context outside the three windows. Opening loops of the five original groups retain their earlier measured values. Other marks are approximate to roughly a degree or worse at creases. The transcription guides the observer. No blind identification of letter shapes or correction marks was attempted. The 2° shifts pertain to the seven other panels. We did not select the best shift.
- [The edit inventory](edits.csv) allows one insertion, deletion or substitution of a single romanized letter in an alphabetic group. [The substring inventory](sequence.csv) checks only ZL P0 and Cc rows for the literal letter run with intervening periods and commas allowed. It retains drawing interruptions and never joins rows, wraps circular endpoints or requires complete group boundaries. It records the first match per row. The f107 observations concern transcription only.
- The first inner pass used the panel centres. The small differences between the Cancer tables, up to a pixel on the same opening loop, come from separate picks in transformed and original images. The later three-panel comparison uses the native Cancer pick. In [the lower comparison](lower.jpg) the two following `aiin` starts are approximate centres of the initial a. Gemini uses the following o. All three lower details preserve the same pixel scale and vertical crop across panels.

## Independent local centres

Five AI assistants contributed. One checked Cancer, one checked the other inscriptions and labels, and a critic examined editorial cuts and near-spellings. Two additional readers received only requests to locate the three innermost circles on the original scan. They had no target reading or observed angles in their instructions. They could see the ink. Each chose a different fitting method. Shared imagery and model family limit independence.

1. Reader A sampled a local darkness peak approximately every 15° around a visually identified rule, fitting circles with robust loss. The inner rule was used on Dark Taurus and Gemini. Cancer's inner rule was faint, so the outer boundary of its innermost band was used. Leaving out successive quarter circles moved fitted coordinates at most 2.3 pixels.
2. Reader B placed 55, 53 and 47 points on small sign bodies around the three rings and fitted free ellipses with robust loss. Omitting successive 60° sectors changed a centre coordinate by at most 4.7 pixels. These displacements are sensitivity checks, without formal confidence limits.

The lead inspected the photographs, mapped outer starts, checked the Light Aries label, compared the two centre estimates, measured the lower openings and next groups, and ran the additional checks. Local fit comparisons were added after observing the lower resemblance. The alternative local centres projected onto Cancer's outer band illustrate sensitivity to the reference frame. Concentricity is not assumed. This work does not constitute independent human paleographic adjudication.

## Replay

Use Python 3, Pillow, NumPy, SciPy and DejaVu Sans. In a working copy of this directory with absolute paths assigned to TIFF and PACK, run the following. Use the full name of Yale image 1006203 for the Cancer script if the original filenames have changed.

```sh
python -B outer.py "$TIFF" "$PACK"
python -B controls.py "$TIFF" "$PACK"
python -B lower.py "$TIFF" "$PACK"
python -B cancer/cancer.py "$TIFF"/*1006203.tif "$PACK"
python -B inner/inner.py "$PACK" "$TIFF"
```

Run outer.py before controls.py. The supplied scripts contain the manual coordinates. They reproduce the sampling, counts and fitting calculations from those inputs. Plate bytes can depend on software and fonts. A second run in a clean working directory reproduced the 21 generated images, data tables and hash list byte for byte.
