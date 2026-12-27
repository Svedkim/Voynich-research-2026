# f101v.19 · Two ways to fit the same writing before the root

The [first report](../../spacing/passage.md) found the 66 versus 8 pixel change in `chor.or.choror`. **The new evidence is that the writing could have fitted with three ordinary spaces.** If the writer had already reached the second `r–o` site, however, there was too little room left to repeat the first wide gap while keeping the rest unchanged. Planning ahead and adjusting late have different consequences here.

[![The photographed line and a separate diagram testing equalized gaps](layout.jpg)](layout.jpg)

### What actually changes

In both copies the left edges of `ch` and the first `o` lie 71 pixels apart. The two tall hooked `r` signs before the measured gaps stand 69 and 70 pixels high. But the distance from the start of one `o` to the start of the next falls from 119 to 60. The contrast is local. The two clearly detached `o` bodies span 25 and 26 pixels, putting the internal gaps at roughly 2.6 and 0.3 such widths.

| Position | Nearest edges | Difference of extreme x coordinates | Least horizontal distance on a shared pixel row |
|---|---:|---:|---:|
| C · `chor.or` | 66.3 | 64 | 71 |
| Between copies | 37.1 | 37 | 38 |
| D · `choror` | 7.8 | 6 | 8 |

At D the `r` still stops short of the following `o`. Look also at the **opposite** junctions. Of the four successive `or` pairs, the outer two show separate bodies and the inner two show bridges at the main cutoff. The third bridge breaks at the darker cutoff of 120. This suggests variation in how the preceding `o` meets the foot of `r`. The photograph cannot establish pen lifts. No sign substitution is needed to describe the difference.

### How much could the drawing explain?

- **Keep the writing already in place through the first `r` of D.** Move the remaining `or.sy` right by 60 pixels to match C. The resulting 66.2 pixel gap puts the final `y` through the root. At the same height dark pixels first overlap after 25–27 pixels of travel across the three cutoffs. The collision at 60 persists with a five-pixel shift up or down. A narrower gap of about 30 pixels could just fit.
- **Keep the two ends in place.** Slide only the middle `or.chor` left 30 pixels. This gives 36.5, 37.1 and 36.3 pixels, with 21.9 pixels clear above the moved block and 26.0 below in the checked areas. The bottom diagram illustrates this deliberately chosen fit. It makes no claim about the writer calculating distances.

Thus a late squeeze is plausible if the drawing or a reserved area was already there. The endpoints alone cannot force the observed distribution. Neither the order of drawing and writing nor the direction in which the writer planned the line is established.

### Two further comparisons on the very same row

[![Eleven photographic details of r followed by o on f101v](comparisons.jpg)](comparisons.jpg)

**Before the fold**, A supplies another `or.or` inside `cheopor.or,ody`. It has a 39.3 pixel gap, well below C. ZL and IT have `cheopor.or`, RF has `cheop,or.or` and GC has `1coj.oy.oy`. They agree on the middle separator despite disagreement before it. B is the next edge at 26.0 pixels. Only ZL makes that separator uncertain.

**Beyond the roots**, E supplies a close `r–o` inside `orolodain` at 8.1 pixels, almost exactly D. Three rows down, I has `or.ol` at 53.8. The underlying four-character run `orol` therefore shows both spacings outside the immediate repeat. RF has `orolojain` and `or.ol`, GC `oyoeo&an` and `oy.oe`. The surroundings differ, from `okoraiin.orolodain` to `otal.or.ol.aiin` in ZL. Neither this pair nor the earlier `or.or` preserves a longer common passage.

The plate includes every literal `r[.,]?o` in ZL's f101v P0 lines, including overlaps and G, where expanded RF has `o@243;` and GC `oX`. Excluding C and D, the dotted sites range from 31.0 to 53.9 pixels, unchanged if G is excluded. There is **one** other undivided example. D looks ordinary beside that one, while C is the widest observed split. The editorial dots already depend on spacing. The five encodings overlap and the two RF renderings share a source.

The repeated sequence with its preserved initial scale is poor evidence for rigid visual duplication. Reuse with new grouping, two distinct constructions and changes of spacing during writing all remain viable. The strongest further comparison would be a recurrence with the same following text and a different amount of room before a visible obstacle.

### Sources and replay

Beinecke Rare Book and Manuscript Library, Yale, [MS 408](https://collections.library.yale.edu/catalog/2002046) · [1006250, left](https://collections.library.yale.edu/iiif/2/1006250/full/full/0/default.jpg) · [1006251, right](https://collections.library.yale.edu/iiif/2/1006251/full/full/0/default.jpg) · [native text starting at ZL line 6514](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L6514) · [measurements, all native comparison rows and hashes](measurements.txt) · [script with boxes](measure.py).

Use both original TIFFs from [Yale archive part 12 and the native pack](../../SOURCES.md), Python 3.10+, Pillow and DejaVu Sans. The detail is at x 940–1630, y 2330–2460 on 1006251. All distances use source pixel centres. Manually selected body boxes isolate facing edges. The script takes Pillow grayscale below 125 and drops connected components smaller than six pixels, including diagonal connections. It reports raw results, taller boxes and cutoffs 120 and 135. Box placement, faint ink, surface colour and different scans limit precision. The shift checks use dark pixels only. Tenths identify computations.

```sh
python measure.py TIFF_DIRECTORY voynich_transliteration_corpus_pack_v1.txt > measurements.txt
```
