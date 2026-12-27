# Same count, different space

Take the [four occurrences of qokchy](../links/README.md) with exactly three more groups in strict ZL on f18v and f21v. Align them by the start of that group. The two blue marks enclose its body. The red mark is the end of the writing on the row.

![Four rows aligned on qokchy](distance.jpg)

| Row | Three following groups | Width of qokchy | From its end to last ink | In qokchy widths |
|---|---|---:|---:|---:|
| f18v.2 | qokchy.s.g | 195 | 283 | 1.45 |
| f18v.4 | ykcho.ydl.dar | 199 | 464 | 2.33 |
| f18v.9 | ytol.doky.dy | 180 | 453 | 2.52 |
| f21v.2 | choty.tchol.daiin | 199 | 557 | 2.80 |

The most revealing comparison is between the two **second rows**. The selected group is almost the same width, while the remaining ink and gaps extend almost twice as far on f21v. ZL counts tiny final `s.g` as two groups. The exact count there is doubtful in GC. Even setting that row aside, the stronger pair `qotchy.qokchy` on f18v.9 and f21v.2 has different continuations and different distances. A repeated count does not imply a fixed distance to the last written sign. We have no independently measured intended right margin.

These are native scan pixels. At the centre setting, use the first and last columns containing at least three pixels at luminance ≤155 in a 25-row band across each marked body. Distance includes the gap after the selected group. The [48 settings](tails.csv) vary threshold (135, 145, 155, 165), minimum (2 or 3), median filtering (off or 3×3) and height (0 or ±4). Low cutoffs can lose almost the whole faint group on f21v.2. After inspection I flagged results where a detected extremity lies more than 40 pixels inside its relevant search-box edge. This simple check retains 48, 45, 48 and 32 settings in table order. The respective remaining distances range over 281–285, 461–465, 453–453 and 546–558. All failed readings are retained. The small blue mark near the first sign on f18v.9 and the slant of the writing complicate the width estimate. Even before filtering, the shortest nominal row stays shortest.

## The earlier opening has two possible alignments

![Four openings, each at its original scan scale](rows.jpg)

The first two strips show f18v.1 and f23v.6, on opposite leaves of C2. In ZL, the second field is `shor` and the third ends in `shy` in both places. Among 2,778 P0 rows with three lowercase opening fields before any drawing interruption, 20 have this second field, 22 have this third-field ending, and **these two alone have both**. Both next rows end in `g`. The latter is locally frequent, as the [C2 comparison](../endings/README.md) shows. Both open marked paragraphs in ZL. The f23v start is less certain on the photograph because a flower interrupts the preceding writing. On f18r.5, a different `t… .shor` continues into `cthaiin`.

**A wider comparison reveals a shared role.** Require only two clean opening fields. [All six ZL rows starting with a t-initial group then shor](paragraphs.csv) carry the paragraph mark. The other t-initial starts have it in 124/294 cases and the other second-position `shor` rows in 3/16. The six are f3r.15, f11r.5, f18r.5, f18v.1, f23v.6 and f115v.37. The last has a complex third field `sh{ckhh}y` excluded by the clean-triple rule. This gives a rival across the manuscript and a reason to compare like paragraph roles. ZL paragraph marks are editorial and could themselves be influenced by prominent initials. See [the earlier assessment of the f23 starts](../../CONTINUATION_07/herbal/README.md).

Both RF readings recover the two rows. IT reads `told.shar` on f18v.1 and divides f19r.6 into `y.shor.shy` where ZL has `yshor.shy`. GC has different marks before `oy` at the two focal sites. The exact middle-field identity therefore depends on reading. [All candidates](starts.csv) · [Denominators](counts.csv) · [Native excerpts](readings.csv)

Now look at the third strip. The single opening `toldshy` on f21v.1 matches **two** descriptions of f18v.1. Joining `told.shor` and replacing final `or` by `y` gives it. Keeping `told` and the end of the **third** group `ytshy` also gives it. The second route even works in IT. That ambiguity is a reason to withhold an inference of substitution, compression or copying.

A direct challenge to the second description is to seek `tsholshy` from f23v.6. **It is absent** as a whole dot-delimited P0 field on another page in all four EVA files. Applying the same first-field-plus-`shy` operation to every clean triple with first field beginning `t` and third ending `shy` gives just the already known f21v match. [Every attempt](rivals.csv). This search was suggested by the observed forms. The pattern's rarity supplies no independent significance estimate.

## Replay

Run `python starts.py PACK.txt`, `python plate.py TIFF_DIRECTORY` and `python tails.py TIFF_DIRECTORY` here with NumPy, Pillow and DejaVu Sans, the native project pack and [the scans hashed here](../plants/sources.sha256). The two plates use Yale 1006108, 1006109, 1006115 and 1006119. The exact text test keeps only the first three dot fields fully in a–z before a marked drawing break, after stripping outer paragraph markers. GC is retained for inspection. The candidate table reports the final dot field and that of the next P0 record on the page. Those final fields may include markup.
