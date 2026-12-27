# Two stars in one gap, none in the next

**[Z07](../../LIVING_DISCOVERY_REGISTER/ZODIAC.md#z07) · Dark Aries, Scorpio and Sagittarius.** Look at the middle figure in the top strip. Follow the curved line from the shoulder up to the star on the left. The inscription `otaly` (.6) sits on the right. The two stars crowd into the space above .5, but the two labels still occupy separate gaps.

![Dark Aries .5 and .6, then two f73 inscriptions ending short of halfway between faces](gap.jpg)

## A prediction that fails

Before viewing these scans I sent the coordinator two predictions. The label midpoint should follow the halfway direction between faces. The leftmost ink should follow the preceding figure’s star. The strongest rival puts the midpoint between the faces and lets the length of the inscription determine its left edge. I proposed comparing offsets learned from the other labels on that panel with a rule based on evenly spaced positions. This was exploratory. I had read [the earlier comparison](../../CONTINUATION_08/layout/README.md). The particular star reversal and the contrasts below emerged on inspection.

On Dark Aries nine stars lie 5.1° to 9.9° clockwise from their figures’ faces. **The tenth lies 7.7° the other way.** For the label in the following gap, f70v1.6, the expected positions separate sharply.

| Reference for .6 | Predicted left edge | Observed left edge minus prediction |
|---|---:|---:|
| Star at 105.31° plus the other nine labels’ median offset | 107.00° | +14.38° |
| Face at 113.00° plus the other nine labels’ median offset | 122.69° | −1.31° |
| Halfway to the next face, less half the measured span | 120.72° | +0.66° |

The observed span is 121.38°–130.19°. The third calculation uses the known length, so it tests centring only. The first would put the left edge **on the other side of the face**. The mismatch remains 13.72°–14.99° when moving the projection centre. A separate reader given only the gridded Dark Aries strips and asked to pair stars with figures independently identified the same reversal. Substituting [their coordinates](second.csv) gives the same 14.38° error. They could see the writing and did not mark its edges.

This one reversal changes the comparison. With .6 omitted and offsets refitted, the star predicts left edges slightly better than the preceding face on Dark Aries, 1.77° versus 1.90° mean absolute error. The usual arrangement gives little reason to choose. The reversal rules out a constant displacement from the held star here. A writer could still have treated the reversed figure differently.

## Two further checks on f73

[Continuation 08](../../CONTINUATION_08/layout/README.md) found 30 of 30 spans crossing halfway between adjacent faces at nominal picks. Every midpoint favoured the preceding figure’s star. Here “preceding” always means the face on the left of the gap in a clockwise strip. It does not assert ownership.

| Panel and ZL entries | Spans crossing halfway | Median midpoint minus halfway | Midpoints nearer preceding of two held stars |
|---|---:|---:|---:|
| Dark Aries f70v1.2–11 | 10/10 | −0.27° | 9/10 |
| Scorpio f73r.6–21 | 12/16 | −3.23° | 16/16 |
| Sagittarius f73v.6–21 | 7/16 | −4.89° | 13/13 |

On f70v1.6 the midpoint favours the **next** star by 1.97° past the star bisector. That margin can shrink to 1.50° under the centre shifts, close to the additional marking allowance below. The failed left-edge prediction is much clearer.

On f73 **all 32 midpoints fall before halfway between the heads**. The lower images show f73r.17 `chdy` and f73v.8 `odees`. Even the rightmost ink falls short by 4.16° and 3.19°. The early midpoints make the preceding star an easy choice. Replacing the observed midpoints by the exact halfway directions between faces also favours that star on all 29 comparable f73 pairs. I could not place two stars securely on f73v near .18–19, where there is a green patch and an unclear adjacent connection. This costs three pair comparisons. The four figures above each wheel (.1–4) lie outside the circular sequence.

## Which landmark predicts local variation?

For each target, withhold one label and take the median target-minus-reference offset on the other eligible rows of that panel. Add it to the withheld reference. Order uses row number times 360° divided by the number of places, with the same fitted offset. The errors below are mean absolute differences in degrees. All models use the same rows within a panel, requiring only the preceding figure’s star. These are comparisons within shared drawings.

| Target and panel | Held star | Preceding face | Halfway between faces | Next face | Equal spacing |
|---|---:|---:|---:|---:|---:|
| Left edge · Dark Aries (10) | 3.17 | 2.08 | 3.24 | 6.69 | 8.21 |
| Left edge · Scorpio (16) | 2.06 | 1.26 | 1.92 | 2.91 | 5.00 |
| Left edge · Sagittarius (14) | 1.82 | 2.21 | 0.75 | 2.05 | 7.07 |
| Midpoint · Dark Aries (10) | 3.60 | 3.17 | 1.31 | 4.63 | 10.97 |
| Midpoint · Scorpio (16) | 2.10 | 1.65 | 1.48 | 2.13 | 4.10 |
| Midpoint · Sagittarius (14) | 2.22 | 2.78 | 0.98 | 2.12 | 7.18 |

Halfway plus a panel-specific offset gives the smallest nominal midpoint error on each panel. The 0.17° advantage over the preceding face on Scorpio is too small to lean on. Exact centring fails on f73. An equally spaced sequence fits poorly, but an ordered list could still be distributed into irregular gaps. Sixteen positions, different poses and a different relationship to the surrounding lines coincide on f73. The two sides of that leaf cannot isolate the effect of crowding. The lower photographs suggest another test. The bodies lean, so the middle of the available space at lettering height can fall earlier than the middle between faces. Trace the adjacent silhouettes at that height with the writing hidden. If clear space guides placement, the early shift should shrink against those boundaries. Which figure, star or compartment a label denotes remains open.

## Audit and replay

Run `python check.py` with NumPy to regenerate [angles.csv](angles.csv) from [picks.csv](picks.csv) and [second.csv](second.csv). Columns ending in a reference after `err` are observed minus predicted. Positive angles run clockwise from scan top. Give a directory containing all three original TIFFs as the sole argument to recreate [gap.jpg](gap.jpg) using Pillow, SciPy and DejaVu Sans. [The script](check.py) checks the TIFF hashes. Yale University Library, Beinecke MS 408, [1006201](https://collections.library.yale.edu/catalog/2002046?child_oid=1006201), [1006206](https://collections.library.yale.edu/catalog/2002046?child_oid=1006206), [1006207](https://collections.library.yale.edu/catalog/2002046?child_oid=1006207). Entry IDs follow ZL3b-n in the project corpus pack v1, SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. Text identifies entries only.

I estimated wheel centres from reduced scans, then marked eye-level face centres, star centres and extremes of the full lettering by hand on polar views, knowing the predictions. Local x gives angle as 90° × zero-based strip number + x/16°. Values outside a strip continue across the cut. Subtract y from the initial radius for radial distance, using one approximate height for both ink edges. Starting radii were 1200, 1100 and 1100 pixels at (1665,1665), (1260,1735) and (1680,1700) respectively. To recover any complete view call `get` inside `plate` with the folio, start 0, width 5760, top 0 and height 490. The reader saw four stacked 1440-column quarters with vertical guides every 50 columns.

Moving each centre over all integer shifts of ±40 pixels per axis and allowing a further adverse 1.5° per signed margin leaves **29/32** f73 midpoints before halfway. Under the same stress 19 of all 42 spans securely cross, three securely miss (f73r.17 and f73v.8–9) and 20 are unresolved. These are stress choices. Faint strokes, the horizontal extent of headgear versus eyes, bent bodies and the angular cuts could matter. The experiment tests placement, with no independent evidence of the order in which ink was applied.
