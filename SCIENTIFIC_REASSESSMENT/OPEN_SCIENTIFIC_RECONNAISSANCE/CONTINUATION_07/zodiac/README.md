# One pair leads across panels. What happens within a panel?

**The recurrence survives keeping word divisions and removing the length restriction.** Among all adjacent pairs of complete groups on 36 circular running inscriptions, `oteos.aiin` reaches more distinct zodiac panels than any other pair in each of the five readings. Removing just the three panels of f72r eliminates its sole lead in all five.

## What else travels?

Count each pair once per panel. Join uncertain commas, keep dots and stop at the editorial cut. The ZL inventory gives 783 eligible pair positions and 778 distinct pairs. Only four types occur on multiple panels.

| ZL pair | Panels | Locations |
|---|---|---|
| `oteos.aiin` | 3 | Pisces f70v2.32, Dark Taurus f72r1.18, Gemini f72r2.6 |
| `al.oteey` | 2 | Light and Dark Taurus f71v.1 and f72r1.1 |
| `ar.al` | 2 | Pisces f70v2.32 and Light Aries f71r.1 |
| `oteos.alar` | 2 | Libra f72v1.1 and Scorpio f73r.5 |

The lead holds under all 30 combinations of reading, comma treatment and joining or cutting the circle. These are correlated checks on the same ink. With commas joined and no wrap, the target reaches 3 panels in ZL, 5 in each RF, 4 in GC as `okcos.am`, and 6 in IT. Only Pisces and Gemini are common to all as that complete pair. The Taurus and Libra–Scorpio comparisons already figured in earlier investigations.

The distinction between panels and leaves matters. All target hits belong to f70 or f72. Omit f72r and ZL falls to one panel against two for its best rival. The other four readings tie their best rivals. Omit the entire leaf f72 and every reading drops to one panel. A different pair, RF `ar.aly` and GC `ay.ae9`, reaches three leaves on three different kinds of ring. ZL has `to,ar.oly` and `chchs,ar.aly` at two of those locations.

Ignoring divisions restores the five ZL panels in the assessment. Two other nine-character strings reach three leaves. `eosaiinch` reuses part of the target on Dark Aries and Dark Taurus and adds f73r.5. The all-outer `oteodyshe` depends on the reading of Leo f72v3.1. Overlapping runs supply no independent votes.

[Complete pairs across panels](pairs.csv) · [All counts](census.csv) · [Competing sequences](rivals.csv) · [Editorial sensitivity](sensitivity.csv) · [Face and leaf omissions](omissions.csv)

## Does the innermost ring explain the continuation?

Count immediate `aiin` among readable ZL starts of `oteos`. “Last” means the innermost running inscription, even if figures continue inward. Each matched comparison retains only units containing eligible starts in both bands.

| Required evidence | Outer | Last | Shared units |
|---|---:|---:|---|
| Five letters anywhere | 1/10 | 4/4 | Unrestricted |
| Same face, five letters | 1/2 | 4/4 | f70v, f72r |
| Same panel, five letters | 0/1 | 1/1 | Dark Aries |
| Same face, complete first group | 1/1 | 2/2 | f72r |
| Same panel, complete first group | — | — | None |

Dark Aries compares `oteoshey` to `oteosaiin`. This cuts through `sh` on the outer ring, where GC has `okco2c9`. Neither ZL prefix is a whole group. With a complete prefix, only IT supplies any matched outer versus last panel, Libra. Its two outer continuations begin `alar` and `alal`, its last `aiin`. ZL reads `oteo,r,aiin` there. The Light Aries `oteos.arar` label falls outside this inventory. Its running `oteos` on f71r.12 belongs to an intermediate band.

[All starts in context](prefixes.csv) · [Matched comparisons](matched.csv)

## Cancer gives a second local comparison

The same short inner inscription contains two related openings with immediate `aiin`. Look farther out on that panel and both openings recur with extra material before `aiin`.

| Complete opening | Farther out, ZL | Innermost, f72r3.34 |
|---|---|---|
| `okeos` | Outer .1 · `okeos.alaiin` | `okeos.aiin,olaiin` |
| `oteos` | Intermediate .14 · `oteos.cheo,l,aiin` | `oteos.aiin,koly` |

All five readings preserve both immediate versus delayed continuations in their own notation. RF and IT give `olaiin` on .1. GC gives `ohcos.oeam` and `okcos.1co,e,am` against `ohcos.am` and `okcos.am`. The ZL commas mean that neither inner example qualifies as the complete pair under the joined rule. The fragment following each opening is the relevant observation.

Of seven ZL panel and complete five-character group combinations with readable continuations on both the last ring and an earlier one, these are the only two with immediate `aiin` on the last. Leo gives the reverse for `oteor` on .20 and .33, with `aiin` then `cheor`. Other readings change the .20 prefix.

The two Cancer observations share one unusually rich row. Four of its 43 eligible nine-character windows end in `aiin`, including two after other prefixes. The alternate `okeos` was chosen after inspecting this panel. These comparisons leave open local repetition, formula and layout effects. The evidence supports a recurring short sequence. The role of ring position remains unresolved.

[Cancer details](cancer.csv) · [All matched five-character groups](controls.csv) · [Other windows ending in the same sequence](tail.csv)

## Replay

Run `python -B compare.py PACK` here with Python 3.10+ and the original v1 pack. [Code and input digest](compare.py). Use 12 zodiac panels and Cc rows in file order. Remove clock annotations and braces, take first bracket alternatives, and block crossings of unreadable marks, extended codes and other annotations. A face pools panels such as f72r1–3. A leaf pools both faces. Neither guarantees independent production.

In the census, `letters` ignores dots and commas in nine-character windows, seven in GC. `whole_pair` requires groups of lengths 5 and 4, or 5 and 2 in GC. `any_pair` permits every length. Sensitivity joins commas, splits them, or excludes groups containing them, optionally admitting the last-to-first pair. In matched counts the denominator always needs enough legible characters for the window. The whole-prefix rule requires a complete first group. The whole-pair rule additionally requires a complete second group for a success. Prefix positions start at one after removing divisions, including barriers. Controls show the next four characters, two in GC, irrespective of divisions. All searches are retrospective.

## Additional check on the alphabet

The main tables require alphanumeric fields. This can discard legitimate nonalphabetic codes, especially in GC. [A second implementation](literal.py) retains extended codes and special characters literally within fields, rejecting unreadable material. It also varies taking the first bracket alternative versus blocking the entire affected group. The target remains the unique leader by panel count under all [60 combinations](literal.csv). This repeats many of the same decisions on the same occurrences. It adds no new physical support.

[Photographs and bearing comparisons](../photo/README.md)
