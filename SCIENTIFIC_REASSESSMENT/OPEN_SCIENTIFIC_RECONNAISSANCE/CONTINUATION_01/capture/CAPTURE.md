# The first Libra group is visible in the older photograph of Virgo

[Inspect the six shuffled details first](blind.jpg) · [Find the disputed group in Voyager](https://www.jasondavies.com/voynich/f72v3_f72v2/#0.858/0.364/0.10/0.19) · [Open the single tile with the interval](https://voynich.jasondavies.com/f72v3_f72v2/6/7/27.webp)

On Libra at 291°, ZL and IT give `oteos.alar`. RF gives `oteeos.alar`. The issue is the count of small open curves after the tall double stem and before the next oval. **I see one on the older colour photograph.** The same reading fits the modern photograph and the little that survives clearly on the microfilm. This strengthens one ingredient of the [Libra–Scorpio comparison](../../rings/Zodiac.md). It cannot tell us where a scribe started writing around a circle.

## How to find the right ink

[![Two pairs of unrotated views identify the text visible beside each fold](fold.jpg)](fold.jpg)

**A.** In the [2004 view labelled f72v1](https://www.jasondavies.com/voynich/f72v1/#0.195/0.333/0.19/0.22), a line rising beside the dark fold seems to lead straight into Libra. Follow the two tall signs of `okaikaly`, then the red spot and triangular buff stain. All three landmarks recur on [light Taurus, f71v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203). The oval at the pointer belongs to the [last group on that panel](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3604). Reading across the fold would join two different inscriptions.

**B.** Move to the right margin of the older Leo–Virgo frame. A sliver of Libra is exposed there. Compare the short dark mark left and below the pointer, the partial profile to its right and the star lower down with [Yale 1006205](https://collections.library.yale.edu/catalog/2002046?child_oid=1006205). These landmarks identify the passage independently of the disputed spelling. The exposed strip preserves the first group. The following `alar` cannot be checked in full on this frame.

## Compare the interval

[![Three sets of rotated details with approximate spans in source pixels](comparison.jpg)](comparison.jpg)

The brackets run from the centre of the right stem near the height of the small letters to the centre of the next oval. They are manual estimates of projected width in each source image. Two comparisons avoid a change of frame.

- In the **same 2004 exposure**, Libra 1 spans about 68 pixels. [Virgo 3 and 13](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3807) span about 57 and 91 respectively. The latter has two distinct low curves.
- On **Yale 1006205**, [Libra 1 and 12](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3855) span about 47 and 46 pixels. The readers agree on one curve at position 12.

A second curve would need to share a short interval or merge with an adjacent stroke. Both remain possible. Width depends on handwriting, surface tilt and the chosen endpoints. The controls were selected with the readings known. The film loses the tops of the tall strokes at the fold and blurs the smaller strokes. These are several views of one act of writing. They add no new instance to the angular pattern.

## A fresh reading without the key

Two additional AI readers separately saw only the same six [shuffled details](blind.jpg). The key, positions, transcription and group identities were withheld. They counted short open curves between the right leg of the tall two-stem sign and the next closed oval, excluding feet and the oval. They could report another count or uncertainty.

| Detail | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| Reader 1 | 1 | 1 | 2 | 2 | 1 | 1 |
| Reader 2 | 1 | 1 | 2 | 2 | 1 | 1 |

Reader 1 was least confident on F and saw a possible connection with the foot on D. Reader 2 flagged a weak second curve on C and reduced confidence on E and F. **B, E and F are three pictures of the same Libra occurrence.** They help us check image quality. They cannot serve as three different writing events. The readers share a model family, could see the difference in widths and could potentially recognize repeated material. The author of the plate knew the alternatives. Preserve RF’s longer reading as a live possibility.

## Source coordinates and replay

Approximate first oval centres, in pixels from the upper left. Numbers count groups in ZL, starting at one.

| Image set | Libra 1 | Libra 12 | Virgo 3 | Virgo 13 |
|---|---:|---:|---:|---:|
| Voyager, native tiles | 7089, 2005 | 3133, 935 | 3847, 1866 | 6116, 1335 |
| Yale TIFF | 551, 1277 | 2198, 641 | 3661, 1189 | 5316, 892 |
| [Film, Libra](https://www.voynich.com/folios/f72v1.jpg) and [Virgo](https://www.voynich.com/folios/f72v2.jpg) | 102, 497 | 796, 209 | 99, 430 | 795, 315 |

[René Zandbergen’s gallery](https://www.voynich.nu/gallery.html#voygr) and [quire guide](https://www.voynich.nu/q11/index.html) identify the 2004 and 2014 series. Voyager supplies derivatives of the older photographs. Its [viewer](https://www.jasondavies.com/voynich/app.min.js) gives 8264 × 5516 for `f72v3_f72v2` at level 6 and 4193 × 5455 for `f72v1` at level 5. Only Libra 12 in that row uses the latter. The different folds establish distinct exposures with high confidence. The [film distributor](https://www.voynich.com/folios/) identifies a Yale black-and-white microfilm. Its dark gutter and different coverage support a separate exposure. Its date and generation remain unverified.

[Shuffled key](blind.tsv) · [Image hashes and individual sources](sources.tsv) · [Code](capture.py) · [Project TIFFs and corresponding full photographs](../../SOURCES.md)

A is Libra 12, B is Libra 1, C is Virgo 13 and D is Leo 37, all from the 2014 series. E and F show Libra 1 in Voyager and on film. To regenerate the plates, use Pillow with WebP support, DejaVu Sans and the three project TIFFs ending in 1006203–1006205 from part 08. The script rotates and enlarges without contrast enhancement. It downloads the public details into a separate cache and verifies input hashes. Omit `--fetch` for an offline replay from that cache.

```sh
python capture.py TIFF_DIRECTORY CACHE_DIRECTORY --fetch
```
