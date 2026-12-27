# Cancer, f72r3 • What appears near 300°?

**The readable outer text has `oteo` at the very edge of the sector. Both complete `oteos` groups lie on smaller circles elsewhere.** The apparent resemblance depends on allowing a different ending and on locating a group by its opening loop. Neither change qualifies Cancer as a sixth outer match.

![Scan and five locally rotated details](loops.jpg)

## Readings and positions

The positions below are manual centres of the first `o` loop in the Yale scan, measured clockwise from scan top around (7015, 1450). Coordinates refer to the entire TIFF from the top left. The decimals help relocate the ink. They do not imply subdegree accuracy.

| Circular text | ZL group | First loop in pixels | Angle | Context |
|---|---|---|---:|---|
| Outer .1 | `okeey` | 5996, 1076 | 290.2° | First legible group after the wide gap |
| Outer .1 | `oteo` | 6133, 813 | 305.8° | Third group, followed by `ykeey` |
| Outer .1 | `okeos` | 7985, 969 | 63.6° | Group 20 in the ZL dot split, after `alaiiin` |
| Second .14 | `oteos` | 6869, 636 | 349.8° | After `y,air`, before `cheo,l,aiin` |
| Third .26 | — | — | — | No exact group |
| Innermost .34 | `oteos` | 7047, 1647 | 170.8° | After `okeeody`, before `aiin,koly` |

All five supplied renderings agree on the shorter third outer group (`oteo`, GC `okco`) and the two exact inner groups (`oteos`, GC `okcos`). These are correlated records including two RF encodings. Agreement concerns these particular groups. For example IT reads the preceding group as `cheky` where ZL has `chekoy`. The innermost circle also opens with `okeos`, another easily confused form. These checks cover the four running texts, excluding figure labels.

## Physical constraints

![Equal-angle sectors on four circular bands](bands.jpg)

- **274° to 290°.** The expected outer path passes through the region occupied by the neighbouring Gemini diagram. No comparable stretch of Cancer outer text is readable here. The last visible group `chorain` ends near 243°, roughly 47° before `okeey`. That angular interruption cannot be equated with a count of lost groups.
- **290° to 306°.** The first `o` of `okeey` lies on the vertical fold shadow, followed clockwise by `chekoy`. The ZL header warns that part of the beginning could be missing. Treat `okeey` as the first readable group in this ordering. The physical evidence cannot establish the original first word or the sequence in which text and drawing were made.
- **306° to 322°.** Most of `oteo` lies here, followed by `ykeey` and the beginning of `chedaiin`. The group ends around 309.5°. Its approximate angular midpoint is in this flank.

The starting loops of `okeey` and `oteo` each sit about 0.16° inside the chosen sector, equivalent to roughly three pixels along the writing direction. Moving the assumed centre by 10 pixels can change each outer angle by up to 0.53°. This is a sensitivity illustration, not a fitted uncertainty. The inner matches stay well outside all three windows under the same perturbation.

**Implication for comparisons.** Cancer provides a check on the specificity of the ending. Its left flank also shows why a model drawing positions uniformly along an ideal circle would give some locations too much weight. Compare against actual readable group starts on each ring and preserve gap structure. Test any relaxed spelling rule separately across the whole set.

## Reproduction

Run `python cancer.py <1006203.tif> <corpus-pack.txt>` with Python, NumPy, SciPy, Pillow and DejaVu Sans. The script verifies both input hashes. It reprojects manual picks, extracts all 20 source records, checks exact dot-bounded groups, and rebuilds both plates. The polar view uses bilinear sampling at constant angles. The detail crops use only rotation and uniform magnification. [loops.csv](loops.csv) records picks and sensitivity bounds. [readings.csv](readings.csv) records the corresponding full IVTFF lines.

Image source • Yale University Library, Beinecke MS 408, image 1006203, f71v–f72r. Text source • Voynich Transliteration Corpus Pack v1, ZL3b-n, RF1b-e, RF1b-er, GC2a-n, IT2a-n.
