# A spacing forecast beyond f18

**The prediction did not hold across the three remaining pairs.** We cannot promote a wider following gap to a general consequence of the tighter opening. We also learned that a fixed ink threshold across these scans sometimes measures the parchment.

[Prediction recorded before viewing the six additional sites](BEFORE.md) · [All comparisons in 08](../../CONTINUATION_08/herbal/twins.csv) · [Measurements and failures](gaps.csv)

![Six starts. Red marks show the following gaps. Blue marks indicate internal cuts where comparable.](following.jpg)

The four f18 examples in [Continuation 08](../../CONTINUATION_08/herbal/README.md) had a wider following gap on the `y` side at the displayed setting. Use all three remaining pairs from the same text search. These passages were known in transcription. Their following gaps were the new outcome. The red tick locates a search cut. Neither its exact placement nor the band was blinded.

| Split versus joined in ZL | Displayed setting, r → y | At cutoff 135 | Wider / narrower / tied / unreadable in 16 settings |
|---|---:|---:|---:|
| f1r.20 `shok.chor` vs f68r1.1 `shokchy` | 4 → 1 | 48 → 44 | 2 / 10 / 4 / 0 |
| f101r.4 `ycheeo.or` vs f104r.9 `ycheeoy` | 0 → 38 | 25 → 44 | 16 / 0 / 0 / 0 |
| f102v2.32 `dar.cheor` vs f76r.30 `darchey` | 39 → 45 | missing → 47 | 7 / 4 / 0 / 5 |

**Read the columns against the plate.** On the first pair both next fields begin with `ch`, yet neither the direction nor the size convincingly supports the forecast. At 155 the scan texture crosses the threshold between clearly separated signs. The tiny numbers are artifacts. At 135 the spaces appear similar. The second pair gives the most consistent direction but a rising stroke from below can enter the gap on f101r. Its zero is unreliable. This pair has different next signs and no shared internal cut. In the third pair the very pale f102v2 ink can disappear entirely within the search window. Enlarging its half-width from 45 to 80 at 135 gives 88 → 47. The text comparison itself is disputed in RF.

## Sensitivity and limits

Use the same 25-pixel body band and threshold/minimum as 08 (155, three qualifying pixels, raw luminance). Count unoccupied columns between the nearest qualifying columns on both sides of the cut. Vary threshold 135 to 165 by tens, minimum 2 or 3 and 3×3 median on or off. The table uses the original window at the central height. Blanks mean an edge could not be found. The second column of numbers changes only the cutoff.

After seeing the uneven backgrounds, we additionally varied height by ±4 pixels and used the 80th percentile in a local patch minus 25, 35 or 45 luminance units as the threshold. With an 80-pixel search radius the y side is wider in **7, 30 and 4 of 36** settings in table order. Dividing by the detected height of a nearby `o` yields 14, 30 and 10. This adjustment is also affected by fading. All these settings describe the same six sites. None can isolate the effects of the different strokes facing one another. Reserve the historical question for comparable neighbours, with independent tracings of the actual stroke edges.

Run `python check.py TIFF_DIRECTORY > sources.sha256` here with NumPy, Pillow, DejaVu Sans and the [six Yale scans](sources.sha256) named by object ID with .tif extension or original filenames. The [code](check.py) specifies hand picks, bands and calibration boxes. The [forecast](BEFORE.md) was saved as Git blob `2e16f88ad8c58cb2a14ad257a03325fa12ea162f` before this measurement and is published with the outcome. The blob establishes content identity. It has no independent timestamp.
