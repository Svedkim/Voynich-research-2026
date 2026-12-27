# Was a folded sheet a unit of composition?

**The writers seem to have drawn on a shared stock of spellings while working on a sheet. Whether they composed four pages as a single entry remains open.** The resemblance reaches the two outside pages as well as the illustrated opening. A writer could have worked on one subject or used the same forms for a while, finishing each page separately. That is my leading explanation. Nothing here establishes a reading order.

**Confidence is high in the measurements on these pages and moderate in the inference about production.** The strongest competing account is a planned four-page entry. Its best evidence is the excess of spellings on all four pages even when we match the scribe, broad subject, Currier variety and gathering. On closer inspection, pairwise counts already determine the four-page total in these small groups. Page four also lacks a distinctive closing signal. Independent evidence for text crossing a disputed opening or a recurring division specific to the fourth page would shift the balance.

**Completed exploration · 26 December 2026**  
[Layfield and Davis review](../../06_EXTERNAL_LITERATURE/LAYFIELD_DAVIS_REVIEW_2026-12-26/README.md) · [Methods and replay](METHODS.md) · [Page endings](endings/ENDINGS.md) · [All comparisons](effects.csv) · [Checksums](SHA256SUMS)

## A sheet you can check

Unfold the sheet carrying folios 3 and 6. Its inside places **3v alongside 6r**. Turn the parchment over and the two outside pages are **6v and 3r**. The outside pair cannot be the illustrated inner opening. We can also compare the two rectos or the two versos. In each of those comparisons the writing is on opposite faces of the parchment.

Six spellings occur on all four pages of this sheet. Pair folio 3 with folio 7 or folio 5 instead and that number falls to two or one. The three later leaves come from the same gathering, hand, Currier variety and class of illustration.

| Spelling | 3r | 3v | 6r | 6v |
| --- | ---: | ---: | ---: | ---: |
| `chol` | 6 | 2 | 1 | 2 |
| `chor` | 7 | 4 | 4 | 5 |
| `cthy` | 2 | 1 | 3 | 3 |
| `daiin` | 2 | 1 | 3 | 2 |
| `or` | 1 | 1 | 2 | 2 |
| `s` | 3 | 3 | 2 | 6 |

I chose this example after scoring. In the same gathering folio 4 shares only one spelling across four pages with its real partner, folio 5. Pair it with folio 6 and the number rises to five. A reader trying to reconstruct the physical sheets by taking the largest count could go wrong immediately. [All alternatives](four_pairs.csv)

## What reaches the outside pages?

We compared **100 pages on 25 sheets** in nine matched groups across eight gatherings. Each comparison replaces a later leaf with an intact alternative from the same group. Each sheet receives equal weight. The scale below runs from 0 for no shared spellings to 1 for identical inventories. The last column gives the fraction of all 1,492,992 matched assignments with at least as large a gain. These are exploratory comparisons on the same material.

| Pages compared | Real sheets | Other partners | Gain | Upper fraction |
| --- | ---: | ---: | ---: | ---: |
| Inner pages, 2 and 3 | .1699 | .1520 | +.0178 | 0.57% |
| Outer pages, 1 and 4 | .1686 | .1463 | +.0222 | 0.83% |
| Both rectos, 1 and 3 | .1585 | .1519 | +.0066 | 15.20% |
| Both versos, 2 and 4 | .1717 | .1614 | +.0103 | 13.49% |
| **Opposite faces, rectos and versos averaged** | **.1651** | **.1567** | **+.0085** | **9.17%** |
| All four comparisons averaged | .1672 | .1529 | +.0142 | 0.76% |

The planned focus was the comparison across opposite faces. **It is suggestive and sensitive to the measure.** With equal amounts of text the gain is +.0092. Remove groups at both line edges and it falls to +.0047. Remove every spelling also present on the back of its own leaf and it becomes −.0001. Giving frequent spellings more weight makes it much stronger.

