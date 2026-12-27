# Question draft: do the locked line-bound measures follow the scribe or the section?

**Status:** DRAFT for Kim's judgement, 25 December 2026. Not a preregistration. Nothing has been scored.
**Blindness:** no outcome measure (neighbour dependence, two-join, h2, word-length SD, TTR) was computed by hand or by section while preparing this draft. Only data volumes were counted (see `DATA_VOLUME.md`).
**Gate:** under the 24 December 2026 freeze, this study may not be scored without Kim's go-ahead and a written preregistration that meets all three conditions in `AGENTS.md`. This draft only proposes the question.

---

## 1. Frozen one-sentence research question (proposed)

> **In the Voynich running paragraph text, do the locked line-bound baseline measures (within-line neighbour dependence, the two-join boundary effect, h2 conditional entropy, word-length SD and TTR) vary with the scribal hand when the section is held fixed, or with the section when the hand is held fixed?**

Notes on the wording:
- "Vary with the scribal hand when the section is held fixed" is the scribe answer. "Vary with the section when the hand is held fixed" is the section answer. Both can be true (mixed), and neither can be true (uniform).
- The sentence deliberately does **not** say "differ more between scribes than between sections". Raw differences between hands and between sections are on different scales and in different cells, so "more" would need a common yardstick that the data may not support. Holding one factor fixed while the other changes is the comparison the data can actually make, and it avoids a post-hoc choice of yardstick.
- "Scribal hand" means Lisa Fagin Davis's hands as recorded in the `$H` field of ZL3b and the line-level `hand` in v9.3 `Lines.json`. The two agree on every one of the 3,986 retained lines.
- "Section" means the illustration code (`$I`): H herbal, P pharmaceutical, B biological, S stars/recipes, T text-only, A astronomical, C cosmological.
- Once Kim approves a wording, it is frozen. Any later addendum must say whether it changes what the question asks.

## 2. What is already known (so this is not a repeat)

- Currier's A/B "languages" follow Davis's hand: Step 3 (July 2026) found Cramér's V about 0.97 for hand × language against about 0.65 for section × language. Scribe 1 writes A; Scribes 2, 3 and 5 write B; Scribe 4 is unlabelled by Currier; Scribe 3 also writes Currier A on f58r/f58v.
- So this study does **not** ask whether A/B follows the hand. It asks whether the *locked line-bound measures*, which are about order and regularity rather than vocabulary, follow the hand or the section.
- Because A/B tracks the hand almost perfectly, any hand effect found here is also a Currier-language effect unless it appears **between hands that write the same Currier language** (see §5).

## 3. Outcomes defined in advance

The exact statistics, margins and intervals belong in the later preregistration. The categories below are fixed now so the result cannot be reinterpreted afterwards.

| Outcome | What the results must show |
|---|---|
| **YES: the measures follow the scribe** | In the section(s) written by more than one hand, at least the primary measures differ between hands by more than a pre-set margin, with intervals excluding "no difference"; **and** within each hand that wrote more than one section, the same measures do not differ between sections beyond that margin. |
| **NO: the measures follow the section** | Within each hand that wrote more than one section, the primary measures differ between sections by more than the margin; **and** within the shared section(s), they do not differ between hands beyond the margin. |
| **NO: the measures are uniform** | Neither comparison shows a difference beyond the margin, and the intervals are narrow enough to rule out differences of the margin's size. This is a "no" to the scribe answer and also says the measures are a manuscript-wide property. |
| **MIXED** | Both kinds of difference exceed the margin, or different measures point different ways. Report which measure goes which way; do not collapse it into yes or no. |
| **UNANSWERED (underpowered)** | Any cell needed for the comparison falls below the pre-set volume floor, or the intervals are too wide to tell a margin-sized difference from none. Per the gate, the study is then "closed for now" with the limitation recorded, not rescued by adding cells, widening margins or pooling after seeing results. |

Primary vs secondary measures: proposed primary measures are the two order measures (within-line neighbour dependence and the two-join boundary effect), because they are the core of the locked line-bound baseline. h2, word-length SD and TTR are proposed as secondary. This choice should be confirmed by Kim before the preregistration.

## 4. Trace table: locked measures against the question

