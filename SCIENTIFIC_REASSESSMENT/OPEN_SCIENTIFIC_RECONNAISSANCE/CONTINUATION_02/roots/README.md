# Two roots exchange places in size

[René Zandbergen](https://www.voynich.nu/q19/index.html#f102r2) already paired [f18v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006109) with 212 and [f23r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006118) with 213 at the foot of [f102r2](https://collections.library.yale.edu/catalog/2002046?child_oid=1006251). [Nick Pelling discussed the pair in 2010](https://ciphermysteries.com/2010/02/17/rene-zs-bifolio-surprise). We asked what travels with each drawing if we set aside their order on the sheet.

**The smaller of the two large roots becomes the larger of the two small roots.** The pair retains its order and distinctive details while losing its relative scale. In particular the left miniature is surprisingly close to the width of its large counterpart, relative to leaf height.

![Four equal-pixel-scale strips with the selected endpoints marked above each drawing](widths.jpg)

| Drawing | Approximate horizontal span, image pixels | Span / local leaf height |
|---|---:|---:|
| f18v | 1,650 | 0.45 |
| 212 | 1,500 | 0.45 |
| f23r | 1,900 | 0.53 |
| 213 | 1,000 | 0.29 |

[Endpoints and dimensions](spans.tsv) measure the horizontal reach of the body and projecting tips, stopping at the right cut face on f23r. Including its fine trailing strand would increase the difference. Each strip shows the same number of image pixels. To check changes in photographic scale, the last column uses the first and last light pixels in a nearby vertical through the leaf. Edges slope and the foldout is uneven. The near equality at left is approximate. Even allowing 40 pixels at each endpoint in the unfavorable direction leaves the width ranking reversed.

A single proportional reduction of a two-page model would preserve the ranking. Separate redrawing, possibly to fit the available strip, is plausible. We cannot tell whether the large drawings came first, whether the artist worked left to right, or whether both versions used an earlier model. The same side of a loose sheet could show both large drawings regardless of its later position in a gathering.

## Pairing by anatomy

![f18v and 212, each enlarged to fit the column](bulb.jpg)

**f18v and 212.** Follow the upper edge to the right of the bulb. A short hook is followed by a longer, swept spur, a row of plain uprights and then wavy projections. At the far right a narrow tail curls back under the body. This handed succession is the best evidence for the individual identification. Between the swept spur and the first waving projection I count **four** plain uprights above and **three** below. The lower hooks and the spray at the right end also change. A literal tracing would have to explain these changes.

![f23r and 213, each enlarged to fit the column](bar.jpg)

**f23r and 213.** Both have a long bar with pale oval ends, repeated pale faces along its side and fine, often crossing strands hanging beneath. On f23r the bar comes in two similar halves with a conspicuous central joint. Each half has a trumpet-shaped socket above it. In 213 I can follow just one faint branching stalk near the dark fold. I would leave both the disk count and the precise construction of this joint open. This correspondence is weaker than the first.

[Nearby alternatives and both miniatures in place](context.jpg) show how easy it is to find spikes, hatching or cut ends elsewhere. Swapping 212 and 213 loses both the bulb-to-returning-tail sequence and the bar with repeated crossing strands. The detail plates enlarge each crop separately.

## A tempting coincidence one line down

The two short inscriptions sit to the right of the bulb and to the left of the faint stalk. Taking the conventional assignments, the line immediately **below** each previously selected `qokeees` contains the longest opening of its own label found anywhere on that page in ZL, after closing divisions. This was noticed while reading the passages. The prefix rule was chosen afterwards.

![The two passages and both labels between the drawings](writing.jpg)

| ZL row | Opening of 212, `koldarod` | Opening of 213, `odalydary` |
|---|---|---|
| f18v.7 | `koldar` in `qokol.dar.dy` | `od` |
| f23r.10 | `ko` | `odal` in `yteain.odal.chal,dy` |

Several checks change how much this is worth.

- All five renderings retain these two partial matches in their own alphabets. RF and GC also tie the second at f23r.11 across a division. ZL has an unresolved `[a:o]` there. These readings concern the same ink.
- Holding divisions fixed reduces the first match to `kol`. The **other** page then does better with `kold` in `qokoldy` at f23r.4. Allow arbitrary label substrings with divisions removed and f18r alone ties both matched lengths with `oldaro` on .1 and `ydary` on .8.
- In 3,885 ZL prose rows, `koldar` occurs on four, `odal` on 100. Only f23r.10 has `odal` followed later by `ydary`. Reconstructing the label from `odal.chal,dy<->dar.ykain` requires discarding `chald`, crossing the flower and taking just the initial `y` of the next group. RF reads the label `odalydyry`. The apparent full match depends on too many choices.

The [earlier negative result](../../CONTINUATION_01/leaves/README.md) stands. Neither complete label occurs even after joining divisions within prose rows. The **drawing** comparison deserves priority. For an independent check, look for another adjacent pair whose widths would exceed the available strip if both retained their large relative scale. Which details survive compression there?

## Replay

Run `python compare.py PACK TIFF_DIR` here with Pillow and DejaVu Sans. [Source and crop boxes](compare.py) verify the supplied transliteration pack and the three Yale TIFFs by SHA-256. [Native passages](lines.tsv), [all four faces and both assignments](peak.tsv) and [concordance](check.tsv) give the comparisons. The search uses literal characters within individual P0 rows, removes comments and paragraph markers, masks bracketed alternatives and extended codes and, unless specified, closes dots, commas and drawing interruptions. These are selected examples, with no calibrated probability attached.

Photographs from Beinecke Rare Book and Manuscript Library, Yale University, MS 408.
