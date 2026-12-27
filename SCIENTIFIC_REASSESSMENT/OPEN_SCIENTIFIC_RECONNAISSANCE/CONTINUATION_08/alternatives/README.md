# Let the comparison work both ways

[Opening investigation](../herbal/README.md) · [Paired positions](both.csv) · [Same signs in another order](frames.csv)

## Does a different ending require a different division?

The f18 investigation began with two groups on one side and one on the other. I repeated a narrower spelling comparison while allowing **one or two groups on either side**. In the first one or two whole groups of a P0 line before any drawing, require a common initial string of at least five lowercase EVA characters, followed by exactly `or` on one page and `y` on another. No initial deletion. No other change. Preserve dots when counting groups. This excludes the second f18v seed by design. Commas and other special characters inside a field are ineligible.

| Distinct shared strings within each comparison | One vs one | Two vs two | Two vs one | One vs two |
|---|---:|---:|---:|---:|
| ZL | 12 | 9 | 6 | 1 |
| RF expanded | 12 | 10 | 8 | 1 |
| RF reduced | 12 | 13 | 9 | 1 |
| IT | 15 | 18 | 9 | 3 |

The left side always ends in `or`. One string can appear in multiple columns. The [full table](both.csv) contains location pairs, including frequent repeats, so counting raw rows would give disproportionate influence to forms like `qokee`. The four EVA renderings describe the same manuscript. GC uses different units and was checked only at the selected examples.

**The sharpest counterexample uses the very same starting point.** ZL and IT give `dar.cheor` at f102v2.32. Both find `darchey` at f76r.30 and `dar.chey` at f108v.29. Both RF versions retain the two different divisions on the y side but read `dor.cheos` at the source. GC distinguishes details. This resolves the narrow editorial question. The ending alone cannot determine a unique division. The three openings need not be versions of a common historical expression.

Three of the six ZL two-to-one examples come from f18, including both new recto comparisons. Requiring material to remain from the second field after stripping the suffix also removes `ycheeo.or` elsewhere. The sole ZL opposite comparison, `solsheor` on f87r.8 against `sol.shey` on f76v.41, fails in RF and IT. The apparent direction is sensitive to the choice of examples. The limited counts cannot distinguish a production preference from the vocabulary or editorial habits.

## An unexpected connection on f103v

Following the IT opposite comparison from f31r.13 to f103v.37 brought up the same two stretches of writing as [the fixed-neighbour investigation](../middle/README.md). Here they alternate with the **other** one in the middle.

| Location | RF reading |
|---|---|
| f75v.47 · M1 | `qokain.olshey.qokain` |
| f80v.31 · M5 | `qokain.olshey.qokain` |
| f103v.37 · T1 | `olshey.qokain.ol.shey` |

![The line through the middle begins at left with the first oval and tall loop. The upper strokes from the next line come close underneath.](star.jpg)

Find the first two loops in the middle row. The gap after them is visibly tighter than the corresponding gap after `qokain`. This was [anticipated from the transcriptions](BEFORE.md). In eight settings at luminance 145 the four successive gaps measure **13–14, 28, 29–42 and 34–37** clear columns. The internal comparison holds in all 24 original settings and all 24 additional lower-cutoff checks. Both outside gaps around `qokain` exceed the first internal gap in 20/24 original settings. There are three ties and a reversal, so that stronger forecast is imperfect. At 165 some bands pick up enough noise to reduce a gap to zero. At 115 faint strokes drop out. No stroke contact is inferred.

The RF files give the contrast directly. IT divides both copies. ZL requires taking the first choice at `sh[e:?]y`. GC has a comma then a dot here and distinguishes the middle of f75v.47 by a curve. Under the specified allowances f80v and f103v retain the two arrangements across all readings when first alternatives are accepted. The [bounded search](frames.csv) gives no additional P0 loci. This is a striking arrangement of short runs. It provides no reading direction or evidence of deliberate reversal. The next group on f103v is `qokeshe`, so shifting the window also gives `qokain.ol.shey.qok…` in the familiar order. Rows .35–36 already contain similar material. The two flanks of each `olshey` differ on f103v, leaving T04 open.

## Replay

Run `python both.py PACK.txt` and `python star.py TIFF_DIRECTORY PACK.txt` in this directory. [both.py](both.py) matches whole fields in native EVA lines. Count unique (reading, stem, left group count, right group count) combinations for the table. [star.py](star.py) allows one dot, comma or no division inside `olshey`, requires dots between the three runs, and tests native brackets and first alternatives separately. GC uses `oe2c9` and `4ohan`. The image is [Yale 1006255](https://collections.library.yale.edu/catalog/2002046?child_oid=1006255). [Measurements](star.csv) use two body bands, with or without a three-pixel median filter and at least two or three pixels below the cutoff. The initial grid covered 145, 155, 165. The critic added 115, 125, 135 for sensitivity. The photograph and alignments were selected with readings known. This is a search for alternatives, without a rarity estimate.