| Locked measure | Bears on the question? | How | Caveat |
|---|---|---|---|
| Within-line neighbour dependence (facing-character vs whole-pair swap; Q20 71.88% vs 54.94%) | Yes (proposed primary) | Compare the facing-minus-whole gap, and each score, between hands within a section and between sections within a hand. | Needs a transition table trained without the scored material; training source must be fixed in the preregistration. |
| Two-join boundary effect (ordinary spaces 62.29% vs same-paragraph line turns 51.07%, manuscript-wide) | Yes (proposed primary) | Compare the ordinary-minus-turn drop across the same cells. | Line joins are the scarcest unit (about 0.85 joins per line), so this measure loses power first. |
| h2 conditional character entropy | Yes (proposed secondary) | Compare h2 across the same cells. | Character-level; depends on transcription and encoding. Keep to one transcription family per comparison. |
| Word-length regularity (SD of word length) | Yes (proposed secondary) | Compare SD across the same cells. | Sensitive to tokenisation (uncertain spaces). |
| TTR (type-token ratio) | Yes, but weakly | Compare across cells **only at matched token counts**. | TTR falls as sample size grows, and cells differ in size by a factor of ten. Without matched sizes it measures cell size, not scribe or section. Flagged as needing a size-matched definition. |
| `ch`/`sh` split (Study #2 Target 3) | **No** | Not part of the locked baseline, and it was underpowered in Study #2. | Do not add it. Adding it would drift toward the open ch/sh question. |
| Currier A/B classification | **No, as an outcome** | Already known to follow the hand. | Use only as a stratification label. |

## 5. Why either answer matters

- **Scribe.** If the line-bound regularities change when the hand changes but the section stays the same, they are a writing habit or a personal system of the scribe. That fits a production process (how each scribe generated or copied lines) better than a shared language.
- **Section.** If they change when the section changes but the hand stays the same, they respond to content or text type. That is what a meaningful language, or at least a meaningful notation, would do, and it is harder to explain by habit alone.
- **Uniform.** If they change with neither, they are a property of the whole manuscript, which constrains both kinds of explanation but favours neither.
- Either way the result is new: nobody has broken these locked measures down by Davis's hands.

## 6. Key confounds

1. **Hand vs section.** Most sections are written by one hand. After the frozen exclusions, only the herbal section has more than one hand with any real volume (hands 1, 2, 3 and 5).
2. **Hand vs Currier language.** Hand 1 is Currier A; hands 2, 3 and 5 are Currier B (except Scribe 3's Currier A stars pages f58r/f58v). Inside the herbal, hand 1 vs hands 2/3/5 is also A vs B. Only comparisons **among hands 2, 3 and 5** hold both section and Currier language fixed.
3. **Quire and bifolio.** Hands tend to occupy whole quires or bifolios, so a hand difference could be a quire or bifolio difference. Uncertainty must be clustered by bifolio, and bifolio counts per cell matter as much as line counts.
4. **Within-herbal A vs B.** Herbal A (hand 1) and herbal B (hands 2, 3, 5) differ in vocabulary and page density. A difference between them cannot be assigned to the scribe rather than the language.
5. **Hand 4.** Hand 4 is Currier-unlabelled and "mixed" in the literature. In the retained paragraph text it has only 43 lines on 8 pages, all astronomical or cosmological, and 19 of Davis's 27 hand 4 pages (zodiac, rosette and other diagrams) have no paragraph text at all. It cannot contribute.
6. **Hand "@" (f115r).** One page, inside Quire 20, so it is removed by the frozen exclusions.
7. **Prior exposure.** Study #2 published the locked measures for Currier B and Currier A pools as wholes. Those pool-level values are known; no hand-by-section values have been computed. The preregistration must disclose this.

## 7. Design options (details for the later preregistration)

- **A. Within a section, across hands.** Herbal only: hand 1 vs 2 vs 3 vs 5. Clean for scribe only among hands 2, 3 and 5 (same section, same Currier B). Hand 1 vs the others is scribe-or-language.
- **B. Within a hand, across sections.** Hand 1: herbal vs pharmaceutical (both Currier A). Hand 2: herbal vs biological vs text-only (all Currier B). Hand 5: herbal vs text-only. Hand 3: herbal vs stars, but its stars remainder is Currier A.
- **C. Crossed design.** The available cross is hand {1, 2} × section {herbal, other}, where "other" is pharmaceutical for hand 1 and biological for hand 2. It is not a true cross, because the second section differs by hand. It can still show whether a hand-2 section change and a hand-1 section change behave alike.
- **D. Frozen exclusions.** Default sample removes whole bifolios of Quire 20 (T-1 to T-6), M-1 (f75, f84) and A-1 (f1, f8), as in Study #2. Keeping Quire 20 would add a large hand 3 stars cell, but Quire 20 is the discovery quire for the neighbour-dependence measure and is under the overlap freeze. Using it would need Kim's explicit decision.

The data-volume check (`DATA_VOLUME.md`) shows which of these comparisons have enough material.
