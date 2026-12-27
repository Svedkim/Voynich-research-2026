# Which part of the opening predicts the return?

[Earlier Cancer comparison](../../CONTINUATION_08/rings/README.md) · [Z11 and Z12](../../LIVING_DISCOVERY_REGISTER/ZODIAC.md#z11) · [Prediction recorded before counting controls](plan.md)

**Dark Taurus offers a comparison inside one inscription.** On f72r1.18 three groups ending in `s` lead to three groups starting with `a`. Only the third has immediate `aiin`.

| ZL and both RF readings with commas joined | Continuation |
|---|---|
| `okeeols` | `aroly` |
| `okees` | `alaiin` |
| `oteos` | `aiin` |

On this one band the second and third continuations reproduce the two delays seen on [Cancer](../../CONTINUATION_08/rings/README.md), two extra letters and none. The openings differ. GC divides the third opening and IT reads `okees.al.aiin` after an interruption. This is the only ZL band where exchanging the observed `a` continuations among final-`s` openings could change the number of `oteos` hits. Cancer .34 has two immediate successes, leaving nothing to exchange. GC instead supplies Leo .20, where ZL reads `oteor`. [Compare all five readings](openings.csv).

## Two decisions hidden in one pair

Does the next group begin with `a`? If so, does it start with `aiin`? Remove left groups ending in `oteos` or `okeos`, including longer forms. Compare other final-`s` groups against the starts available in their own rows.

| ZL comparison | Observed after final `s` | Expected from same rows |
|---|---:|---:|
| Zodiac running bands, next starts with `a` | 14/54 | 4.75 hits |
| Of those `a` starts, immediate `aiin` | 3/14 | 2.26 |
| P0 outside the panels and f107, next starts with `a` | 163/688 | 47.95 |
| Of the readable `a` starts, immediate `aiin` | 79/162 | 71.67 |

The first prediction travels to prose in all five readings. The second step is weaker. With all left groups at least five characters long, ZL prose gives 67 initial `a` hits against 22.49 expected, then 27 immediate `aiin` against 26.83 expected. Only four rows can change the second count. In the zodiac even the first step loses its advantage when the sole rival is final `r` (14 observed, 14.18 expected). Including `oteos` again, seven of eleven eligible ZL instances lead into `a`, four of those seven to `aiin`. With final `s` and the initial `a` fixed, the same-row expectation for those four hits is 3.33. Only Dark Taurus can move that number. [All comparisons](starts.csv).

**Band check.** After removing the two openings as above, four ZL panels retain eligible `a` starts on both extreme bands. Pisces and Sagittarius tie at zero. On Dark Taurus the outer rate is 3/7 against 0/3 inside. Gemini gives 1/4 against 0/2. Gemini retains this direction in all five readings. IT reverses Dark Taurus with one inner opportunity. Both panels are on f72r. This gives no general inward preference among these controls. Cancer’s inner controls disappear because its other `aiin` runs occur *inside* longer groups. [Every panel and abstention](bands.csv).

## A new lead from the letter before the last one

Ignoring divisions brought out a difference in the controls. After `l`, the next character is `a` in 67/311 zodiac positions versus 421/8,345 in P0. After `s` the rates are closer, 42/104 and 734/1,923. Looking back one position suggested comparing `ola` with `ala`, then `ora` with `ara`. This search was **exploratory**. [Adjacent characters](undivided.csv) · [Longer windows](stems.csv) · [ZL locations](sites.csv).

Here is the clearest result after restoring divisions. Take two complete P0 groups. The first ends in `r` and the second begins with `a`. Does the letter before `r` distinguish cases where that second group is exactly `aiin`?

| Reading | After …`or` | After …`ar` | Leaves favouring `or` / `ar` / tied |
|---|---:|---:|---:|
| ZL | 63/153 | 46/308 | 24 / 3 / 4 |
| RF expanded | 81/197 | 67/356 | 23 / 4 / 6 |
| RF reduced | 83/211 | 79/441 | 24 / 8 / 4 |
| GC equivalents | 91/217 | 73/397 | 26 / 4 / 7 |
| IT | 95/224 | 72/388 | 28 / 5 / 5 |

**The gap narrows on the same line.** Require a row with both endings, each followed by a complete group starting with `a`. In ZL the comparison falls to **7/30 versus 6/36**. Seven rows favour `or`, four favour `ar` and seventeen tie. The excess above same-row expectation is only 1.33 hits. IT even reverses slightly at 9/42 versus 12/54. The larger pooled difference could reflect distinct local repertoires. This restriction also drops most of the opportunities, so a smaller effect within rows remains plausible. [Within-row controls](within.csv).

- **Reading dependence.** On f55r.2 ZL gives `or.aiin` and `ar.al`. RF reduced reverses them to `ar.aiin` and `or.al`. IT gives `or` twice. Restricting to rows with just one eligible pair in each reading and agreement on both the predictor and the outcome gives **38/74 versus 21/116**. This [190-row subset](shared.csv) selects for agreement and does not guarantee precise stroke alignment.
- **Rivals.** Removing second groups starting `ar` or `al` leaves 63/101 versus 46/142 in ZL. Requiring identical material before the final two letters within each leaf weakens the leaf comparison to 11 versus 6, with two ties. Without conditioning on the next `a`, the rates are only 63/1,567 versus 46/1,783. [Complete groups and controls](complete.csv).
- **Back to the rings.** The same complete-group comparison in ZL yields 2/7 versus 2/26. RF expanded gives 1/4 versus 3/28. Pooling `l` and `r` in undivided ZL windows produces 20/45 versus 14/77, falling to 3/15 versus 4/36 without f72. Requiring no transcribed division anywhere in the window gives 13/18 versus 8/10. The apparent advantage can disappear.

For future comparisons of `aiin`, match the local row as well as the preceding two characters and initial `a` where possible. The pooled result alone gives little guidance about a single reading. It cannot adjudicate the disputed `o` or `a` on Cancer. A new passage with corresponding openings and several rival continuations on each band would carry much more weight.

## Replay

Run `python3 replay.py PATH_TO_V1_PACK` here with Python 3.10+. The [script](replay.py) checks the native pack digest. Primary choices are first bracket readings, joined commas, no wrap, no crossings of unreadable material. Left groups must be alphanumeric. Starts need a readable first character, then up to four readable characters inside that group for the second step. A shorter complete group counts as a miss. Complete comparisons require both groups readable. GC uses `okcos`, `ohcos`, `oy`, `ay`, `oe`, `ae` and `am` for the corresponding forms. The undivided adjacency count skips `s` of `sh` outside GC and masks endings in either selected opening. Longer windows require a full readable tail even for misses. Site positions start at one after stripping divisions and retaining barriers.

For each row the expected count is the number of selected left groups times the fraction of eligible continuations that succeed. Standardized differences use the summed variance under within-row reassignment. These are descriptive baselines. Adjacent pairs overlap and reassignment need not yield writable sequences. In the leaf comparisons, sum observed minus expected for `o` within leaf and middle character, additionally holding the junction fixed in the matched columns or the earlier prefix fixed in the prefix check. Tally signs only for leaves with both choices in at least one stratum. The within-row control substitutes individual rows for leaves and restricts both denominators to rows offering both choices. Leaves pool faces and foldout panels. They need not be independent. The two RF versions are related readings.
