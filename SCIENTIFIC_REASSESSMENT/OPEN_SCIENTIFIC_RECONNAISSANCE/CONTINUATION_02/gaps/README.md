# When the left neighbor changes too

At [f75r.33](https://collections.library.yale.edu/iiif/2/1006208/full/full/0/default.jpg) and [f81v.17](https://collections.library.yale.edu/iiif/2/1006221/full/full/0/default.jpg), compare three successive stretches of ink. The same **l shedy qol chedy qokain** sequence appears in reduced EVA if we remove divisions. In the first occurrence the opening inside `qolchedy` is as wide as the gap before `qokain`. In the other it is less than half that gap. But the apparent repetition of a whole left neighbor depends on which side gets the preceding `l`.

| Locus | ZL excerpt | RF reduced and IT |
|---|---|---|
| f75r.33 | `qokeey.l,shedy.qo,l.chedy.qokain` | `qokeey.lshedy.qol.chedy.qokain` |
| f81v.17 | `chedy.ol.shedy.qolchedy.qokain` | `chedy.ol.shedy.qolchedy.qokain` |

| Locus | Before sh | First y–q | Internal l–ch | Second y–q |
|---|---:|---:|---:|---:|
| f75r.33 | 12.0 | 47.9 | **33.3** | 30.0 |
| f81v.17 | 21.2 | 20.2 | **14.6** | 34.5 |

Two controls pull in different directions. Relative to the **following** y–q, the internal interval changes markedly (1.11 versus 0.42). Relative to the **preceding** y–q it hardly changes (0.70 versus 0.72). Both y–q junctions surround the disputed stretch, in both lines. Local expansion covering more than one junction can mimic a changed division even when the entire line is not stretched. The exact ratios depend on ink threshold. The direction of each of the four contrasts survives all three thresholds tested.

The narrower gap before `sh` at f75r makes `lshedy` quite plausible. RF expanded also distinguishes `ched@222;` from `chedy`, and GC has `1c8(` versus `1c89`. This is a useful near match for studying a run of changing spaces. It fails as an example of one isolated gap varying between two securely intact groups. Neither changed lexical segmentation nor a copied passage follows from it.

![Eight Yale excerpts paired vertically. The orange tick marks the internal junction. Blue ticks mark local comparisons.](spacing.jpg)

## Three checks on the interpretation

- [f17v.20](https://collections.library.yale.edu/iiif/2/1006107/full/full/0/default.jpg) and [f79r.31](https://collections.library.yale.edu/iiif/2/1006216/full/full/0/default.jpg) give `ykeey.okeey.cheor` in RF and IT. GC writes `ohC9` versus `o,hC9` in the middle. The o–k distance is only 13.2 versus 16.0 px at the lighter cutoff. The first line is faint. Its neighboring gaps are much wider. This is a poor candidate for an internal break despite the comma.
- [f75r.24](https://collections.library.yale.edu/iiif/2/1006208/full/full/0/default.jpg) and [f116r.39](https://collections.library.yale.edu/iiif/2/1006276/full/full/0/default.jpg) give GC `4ohan.oe,hC9` versus `4ohan.o,e.hC9`. The o–l gap increases from 9.8 to 16.5 px while l–k stays near 15–16 px. A separate right group `keey` on both sides is doubtful. IT has `olkeey` in both.
- [f75v.47](https://collections.library.yale.edu/iiif/2/1006209/full/full/0/default.jpg) and [f80v.31](https://collections.library.yale.edu/iiif/2/1006219/full/full/0/default.jpg) repeat `qokain.olshey.qokain` at line start and line end in ZL, RF and IT. Here l–sh more than doubles, from 5.4 to 12.2 px. Both values are still well below either outer gap. GC also reads an extra `c` in the middle group at f75v. A large ratio alone makes a weak case for a division.

## Scope and reproducibility

[Search and native passages](scan.txt) · [Search code](scan.py) · [Measurements](gaps.csv) · [Crop and measurement code](ink.py)

The locator search used the first five native files in the supplied `voynich_transliteration_corpus_pack_v1.txt`, each separately. The two RF renderings are related. Every contiguous window of at least three groups was eligible within a single line between drawing breaks. A key consists of the full first group, concatenated interior of any length, and full last group. Two distinct locations, including two positions on one line, must differ in interior divisions. Output positions are zero-based clause and offset after removing divisions. No cross-line stitching was attempted.

The first pass used alphanumeric groups in P0. A broader check allowed every P subtype and retained special encodings literally while excluding groups with brackets, angle markup, question marks or whitespace. Neither search found a changed division using unambiguous dots with comma-bearing groups excluded, or with commas joined. Splitting commas or choosing at each comma independently yielded only the first three comparisons above. The fourth was a separate check on unchanged readings. This search cannot rule out physical variation behind uniform transcriptions.

Run `python scan.py PATH_TO_PACK > scan.txt` and `python ink.py TIFF_DIRECTORY > gaps.csv` with Python, NumPy, SciPy, Pillow and DejaVu Sans. TIFF names end in the Yale numbers printed on the plate followed by `.tif`. The color excerpts retain native pixel scale before JPEG encoding. Measurements use the TIFFs directly. Each interval is the shortest Euclidean distance in pixels between centers of dark pixels in two manually chosen opposing stroke windows. Within each window, eight-connected components smaller than seven pixels are omitted. Gray levels below 115, 125 and 135 are tested. NA indicates insufficient qualifying ink. The plate uses 125 except for the faint f17v pair, shown together at 135. These are local stroke distances sensitive to pen shape, threshold and window placement. They do not specify intended boundaries. The gap measurements are specific to this comparison and should not be pooled with earlier measurements using different conventions.
