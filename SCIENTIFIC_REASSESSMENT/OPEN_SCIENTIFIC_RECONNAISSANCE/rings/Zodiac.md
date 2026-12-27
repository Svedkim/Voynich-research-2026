# The same short passage near ten o’clock

**Exploratory observation · MS 408 · 14 December 2026**

Trace the outer writing clockwise on [Libra, f72v1](https://collections.library.yale.edu/catalog/2002046?child_oid=1006205) and [Scorpio, f73r](https://collections.library.yale.edu/catalog/2002046?child_oid=1006206). The small closed loop just before the tall double stem starts a similar passage on both diagrams. Each begins about 21° above the left horizontal. In the crops below, read from lower left towards upper right.

| Libra · Yale 1006205 | Scorpio · Yale 1006206 |
|---|---|
| [![Libra outer ring](Libra.png)](Libra.png) | [![Scorpio outer ring](Scorpio.png)](Scorpio.png) |
| First loop at (551, 1277) | First loop at (362, 1358) |
| Next group at (622, 1118) | Next group at (442, 1208) |

The [Libra passage](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3855) is the first pair in the modern ZL transcription. The [Scorpio passage](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3905) is near the end, with only one group after it. [Takahashi’s text as displayed by Voynich Lab](https://voynichlab.com/en/folio/f72v1.html) puts the Libra pair last. The project’s IT2a file places it first. The physical correspondence survives the choice of where to cut a circle into a line.

| Witness | f72v1.1 | f73r.5 |
|---|---|---|
| ZL3b and IT2a | `oteos.alar` | `oteos.alar` |
| GC2a in its own alphabet | `okcos.aeay` | `okcos.aeay` |
| RF1b reduced, derived | `oteeos.alar` | `oteos.alar` |

The first group is faint on Libra. The extra curve in one reading remains open. These are readings of the same two inscriptions. The neighboring groups differ. In the [current order](https://voynich.nu/folios.html), the diagrams sit across a [quire 11](https://www.voynich.nu/q11/index.html) to [quire 12](https://voynich.nu/q12/index.html) boundary. That does not establish the order of production.

**A revealing third case.** In the circular writing of the twelve zodiac panels, all three EVA versions have a separate `alar` just once on each of the final three panels and nowhere else. On [Sagittarius, f73v](https://collections.library.yale.edu/catalog/2002046?child_oid=1006207), the [sequence](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3982) changes to `otedchor.alar`, on the innermost ring. Here `alar` starts around 325°, compared with about 299° and 302° on the two outer rings. Any simple rule requiring a fixed ring or precise bearing of `alar` fails this check.

### How unusual is the match?

Across the twelve outer rings in ZL, joining uncertain gaps, retaining clear ones and including the pair across each transcription seam gives 408 legible pair positions. Only two pair types recur across panels. The other, `al.oteey`, occurs on both [Taurus diagrams](https://collections.library.yale.edu/catalog/2002046?child_oid=1006203) around 24° and 14°. Splitting uncertain gaps produces five recurring types. `oteos.alar` remains the longest by EVA character count. Under RF only the Taurus pair survives. If we discard spacing and allow arbitrary substrings, 21 of 66 ZL panel pairs share at least one stretch of nine letters. We noticed the words before checking the angles. Neither the words nor the angular tolerance were specified in advance.

**Interpretation.** Local reuse of an expression or a visual model could explain the first two placements. Both rings have a transcription seam in the upper left, a natural place to start or finish writing. Familiar forms or a chance overlap could produce the same observation. It would be worth checking whether recurrent expressions follow the diagram’s orientation or the writer’s starting point on diagrams where these diverge. The evidence supplies no zodiac translation, date or production direction. No f73 label-role, ordinal or neighbor replication was run.

**Measurement.** Coordinates use original TIFF pixels from top left. Crops are pixel-identical extracts at (440,860), 335 × 550 and (290,1010), 320 × 460. Rough centers from the overall circular outlines are (1645,1695) and (1264,1716). Bearings clockwise from the top of the scans for the first loop are 290.9° and 291.6°. Shifting each center by 40 pixels in each axis gives about 288–295° across both. This sensitivity range omits camera tilt and parchment distortion. The defensible claim is a shared sector.

### A more dramatic claim that weakened on inspection

[d2kx](https://github.com/d2kx/voynich-research/blob/7489d4fdc2371fa391b2ccb527a7bde9d1445d9c/notes/DECODING_ATTACKS_SYNTHESIS.md#L64) reported three successive [Pisces](https://collections.library.yale.edu/catalog/2002046?child_oid=1006200) labels in the same order in [f107r.11–16](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L7318-L7326). The three prose forms are real. ZL places `otaram`, `otaral`, `otalar` at positions 12, 27 and 51 in this passage when both kinds of gaps split groups. The first two are line endings. The forms span a paragraph break.

The [labels at f70v2.22–24](https://github.com/Svedkim/Voynich-research-2026/blob/main/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt#L3502-L3510) give `otar.am`, `otar,al`, `otalar` in ZL. RF and IT read the first as `atar.am` and `sar.am`. A fold crosses the opening of that faint label. The nearby circular text .21 has `otar.am` in all three EVA versions, a [previously noted resemblance](https://thevoynich.org/resources/readers/voynich_cross_section_application_2026-11-27/pages/compare_pages.html). Substituting that reading from another register would break the claim of three consecutive labels. A fourth label, `otalam`, does not continue the correspondence anywhere on f107r as a separate P0 group in those readings.

The [quoted probability](https://github.com/d2kx/voynich-research/blob/7489d4fdc2371fa391b2ccb527a7bde9d1445d9c/tools/attack4_zodiac_decan_decoder.py#L436-L448) is written into the code as a constant. The later [scanner](https://github.com/d2kx/voynich-research/blob/7489d4fdc2371fa391b2ccb527a7bde9d1445d9c/tools/attack5_sequential_tuple_scanner.py#L109-L122) joins every zodiac label internally while splitting prose on both gaps. It uses [overlapping 80-group windows](https://github.com/d2kx/voynich-research/blob/7489d4fdc2371fa391b2ccb527a7bde9d1445d9c/tools/attack5_sequential_tuple_scanner.py#L250-L257) and [reports](https://github.com/d2kx/voynich-research/blob/7489d4fdc2371fa391b2ccb527a7bde9d1445d9c/data/attack5_sequential_tuple_scanner.json) 80 source sequences and 29 forward versus 25 reverse pairs overall. These figures do not calibrate the selected resemblance. Keep it as a string comparison only.

[Reproduce the checks](zodiac_check.py) · [Recorded output](zodiac_results.txt). Run with Python 3.9+ and the [native project pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) as the sole argument. The script uses first alternatives and accepts lowercase alphabetic groups only for the pair counts. The twelve outer loci are listed explicitly. The angular calculations use manually located points.
