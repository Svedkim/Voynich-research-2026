# T04 · How far can a gap open between the same neighbours?

**No internal change cleared the screen consistently.** Of 46 corresponding cuts in 19 cross-sheet comparisons, 33 yielded numbers at every setting and 13 lost at least one edge. Seven cuts reached the size criterion at some settings. The best count was six of 24. Even the complete measurements leave T04 inconclusive.

[Plan](PLAN.md) · [Screen](screen.csv) · [All 35 sites in measurement order](cuts.jpg) · [Every comparison](comparisons.csv)

## The largest apparent opening fails on the photograph

At the ends of f106v.12 and f107r.41, the same three groups recur. On f106v the opening between the oval and the tall sign in `otal` appears to reach 45 columns. Almost the whole oval has dropped out. Restoring faint strokes brings the distance down to nine and then seven columns in the illustrated band. The corresponding estimate on f107r spans six to seven across the settings.

![Two Yale photographs of qokal.otal.otam and three thresholds on the same f106v strip](example.jpg)

There was a second failure. The first guide on f106v passed through the oval’s edge, giving **zero** at the two higher cutoffs. The image above uses a corrected guide. We kept the first [output](widths.csv) and repeated every internal comparison allowing the guide to move up to eight columns either way. For each site and cut, prefer the most complete coverage at cutoff 155, then the largest minimum width there, then least movement. Keep that position across settings. The two guides here moved three and eight columns right. [No persistent switch emerged](adjusted.csv). Zero means no projected blank at that guide. It cannot establish contact.

## How many chances did we have?

The [inventory](triples.csv) reproduces 71, 84, 131, 79 and 116 pairs of matching triples in ZL, expanded RF, reduced RF, GC and IT. Each uses single-line P0 records, dot-separated alphanumeric fields between drawings and distinct Q+B sheets. The [earlier ZL list](../../CONTINUATION_08/flanks/matches.csv) anchors the comparison. Of 71 pairs, 48 lack the match in at least one other file. Of the 23 remaining, two [f21r comparisons](../../CONTINUATION_08/flanks/README.md) already have measurements and two have a single middle GC character. This leaves 19 pairs. In each, the repetitions align in context despite occasional differences in the surrounding divisions. Agreement within these related files favours stable readings from the outset.

Only **two of 19** have another division anywhere in the [earlier ZL pool](../../CONTINUATION_03/opportunity/opportunities.tsv). Both depend on the same lone `d.aiin` among 352 pooled instances. The other 17 test variation at cuts with no such precedent in that pool.

| Triple | Location | Before | d to aiin | After | Paired settings at d to aiin |
|---|---|---:|---:|---:|---:|
| chol.daiin.cthy | f3r.3 | 48–53 | 2–3 | 30–84 | 16 |
| | f15v.11 | 19–25 | 5–12 | 33–39 | 16 |
| cheey.daiin.shey | f80v.20 | 27–29 | 0 | 33–68 | 24 |
| | f82r.1 | 40–42 | 0–8 | 26 | 24 |

Ranges use all available settings at each site. The pale f3r right edge is unstable. The second pair reverses the wider exterior gap in the original bands. [Moving the bands](stress.csv) five pixels lower admits a tall stroke from below on f80v. Only 12 of 24 settings retain that ordering there. The outside reversal cannot supply an internal example.

## Measurement and replay

One analyst located and marked the [shuffled sites](order.csv) at native resolution with the readings known. The extraction script has no pairing key. [Earlier photographs](../../CONTINUATION_05/contexts/README.md) include pairs 6 and 8. Pair 13 shares a [previously measured row](../../CONTINUATION_08/space/README.md). The screen flags known reuse. A blank gives no guarantee of fresh material. Three pairs use the three occurrences of `chey.qol.chedy`. The rows f15v.12 and f82r.21 each supply two middles. The 46 comparisons reuse 86 physical cuts. Nine pairs have complete numeric coverage including both exteriors. Completeness alone cannot certify legibility.

[Marks](marks.csv) give native y centres, visually estimated small-letter heights and x guides from the upper left. Green marks on the plate identify the exteriors, red the internal cuts between consecutive GC characters. Count clear columns through a 21- or 31-row band, raw or median-filtered 3 × 3, luminance below 125, 140 or 155. Retain eight-connected components of at least 12 pixels. Require two or three dark pixels per occupied column and three occupied columns per side within the adjacent guides, extending 90 columns outward at the ends. Leave missing widths blank.

For each shared setting divide each width by its local height. Count a direction when the larger value is at least twice the smaller and exceeds it by at least 0.5. The stressed columns enlarge the apparent winner’s height by two pixels and reduce the other by two. The screen requires the same direction throughout. No frequency, equivalence or lexical inference follows.

Run here with Python 3.10+, Pillow, NumPy, SciPy, DejaVu Sans, native pack v1 (SHA-256 begins `8f29fb61`) and the [29 Yale TIFFs](TIFFS.sha256) in numbered archives 1, 2, 4, 5, 7, 8, 9, 11, 12 and 13.

```sh
python screen.py PATH_TO_PACK
python measure.py ZIP_DIRECTORY
python compare.py
python guides.py ZIP_DIRECTORY
python stress.py ZIP_DIRECTORY
python example.py ZIP_DIRECTORY
```

The last three scripts are follow-up checks. The vertical shift check covers pairs 14, 43 and 70 only. Pair 14 loses settings and has an intrusion near the f39r left edge. Its apparent reversal is uncertain.
