# Two motifs exchange places. Do their labels follow?

**The labels fail to travel literally.** Two fresh AI readers, working separately with the writing hidden, singled out the same possible reversal. In the second row of green plants on f100r an arch of narrow leaves comes before three tiers of hooked leaves. On f100v a denser hooked cluster precedes a more open arch. The readings suggest a testable resemblance. Neither reader was confident these were the same individual plants.

[Original masked overview](initial.jpg) · [Numbered reference](survey.jpg) · [Predictions recorded before opening the label strings](BEFORE.md)

[![Masked colour patterns and the underlying scans with the four candidate labels](reveal.jpg)](reveal.jpg)

## What was forecast and what appeared

The proposed test was literal preservation of the **complete entry** at the new location. On the source page take the second and fifth specimens after the jar. On the receiving page use the top row and count from the left again. The source assignments rest on the photographs and ZL record order. They have no independent semantic key.

| Source in ZL | Following the motif | Keeping rank |
|---|---|---|
| Arch, f100r.7 `chalsain` | Fourth on f100v, `solsy` | Second, `chols` |
| Hooks, f100r.10 `dakocth` | Third on f100v, `opchor` | No fifth label in this row |

Only the arch gives two eligible opposed destinations. The alternative leftmost f100v spray reads `tolchd`. The weaker f101v candidates read `otaldy` and `otol` at .2 and .3. Rank five there is `dokor`. None preserves either source entry. These are **rows**, with no defensible circular bearing. Angular tracking was untestable. No replacement centre or orientation was fitted.

**A useful limit appeared after the reveal.** Comparing every complete plant-label record on these three page IDs gives no cross-page exact match in any of the five files. Counts are 17, 13 and 18 respectively. Thus misassigning the side of a plant within a page cannot rescue literal equality of whole entries here. It also means these rows have no matching text with which to choose between the two destinations. Neither rule wins. The paired motifs vary in outline and number. The same leaf or plant is unproved. The texts might be descriptions, instructions, names or something else. All three IDs belong to sheet S2, including opposite sides of f100.

[Outcomes and alternative readings](outcomes.csv) · [All 48 records in each file](labels.csv) · [Page comparisons](page_control.csv)

## How the choice was made

The two readers saw the [twelve-image montage](initial.jpg) and could inspect individual filtered images. The first was directed to focus on images 1006248–52. The second could inspect all twelve. They had no transcriptions, raw TIFFs or messages from each other. Reader one assigned moderate confidence to the principal reversal and lower confidence to the f101v extension. Reader two assigned low confidence and proposed the leftmost alternative. The coordinator inspected low-resolution blurred layouts and colour details as well as editorial label counts. This was a targeted exploratory search with shared model background. The readers’ agreement should not be treated as independent statistical evidence. The [prediction record](BEFORE.md) was stored as Git blob `db93ab50ff2c14ad598b9123860b8d1c32e3e6e5` before consulting the candidate strings in this investigation. This documents the sequence of work without constituting an independent preregistration.

The colour filter suppresses most writing along with valuable roots and stems. Once the full scans are restored, the arch on f100v appears to have a different kind of base from the loop on f100r. The f100v cluster has rounder leaves than the pointed tiers opposite it. Colour alone could select decoration or common leaf habits. The top row has four labels in ZL. The next five form a separate row. The full f101v record spans two scan areas. Edge fragments at panel boundaries were excluded from consideration as separate objects.

## Replay

Run `python -B compare.py PACK TIFF_DIRECTORY` here. The script renders a numbered overview from the twelve original TIFFs, supplies the crops and compares each file’s Lf entries literally after removing inline comments and joining commas. It retains dot divisions, breaks and unresolved alternatives. It does not expand readings selectively. The original unnumbered montage is archived, with the same order and colour rule. Original scans are reduced within 1250 × 560 pixels. Keep a pixel where green exceeds red by more than 3, blue exceeds red, red exceeds green by more than 57 or green exceeds blue by more than 51. The filter is an aid to screening. It cannot establish object boundaries or reproduce reader judgments.
