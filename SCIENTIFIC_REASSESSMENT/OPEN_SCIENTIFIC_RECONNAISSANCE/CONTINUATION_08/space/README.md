# Both ends of a returning passage

[Questions recorded before the measurements](BEFORE.md) · [Image readings](gaps.csv) · [Row-by-row check](bodies.csv) · [Full comparison](../README.md)

**The gap between `or` and `aiin` more than doubles in raw columns at the illustrated setting. The gap immediately before the return goes the other way.** The result is local. On f39v the same first pair also occurs with the smaller gap.

![Two passages at the same scan scale with the first join and the approach to ol marked](return.jpg)

## T05 · Can we predict the other end?

[Earlier work](../../CONTINUATION_06/return/README.md) measured the interval inside `ol.kor`. The new comparison extends in both directions. The two rows have one versus two RF groups between `or.aiin` and `ol.kor`. They approach the first pair after `pair` and `otar`. These are groups two and three on f33r and six and seven on f39v.

| Projected gap | f33r.5 · E1 | f39v.5 · E2 |
|---|---:|---:|
| Before `or` | 32–34 | 32 |
| **Inside `or.aiin`** | **17–19** | **38–40** |
| After `aiin` | 27 | 41–60 |
| Intervening groups | `otaiin` | `okaiin.ckhol` |
| **Directly before `ol`** | **39–41** | **18–20** |
| Inside `ol.kor` | 17–33 | 17 |
| After `kor` | 22–23 | 20–22 |

The idea that both shared ends would retain close spacing fares poorly at the first join. Measuring the gap inside `or.aiin` against the height of its `o` gives 0.74–0.91 versus 1.58–1.74. Measuring between facing strokes on the same horizontal scan lines instead gives median gaps of 36–37.5 versus 54–55 columns. The difference persists even though a raised curve can shorten a projected gap.

**A critical comparison is on the same pages.** The gap in `or.aiin` on f33r.7 spans 29–31. On f39v.1 it spans 17–19 and the uncertain `or,aiin` on f39v.3 gives 16–17. Thus a single scale for each page misses the variation. The ordinary dotted examples also span a large range. Immediate locality, stroke geometry or position remain viable explanations.

At the illustrated setting the two highlighted gaps add to 57 and 59. That attractive near-equality is a poor test of compensation. The second gap follows different letters, the extra group on f39v introduces another division, and these sums exclude other intervals. The full paragraphs above the plants give no pair of independently fixed limits around the passages. Pale strokes make the approach to `ol` and the inside of `ol.kor` sensitive to how they are measured. ZL has a comma at the latter division on f33r. The internally measured join and the approach to it answer different questions.

## H05 · A different outcome on the two faces of f23

| Location | After `tshol` | Next division | Before `okol` | After `okol` |
|---|---:|---:|---:|---:|
| f23r.6 | 20–22 | 32–33 | 39–43 | 25–26 |
| f23v.6 | 20–22 | 34–36 | 35 | 19–21 |

Four versus two intervening ZL fields accompany similar first intervals. On both faces the gap before the return is wider than the gap after it. The difference between faces is small enough to warrant caution. The actual neighbours at the return change, and f23v has a drawing after the following group. The earlier [raw setting giving 13](../../CONTINUATION_07/photo/README.md) remains relevant. Our removal of tiny components changes sensitivity. We have no calibrated tolerance for equality. This remains one selected leaf.

## T01 · Is the missing space visibly recovered next door?

In [f81v.2](../../CONTINUATION_01/olkain/README.md) the two internal gaps are 27 and 9 columns at cutoff 125. The outer gaps are 40 before and 33 after, with 57 between the repeats. The gap between copies belongs to both, so there is no independent earlier value for it. These measurements do not locate a recipient of the 18 columns. Four groups remain. The row offers no visible fixed end to the local interval. [Three-cutoff check](adjacent.csv).

## Replay and limits

Run `python measure.py TIFF_DIRECTORY`, `python check.py TIFF_DIRECTORY` and `python plate.py TIFF_DIRECTORY` from this folder. The last command additionally uses the [two flanking examples](../flanks/README.md). Use numeric original filenames from the [scan list](../SCANS.sha256).

[measure.py](measure.py) records native full-image coordinates. Compare raw and 3 × 3 median luminance, below 145, 155 and 165, retaining eight-connected components of at least seven pixels, with two or three pixels required in a column. Count clear columns between facing edges in individually selected bands, 12 settings per join. The illustrated numerical example uses median filtering, 155 and two. A single adjacent oval supplies a rough scale. [check.py](check.py) uses a separate horizontal measure in a 27-row body strip, raw cutoffs 145–165 and components of at least eight pixels. The second part uses the earlier f81v boxes at 120, 125 and 135. [Plate coordinates](plate.py) are separate from the measurement windows. All results are retrospective comparisons at known sites. No new forecast was concealed. An independent critic inspected both return photographs and checked the opposite directions against the recorded table.
