# H02 · Which space did the threshold measure?

**Both readers put the y side slightly narrower before ch. Their uncertainty ranges overlap.** Keep that pair undecided. A different pair shows how the earlier method could reverse the apparent direction by picking up ink from the line below.

[Original forecast](../../CONTINUATION_09/openings/BEFORE.md) · [Previous measurements](../../CONTINUATION_09/openings/README.md) · [Decision rule](plan.md) · [Reader A](readerA_H.csv) · [Reader B](readerB_H.csv) · [Results](widths.csv)

![Each pair shows the r side on the left and the y side on the right. Red tips above show reader A's facing edges, green below show reader B's. Short blue ticks mark the measurement band.](edges.jpg)

The prediction was a wider gap **after** the y form in each pair. Native scan pixels between facing strokes follow, with r first and y second. Each reader saw the six shuffled sites enlarged threefold, with a tick to identify the gap. Identities, pairs, previous scores and predictions were withheld. The coordinator had seen the results from 09.

| Rows | Old 155 | Old 135 | Reader A | Reader B | Combined plausible widths, r then y |
|---|---:|---:|---:|---:|---|
| f1r.20 and f68r1.1 | 4 → 1 | 48 → 44 | 47 → 44 | 48 → 43 | 44–51 and 40–49 |
| f101r.4 and f104r.9 | 0 → 38 | 25 → 44 | 51 → 40 | 51 → 40 | 49–54 and 38–43 |
| f102v2.32 and f76r.30 | 39 → 45 | missing → 47 | 55 → 46 | 57 → 45 | 51–65 and 44–48 |

* **First pair.** Both next groups start with ch. The smaller threshold is close to the tracing. At 155 the background nearly fills the space. Even the two very similar tracings allow a slightly wider y gap. This test cannot settle the order.
* **Middle pair.** Both readers excluded the ascending stroke in the middle of the f101r.4 gap. The y side now looks distinctly narrower. The next signs differ and there is no common internal join. This reverses the sole uniformly positive threshold comparison in 09.
* **Last pair.** Both readers identified faint ink on f102v2.32, with wider bounds. Here again the y gap looks narrower, subject to the disputed RF correspondence.

Under the stated edge rule the last two pairs contradict compulsory widening **as forecast across those three named comparisons**. Neither is an adequate independent control for a mechanism defined only for matched following signs. The [four original f18 cases](../../CONTINUATION_08/herbal/README.md) remain observations at their reported setting. A claim of conservation of writing space would require comparable letter shapes and local scale.

## Audit

Use columns in the same 25-row band as 09. Subtract one from the difference of the facing x coordinates. At each site combine the two readers by taking the envelope of their ranges. Each range extends from right low minus left high minus one to right high minus left low minus one. These are judgment bounds. They have no probability interpretation. Projecting the chosen points onto the local baseline retains the point directions. That projection does not refit edges in a rotated band. Widths here are in scan pixels, with no adjustment for differences in hand or letter size.

With Python, Pillow and DejaVu Sans, use the [Yale TIFFs](scans.txt) and originals from 09. Compare the generated PNGs to [stimulus hashes](stimuli.sha256). The [instructions](instructions.txt) describe the exact task. The plate above restores the key.

```sh
python -B crops.py "$TIFF_DIRECTORY" "$OUTPUT_DIRECTORY"
python -B score.py "$TIFF_DIRECTORY" ../../CONTINUATION_09/openings/gaps.csv
```
