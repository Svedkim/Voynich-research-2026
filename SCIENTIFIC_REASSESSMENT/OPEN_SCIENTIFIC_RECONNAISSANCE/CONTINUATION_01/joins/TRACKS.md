# Scorpio in the earlier colour photograph

**The two fine tracks recur.** At the step between `alcheky` and `ypolcheey` on f73r.5, the lower line again appears to stop at a dark point below the first loop. The fainter line above it passes through the gap. Local contrast makes that line easier to follow. Both also leave minima in the colour data.

[![The same interval in the 2004 and 2014 digitisations, with and without local contrast](tracks.jpg)](tracks.jpg)

[Voyager f73r](https://www.jasondavies.com/voynich/f73r/) · [Yale 1006206](https://collections.library.yale.edu/iiif/2/1006206/full/full/0/default.jpg) · [René Zandbergen on the two digitisations](https://voynich.nu/gallery.html) · [Original observation](JOINS.md)

The measured part of both tracks lies inside [one 2004 tile](https://voynich.jasondavies.com/f73r/5/5/3.webp). The apparent **endpoint** is right at its eastern edge, around (1023, 1410) in the level 5 mosaic. The matching dark point in the separate 2014 image at (718, 944) matters for that reason. The measurement stays clear of the edge. The agreement weakens an explanation by tiling, a transient lighting effect or the [earlier polar projection](scorpio.jpg). The two photographs show the same parchment. A physical scratch or correction could persist as well as a drawn boundary. The order of writing remains open.

## A check without unrolling the circle

Both details are simply rotated. They share an origin at the isolated small speck below the initial loop, (980, 1378) in Voyager and (691, 924) in Yale. The displayed horizontal runs at −36° in each source image. I chose a scale ratio of about 1.56 by eye for comparable fields. The bars span horizontal offsets −59 to −22 in Voyager and −38 to −14 in Yale, excluding the right endpoint. Distances are native source pixels.

| Photograph | Faint line below speck | Darker line below speck | Separation |
|---|---:|---:|---:|
| 2004 | 20 | 52 | 32 |
| 2014 | 12 | 33 | 21 |

These are the two local minima of mean green intensity in visually selected bands, after mild Gaussian smoothing (σ 0.6 pixel). The faint line averages 185 against 198 and 196 five pixels either side in Voyager, 171 against 184 and 183 in Yale. The lower panels enhance local contrast for display only. This is a targeted reinspection with a known location.

[Replay script with input hashes](tracks.py) · Other Voyager tiles in the view [4/3](https://voynich.jasondavies.com/f73r/5/4/3.webp), [4/4](https://voynich.jasondavies.com/f73r/5/4/4.webp), [5/4](https://voynich.jasondavies.com/f73r/5/5/4.webp). Use [the original TIFF](../../SOURCES.md), Pillow, NumPy, SciPy and DejaVu Sans. Omit `--fetch` if the four WebP tiles are already cached.

```sh
python tracks.py TIFF_DIRECTORY TILE_DIRECTORY --fetch
```
