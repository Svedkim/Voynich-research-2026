# Both neighbours recur, yet the wider gap changes sides

**T04 · T09 · T10**  [Three rows together](../../CONTINUATION_05/contexts/B.jpg) · [Pair details](../../CONTINUATION_05/contexts/pair.jpg) · [Earlier search](../../CONTINUATION_02/gaps/README.md)

Find `chol.daiin.chkaiin` at the end of f21r.12 and in the middle of f28v.5. The first time the larger gap is **after** `daiin`. The second time it is **before** it. This comparison holds the written neighbours fixed on two different folded sheets, C4 and D4. Both pages are Herbal A and assigned to Hand 1. All five readings keep the complete triple within their respective systems. The earlier project knew the recurrence. The measurements below are new.

## What changed

| Location | Before daiin | Largest interval inside daiin | After daiin |
|---|---:|---:|---:|
| f21r.12, paragraph ending | 19–25 | 6–9 | 34–39 |
| f28v.5, four more groups follow | 41–43 | 5–6 | 33–37 |
| f28v.5, lower band only | 41–43 | 9–10 | 34–39 |
| f28v.6, right-aligned pair on next row | no left group | 3–5 | 24–26 |

Each range covers twelve settings on one scan, in blank projected columns. On f21r and f28v.5 the larger gap changes sides under every setting. The first gap accounts for most of the difference. The second ranges overlap. This does not prove equality. The smaller initial gap is on the page where the row stops after the triple with open parchment beyond it. We have no independently fixed endpoints for the writer. Neither fitting pressure nor different meaning follows.

The adjacent `o` in `chol` spans about 24 pixels vertically on f21r and 21–27 on f28v. Dividing by even these broad local scales gives 0.79–1.04 versus 1.52–2.05 body heights for the first gap. These are conservative extrema from one nearby body per site. The change of rank itself requires no scale assumption. The nearby second appearance of the pair on f28v.6 shows that the gap after `daiin` can also shrink. This secondary check lacks the left neighbour and reuses the page. GC has a comma inside the last group there.

## What we tried to break

Before inspecting the TIFFs, the analyst sent the coordinator two selected comparisons and a prediction. In a fixed triple the largest blank inside the middle group should stay below both exterior gaps. A conspicuous internal change would need at least a doubling and a shift of half a body height surviving image settings. This is an exploratory screen. The known transcriptions favour the prediction and the screen gives no calibrated equivalence margin.

- **Middle `daiin`.** The inside remains much narrower than both exterior gaps. The internal contrast changes direction when the f28v band changes. No robust large internal change.
- **Middle `chol`.** The overlapping triple `chor.chol.daiin` at f21r.12 and f32v.10 on D1 also survives all five readings. On f32v the three measures are 48–50, 7–8 and 38–39. On f21r they are 0, 3–13 and 19–25. A dark patch covers the first join on f21r, so the zero from luminance cannot establish stroke contact. This part of the prediction is unscorable. The right join agrees in direction with the first comparison and reuses the same f21r ink.

**Decision.** We can answer a neighbouring question. A fixed triple with unchanged editorial divisions can reverse the rank of its two exterior gaps. The broad T04 problem of a large internal change between intact neighbours remains inconclusive. The result also leaves open the role of the isolated T10 pair. No additional evidence of a reading instruction or independent correction emerged.

## A gap with two complete groups on either side

The first five pack readings yielded respectively 71, 84, 131, 79 and 116 cross-sheet pairs of matching triples. These are location pairs within each file. Among exact four-group matches across sheets, IT alone yielded one, f78r.40 and f80r.35, `shedy.qol.shedy.qokaiin`. ZL and reduced RF distinguish the final `qokaiin` from `qokain`. Expanded RF and GC also distinguish the second `shedy`. All searches were confined to alphanumeric groups separated by dots in one native P0 row between drawings.

On these two Yale images the middle gap measures 23–25 versus 24–27 clear columns. No dramatic widening appears. The controls are instructive. On f80r the left gap projects as 27–28, then 11–12, then zero as the band expands down into the next row. On f78r the last gap ranges from 22 to 42 because the faint terminal stroke drops out at low thresholds. The earlier f80r left window centred at y=1971 was contaminated. We recentered at 1964 and report three band widths. Treat these as approximate measures only. The only same-sheet quartet in this search is the known M1 case f75v.47 and f84r.22 in ZL, reduced RF and IT, with the [T06 reading caveat](../../LIVING_DISCOVERY_REGISTER/TEXT.md#t06).

## Audit and replay

Run from this folder with Python 3, Pillow, NumPy and SciPy. Use the raw project pack (SHA-256 starts `8f29fb61`) and unmodified Yale TIFFs from ZIPs 3, 4 and 9. [TIFF checksums](TIFFS.sha256) identify the five originals.

```sh
python search.py PATH_TO_PACK > matches.csv
python measure.py TIFF_DIRECTORY > measures.csv
python heights.py TIFF_DIRECTORY > heights.txt
python quartet.py TIFF_DIRECTORY > quartet.csv
```

[Search output](matches.csv) lists every ZL cross-sheet triple, all quartets and the two selected f21r pairs in other readings. The search takes literal P0 records on a single physical text-file line, strips paragraph markers, splits on drawings then dots and skips windows containing other notation. It uses the Q and B header fields for sheet membership. Clause numbers and counts of preceding and following fields start at zero. We chose the Herbal A comparisons after seeing the list because they reuse the f21r junction in different roles and connect to T10. The IT quartet and right-aligned control were added later.

[Body bands](measure.py) and [quartet windows](quartet.py) are manually placed native pixel coordinates from the upper left. For [the triples](measures.csv), discard grayscale values at or above 145, 150 or 155, with or without a 3 × 3 median filter. Discard eight-connected components smaller than 12 pixels and count a column as occupied with at least two or three qualifying pixels. Count unoccupied columns between occupied ones across each split, and use the longest internal run within the middle group. The first f28v.5 band sampled the lower body. We extended it upwards after visual inspection. Keep both. Preliminary uncleaned cutoffs of 125 and 135 lost much of the faint writing and 165 picked up background. The restricted checks describe legible settings only. The [height check](heights.py) uses three pixels per row within a small oval window. The [quartet](quartet.csv) varies the cutoff from 125 to 155 in steps of ten and half-band heights of 12, 16 and 24. No gap estimate here establishes a lexical division.