The outside comparison is clearer. Nineteen of 25 early leaves score higher with their own late partner than with the average alternative. The outside gain remains positive when we remove every spelling found on any inside page of the matching group. Removing line edges weakens it. The outside gain exceeds the inside gain by .0044, a difference readily seen in other assignments. We cannot rank the two faces reliably. [Sensitivity checks](METHODS.md#how-much-depends-on-the-measure)

## The most striking count, and its limit

For each sheet count every spelling present on all four pages once. There are **155 sheet–spelling matches**, including 76 on just three densely written bathing sheets. We therefore report the herbal sheets separately. These counts are not independent observations.

| What stays together in the comparison | Sheets | Observed mean | Mean with other partners | Assignments reaching the observed gain |
| --- | ---: | ---: | ---: | ---: |
| Whole leaves | 25 | 6.20 | 4.85 | 240 / 1,492,992 |
| Inside and outside faces kept intact separately | 25 | 6.20 | 5.16 | 3,140 / 1,492,992 |
| Whole leaves, herbal only | 22 | 3.59 | 2.60 | 240 / 248,832 |
| Whole faces, herbal only | 22 | 3.59 | 2.84 | 2,738 / 248,832 |

The second comparison preserves the inside spread and the two outside pages as separate pairs, then swaps entire faces between sheets. This breaks the association between the front and back of each leaf. The first comparison does the reverse. Each comparison leaves one possible explanation uncontrolled. The surplus survives equalising text volume, removing each group's most frequent spelling and dropping the first and last groups of lines. Almost every alternative also has at least one four-page match. The informative feature is **how many**.

**Can we hold both relationships fixed?** For each spelling within each matched group, we counted the pages where it occurs by position and the pairs of positions where it occurs together. We enumerated every way to arrange presence and absence consistent with those counts. Retaining just the two leaf pairs and two parchment faces leaves a possible total of 145 to 164. A simple uniform calculation gives 153.4, close to 155. Retaining all six page pairs forces exactly 155. No independent four-page variation remains to test in this sample. This mathematical limitation leaves deliberate four-page planning possible. [Full calculation and assumptions](METHODS.md#can-the-four-page-count-tell-us-more-than-pairs)

## Does the fourth page end differently?

A four-page entry might end especially abruptly. In **21 matched pairs of herbal versos**, the final line on page four ranked shorter relative to its page on seven sheets, longer on eight and tied on six. Twelve final lines on each side already ranked as short as the measure allows. A second measure gave mean shortening of 42.51% on page two and 42.27% on page four. Drawing interruptions change the comparison. A distinctive fourth-page ending remains **unanswered**. [Endings, controls and all exclusions](endings/ENDINGS.md)

## Consequences for Voynich Research

- **Completed — supported, exploratory.** Shared spelling inventories extend beyond the inner opening in this sample. Keep physical sheets together when dividing training and evaluation material. The marked four-page surplus belongs in the record as a description.
- **Closed — unanswered.** The across-face contrast varies with the measure. Fine subject matter, changing writing habits, work on separate faces and deliberate four-page planning remain possible. No directional evidence here establishes a sequence of sheets or the presence of a message.
- **Earlier results stand.** [Stage 7D](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/stage7cd.md) missed its specified threshold on a different prediction task. [Quire M](../../SCIENTIFIC_REASSESSMENT/PASSAGE_QUIRE_M/README.md) lacked adequate alternative passage matches. [Jefftopia](../../06_EXTERNAL_LITERATURE/JEFFTOPIA_REVIEW_2026-12-26/README.md), Layfield and Davis and this analysis reuse the same manuscript. Their agreement does not multiply the number of independent sources.

One exception is worth knowing about. **Quire 4 is the only matched group with a negative four-page surplus.** Its sheet 27 | 30 is the only one of 25 with no spelling on all four pages. This is the sheet containing the fan in the [47–48 herbal comparison](../2026-12-26_HERBAL_98/Follow_up/README.md). The observation was retrospective and supplies no identification of the plant.

Kim commissioned this follow-up after the review. All data were previously exposed. Quire 20 and the entire sheet 75 | 84 were excluded before scoring. No protected passage search, earlier study reopening, release activation or standing assignment follows.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Reading list](../../06_EXTERNAL_LITERATURE/PAPERS_2026-12-26/README.md) · [Working synthesis](../../SCIENTIFIC_REASSESSMENT/CURRENT_SYNTHESIS/README.md)
