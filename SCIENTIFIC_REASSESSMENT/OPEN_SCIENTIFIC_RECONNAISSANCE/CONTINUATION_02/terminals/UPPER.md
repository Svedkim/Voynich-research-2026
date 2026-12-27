# Does the preceding line predict the extra mark?

The opening comparison leaves a tempting possibility. Perhaps the writer took the previous line as a guide and placed a further mark only when it would fit. **Two ordinary C2 lines cross that guide.** On f23r.7 and f23v.2 there were about 26 and 27 pixels left before reaching the end of the line above. The marks occupy 38 and 37 pixels including separation. C4 f21r.9 leaves about 26 pixels unused. The material before the mark differs in all three cases.

![Eleven C2 endings and the C4 comparison, with red dots beside the target lines](upper.jpg)

The [full coordinate table](upper.csv) covers every quire 3 C2 P0 line with literal final ZL `g`. The table below gives horizontal distances in native pixels. Room equals the rightmost x of the line above minus the rightmost x of the writing before `g`. Subtract the extension to obtain the residual. Negative values indicate overshoot. These are measurements of written extent. They do not establish a second act of writing or the availability of a ruled margin.

| C2 row | ZL ending | Room | Extension | Residual | Comparison |
|---|---|---:|---:|---:|---|
| f18r.3 | `ytcharg` | 43 | 43 | 0 | Both resume right of flower |
| f18r.11 | `chor.g` | −100 | 41 | −141 | Leaf boundary changes |
| f18v.1 | `ytdg` | — | 38 | — | First line on page |
| f18v.2 | `qokchy.s.g` | 54 | 42 | 12 | Open toward gutter |
| f23r.2 | `dain,g` | 65 | 36 | 29 | Open toward outer edge |
| f23r.3 | `cth[?:o].g` | 912 | 50 | 862 | Short paragraph close |
| f23r.7 | `alg` | 26 | 38 | −12 | Open toward outer edge |
| f23v.2 | `otchg` | 27 | 37 | −10 | Resumes right of petal, above uninterrupted |
| f23v.3 | `qotcholg` | 64 | 44 | 20 | Both resume right of petals |
| f23v.7 | `ylg` | 49 | 45 | 4 | Both resume right of petals |
| f23v.9 | `chees.g` | 77 | 57 | 20 | Both resume right of plant |

The eight broadly comparable rows all end closer to the previous endpoint with the mark included. That finding is weak evidence for any special function. Removing almost any last sign from lines of roughly equal length tends to create a deficit. On C4 f21r.9, for example, the ordinary last curl itself reduces the shortfall from roughly 75 to 26 pixels. The data allow a flexible local target, including occasional small overruns. A hard limit at the last visible stroke above does poorly.

**A curiosity worth keeping in view.** Both modest overruns occur directly below an `s` ending, f23r.6 `ldals` and f23v.1 `qotchar.s`. These are also the two comparable rows with least room. The observation came after inspecting the cases. It offers no independent evidence for a special relationship between the signs.

The red dots mark the target baselines. Each crop is 308 × 210 pixels and retains native scale. Coordinates in the CSV start at the upper left of the original Yale scan. Read visual endpoints to about five pixels. The [script](upper.py) checks the two small overruns on the original TIFFs as well as rebuilding the plate and CSV. Within the indicated boxes, the rightmost eight-connected ink component of at least 20 pixels gives overruns of 12 and 10 at all three gray thresholds of 150, 160 and 170 on a 0–255 scale. This checks visibility, leaving curvature and intended alignment unresolved. Run `python upper.py TIFF_DIRECTORY` with the same dependencies as [the main comparison](README.md).
