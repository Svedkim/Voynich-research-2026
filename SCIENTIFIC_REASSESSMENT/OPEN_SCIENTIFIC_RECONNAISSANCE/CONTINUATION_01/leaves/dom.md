# Four places to check the reading `dom`

Three fall at the right end of a physical row. Only f18v also finishes the page’s text. On f23r, the corresponding marks form the **end of the first transcribed group**, several signs in from the left edge. The row continues with `chy`. The sequence itself therefore starts neither the page nor a separate caption.

[![Four sequences in their settings and at equal magnification](dom.jpg)](dom.jpg)

| Full Yale image | ZL passage | Before `d` | `d` to `o` | `o` to `m` |
|---|---|---:|---:|---:|
| [f18v.10](https://collections.library.yale.edu/iiif/2/1006109/full/full/0/default.jpg) | `ykol.dom` | 34.2 | 12.0 | 11.0 |
| [f23r.1](https://collections.library.yale.edu/iiif/2/1006118/full/full/0/default.jpg) | `pydchdom.chy` | 5.1 | 7.6 | 7.3 |
| [f19v.8](https://collections.library.yale.edu/iiif/2/1006111/full/full/0/default.jpg) | `qokchs.dom` | 25.2 | 9.1 | 6.1 |
| [f22r.2](https://collections.library.yale.edu/iiif/2/1006116/full/full/0/default.jpg) | `ckhy.dom` | 15.0 | 7.0 | 8.9 |

The three shapes are comparable. A sign with two lobes precedes a small round one and a sign with an upper head and long curving tail. On f18v the heads of the outer two signs have light centres. Spots sit above them, also flagged by ZL. On f23r both heads appear filled, even though the earlier `d` in the very same group has a clear opening. The tail still descends well below its neighbors here, where the row continues. The preceding `ch` comes closer to the `d` than the `d` comes to the `o`. There is no additional space to support extracting a separate `dom` here.

On f19v the writing stops beside a painted leaf, on the opening row of the second paragraph. On f22r the last head lies in a brown patch close to a descending stroke from above. The gap before `d` is intermediate. ZL divides, RF marks uncertainty, and IT and GC run the sequence together. GC preserves the corresponding `8op` in all four places. The visual resemblance supports comparing **endings**. It leaves open how much of that resemblance comes from habits of finishing a group or row.

[Source readings with original line numbers](dom-passages.txt) · [Measurements](dom.tsv) · [Replay script](dom.py)

Distances are nearest dark pixel centres in source pixels within the specified facing strokes. The table uses Pillow gray below 125. The same contrasts survive cutoffs of 120 and 135. Run `python dom.py TIFF_DIRECTORY` with the original TIFFs, Python 3, Pillow and DejaVu Sans. The script checks the source hashes and recreates the plate and table.
