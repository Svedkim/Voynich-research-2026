# S02 · The writing continues beyond m on both leaves

**On f6, all three qualifying groups end well before the next obstacle.** After the closest one, on f6v.5, the readers still saw 266 and 269 pixels of writing before the flower. A stroke forced by an immediate stop cannot account for every internal m recorded on sheet A3. The writer could still have anticipated the end of the run.

[Previous finding](../../LIVING_DISCOVERY_REGISTER/SHEETS.md#s02) · [Plan](plan.md) · [Instructions](read.txt) · [Reader A](readerA_S.csv) · [Reader B](readerB_S.csv) · [All 20 strips](results.csv)

![Three targets on f6, a comparison on f3 and a control at a leaf. Red marks show where the masked view began. Blue marks are 120 and 240 pixels farther along.](lanes.jpg)

## Where the ink ends

Two readers saw only the right side of each cut in mixed order. They were given neither the identity of the preceding sign nor the selection rule. The coordinator located every cut using the photographs and readings. Distances are horizontal pixels from the cut in the gap, so they leave out part of the space after the target.

| ZL start and continuation | End of writing, A / B | First drawing in lane, A / B | What happens next |
|---|---:|---:|---|
| f6r.6 ckham.okom.cthaiin | 394 / 394 | 421 / 420 | Writing resumes beyond the stem. |
| f6r.12 cthom.chor.cthy | 313 / 315 | 314 / 312 | The last sign meets the leaf. |
| f6v.5 dam.okor.oty | 266 / 269 | 305 / 307 | Writing continues beyond projecting rays. |

Both readers saw writing past 120 and 240 pixels with no immediate drawing on all 13 f3 and three f6 strips. All four controls returned zero writing before the stop. One control had a drawing just beyond the 60-pixel proximity limit. On f3 the six cases with exactly two further clean groups have ends at 309–453 pixels. Thus f6 is at the shorter end of the comparison. A few pixels of uncertainty at the last sign on f6r.12 cannot put the obstacle next to cthom. Two strips overlap on f3r.17 and two on f3v.3. The photographs check placement, with no independent vote on the transcribed m. Choosing cases with two following groups already favours a continuation.

## Why the stricter count changes

| ZL leaf | At least two following | Exactly two clean following | At least three following |
|---|---:|---:|---:|
| f3 | 13/102 | 6/30 | 7/72 |
| f6 | 3/78 | 3/30 | 0/48 |
| A3 | 16/180 | 9/60 | 7/120 |

The denominators count eligible starts, including overlaps. For the middle column a drawing, uncertain group or row end can stop the clean sequence. The f6 zero in the last column occurs despite 48 opportunities. In ZL the seven longer windows are all on f3.

**One small editorial choice matters.** On f6v.5, ZL gives `{c'ha},chodam.dam.okor.oty<->doldom` after dair. The comma and compound field keep the earlier chodam outside the clean windows. Both RF renderings give `sha.chodam.dam.okor.oty<->doldom`. Now **chodam** has three following groups, even preserving the drawing break. IT also counts through to doldom. Both readers marked that interruption, so treating it as continuous in IT deserves caution. The literal three-following f6 counts are 1/55 and 1/70 in RF and 2/82 in IT. All of these exceptions use the same row. The RF readings share a source. This sensitivity check, added after choosing the ZL test, gives no new independent occurrence or masked score.

See [every m window](windows.csv) and [counts](counts.csv). Use P0, remove paragraph markers, split at drawing breaks and literal dots, require fields of lowercase ASCII letters. Do not translate GC characters into EVA m. The script checks the [earlier roster](../../INDEPENDENT_ASSESSMENT_02_03/evidence/readings.txt) in order. This comparison leaves the strength of a shared habit and the writer's identity unresolved.

## Replay

Use Python, Pillow, DejaVu Sans, the [native pack](../../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) and archive 1 of the project's canonical Yale set. [Four TIFF hashes](scans.txt) · [Masked stimulus hashes](stimuli.sha256)

```sh
python -B strips.py "$ARCHIVE_1" "$OUTPUT_DIRECTORY"
python -B score.py "$PACK" "$ARCHIVE_1" ../../INDEPENDENT_ASSESSMENT_02_03/evidence/readings.txt
```
