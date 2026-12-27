# r391 · What the reconstructed shapes establish

**Repeated use of a mask shows that a model can describe several patches with one shape.** A writer could have treated the resulting forms alike, distinguished them, or combined each with adjacent strokes. The reconstruction does not decide among those possibilities.

## Two releases, different denominators

The [4 December assessment](sources.md) concerns [743d8a7](https://github.com/silveremartin-dev/VoynichDuctus/tree/743d8a7b0e25d267e8b3cef4f76adc87f11f4e3e). The official Learnable Typewriter notebook, code cells headed 2 and 3, fixes **32 masks of 56 × 44** before fitting. It selects the first 40 of 225 annotated sides in folio order, f1r through f21v with f12 missing. This is the eligible input list. Scan availability and row filters can reduce it. **f57v was outside that selection.**

- The inputs are bundled scan JPEGs processed for reverse-side interference and ink contrast. XML word rectangles are scaled to an estimated page area and grouped by height. A gap over 10 nominal mm splits a row. Fewer than three boxes, size failures and a high green-pixel fraction exclude crops. The retained image strips contain real graphical variation, with editorial influence on what enters the frame.
- The notebook sets the text label to empty and supervision off. The running line number modulo ten assigns 0 to validation, 1 to test and the rest to training. The same page can occur in multiple sets. Character-error evaluation is disabled. The notebook clones shallow repositories without fixing both dependency revisions. The preserved code establishes a recipe, with no complete run or holdout audit.
- The authors report 600 epochs and all 32 active. Template use counts were unavailable. Earlier settings yielded dots or fragments. The existing assessment records a recurring two-stem gallows in a reconstruction and two different inputs rendered as similar curves. These examples support reuse and loss of shape detail. The advertised 100% supplies no unseen-folio character numerator or denominator. The 69.6% mean Level A ink overlap and 63.95% whole-word figure on f1r concern the separate geometric engine.

A further version trap concerns the early viewer. The archived assessment dates its prebuilt Explorer and five coordinate packages to 02:45 UTC, before the 13:40 v4 ink change. The packaging list omitted neural PNGs and the viewer could fall back to the ordinary scan. A later release of input lines at 18:40 does not expand the evaluated scope of the earlier example. Neural Ink uses synthetic curves on parchment patches. Its sensitivity to genuine faint strokes and false joins remains unknown.

The later [VDI-1 pin](https://github.com/silveremartin-dev/VoynichDuctus/tree/a80246d078ccda8f0b43b7655e952b6c7b47f304) records **56 raw sprites and 55 retained**. The packaged training index has 3,950 strip names with 216 page prefixes, including two f57v names. Neither actual training exposure nor checkpoint lineage follows from availability. The separate 4,334 inference crops are described in [coordinates](coordinates.md). The 32-mask result cannot be assigned to these later placements.

## f57v.3 · What counts as a position?

The saved transcription comparison uses **69 fields** separated by `<->` in IT2a-n (Takahashi). These include **15 literal question marks** at positions 10, 13, 14, 17, 27, 30, 31, 34, 44, 47, 48, 51, 61, 64 and 65. The last pass has 18 fields. Removing the placeholders for this comparison alone leaves 54 labels. They agree in order with one contiguous run of 54 Voynichese XML **word** boxes, zero-based indices 52–105 on the 1175 × 1500 XML canvas.

| Pass | IT position, from 1 | XML index, from 0 | XML and ZL centre | GC/v101 centre | Following IT field |
|---:|---:|---:|---|---|---|
| 1 | 9 | 60 | f | f | ? |
| 2 | 26 | 73 | f | w | ? |
| 3 | 43 | 86 | p | g | ? |
| 4 | 60 | 99 | p | g | ? |

Each next XML record already reads `t`. There is no separate intervening box for ZL's following group `@169;v`. Some of its ink could be in an adjacent box. The agreement after deletion is an annotation correspondence. It does not prove direct copying between editions, the absence of the omitted marks, or that a field, rectangle, EVA code, model mask and writer's character coincide. The [OCR atlas](ocr.md) scores a different partition of this ring. Its 64 ZL fields, 68 space-stripped symbols and 81 output characters count still other objects. Neither method repeats the earlier masked-neighbor test.

## Which catalogue can be joined?

The following counts come from the **later** release. A class–page pair is present if a saved page contains at least one assignment of that class. A count of assignments and a list of pages containing them are separate checks.

| Channel | What reconciles | Scope or defect | Safe operation |
|---|---|---|---|
| Geometric Quill, 49 `Gxx` | 171,005 assignments, all 49 frequencies agree | Every incidence list differs. 10,725 pairs observed vs 5,343 listed, with 5,464 missing and 82 spurious. Sample fields such as folio frequency total 9,867. | Use final geometric assignments for within-release counts. Rebuild presence from page arrays. |
| Geometric Euler, 63 classes | Frequencies sum to 9,867 induction glyphs | The full page records have no Euler class assignment. | Describe the induction sample only. Never project by shared class number. |
| Neural, 55 `Gxx` | Both Quill and Euler views reproduce 133,059 placements and all 55 frequencies | Actual incidence spans 102–224 sides per class, 10,492 pairs. One view lists every side for every class (1,883 excess pairs), the other lists none. | Count once from placements. The two views share objects. A neural G01 and geometric G01 have separate meanings. |
| Gesteme, `Mxx` | Standalone 13-class catalogue totals 5,429. A five-side workbench word sequence has the same total but matches **0/13** frequencies. | 239,828 exported stroke objects include 140 M14 on nine sides. The full runner ranks gestures within page. Level B stroke IDs differ in membership or multiplicity from saved glyph sequences on 9,699 glyphs, with four more order-only differences. | Retain page, model, object and processing stage. No common cross-page gesture dictionary or historical stroke sequence is established. |

**How the lists diverge.** In the [pinned code](ductus_sources.csv), `glyph_catalogue.py` 739–750 sets page lists from the induction members. The full runner (`run_full_codex_forger.py` 328–350) refreshes frequencies, percentages, examples and ranks while retaining those lists. For sprites, `run_learnable_typewriter_stage3.py` 257–291 assigns the entire processed roster to each main entry and copies ranks and frequencies to the Euler view without computing incidence. A frequency check therefore cannot certify the list of pages or serve as a second analysis of locality.

A chosen quill angle, joins, inferred lifts, regularization and a final raster cannot determine unique movement, pressure or stroke order. A processed-ink filter can help locate an ambiguous detail while changing faint or touching strokes. The underlying photographic evidence still needs a registered comparison for any specific claim.

[check_templates.py](check_templates.py) checks the saved notebook settings, sides, XML and original 69-row alignment, plus the catalogue and strip tables in the archived VDI-1 replay package. It does not load image arrays or reproduce training.
