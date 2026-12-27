# Where could writing have resumed?

**Priority 2 · Physical opportunities for resumption · 14 December 2026 · v8.8.50**

**Stopped at feasibility.** We could not estimate whether a wider space beyond a plant stalk makes writing more likely to resume. The two readers agreed on a clear approaching row at one pilot site. They agreed on reliable corridor geometry at three others. **Those sets did not overlap.** No pilot entrance was scored. The frequency of unused opportunities and the effect of width both remain unknown.

[Photographic atlas · 12 pages](Atlas.pdf) · [Opportunity roster](opportunities.csv) · [Decisions and estimates](comparisons.csv) · [Frozen design](Design.md) · [Reproduction](Replay.md)

## What the photographs showed

On **f10r** the writing comes close to a stalk. Both readers placed the far edge of that stalk within a pixel of one another. A flower appears below the covered row. Neither reader could tell where its outline would limit the writing on the row itself. Knowing where the obstacle ends gives the start of a corridor. It takes a second boundary to measure its width.

On **f11v** the readers could trace two stalks. At one height, the approaching ink ran into the mask. The gap beyond the stalk measured just 38–39 pixels. An entrance three ordinary writing bodies wide with the required guard needed 73. One row could therefore have excellent agreement on both edges and still fail two requirements. At a second height the nearest writing fell outside the permitted row band.

| Site | Geometry and approach | Consequence |
|---|---|---|
| P07 · f10r · y 1164 | Clear approach. Far stem edge x 1519 and 1520. Neither opposing limit readable. | Width unknown |
| P10 · f11v · y 2218 | Both see the outlines and a clipped approach. H = 21 px. | Split unresolved and room insufficient |
| P11 · f11v · y 2453 | Good geometry. Neither accepted a row at that height. | No secure approach |
| P05 · f9v · y 1411 | Both measure a 181 px gap. Neither accepted a row. | Blank-looking room alone cannot define an opportunity |
| P20 · f15v · y 1092 | One reader traces to the gutter, the other to an intervening contour. Both doubt the geometry. | Uncertain. No substitution of the longer span |

The [first atlas page](Atlas.pdf#page=1) illustrates P07 and P10. [Reader A](geometry_A.csv) and [reader B](geometry_B.csv) give the individual measurements. Coordinates are native scan pixels. The y values identify the nominated stripes.

## How the denominator was sought

[Section 18](../2026-12-14_v8.8.50/README.md#18-where-could-the-writing-have-resumed) asks about the decision to resume. [Recovery 3-02](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/3-02_Physical_Writing_Space/README.md) began with 62 occupied intervals. Its 23 accepted widths and two matched length comparisons cannot supply the missing empty opportunities. No old observation was added to this sample.

We used a single class of obstacle, near-vertical ink-outlined plant stalks. A left-side detector sampled possible baselines on both sides of the surviving leaves f9–24. It used no interruption markers or far-side ink. It could also pick drawings and miss rows that slope, begin farther right or fall between sampled heights. A separate scout and the coordinator inspected protected photographs for stalks. The coordinator recorded the guide exclusions and near-side mask locations. This was a bounded screen, not a count of all encounters.

| Stage | Count | Coverage |
|---|---:|---|
| Left-side stripes | 195 | 30 sides on 8 physical bifolios |
| Possible stalk crossings | 51 | 18 sides on 7 bifolios |
| Detailed masked readings | 28 | 15 sides on 6 bifolios |
| Excluded at detailed reading | 23 | 22 absent or remote approaches, 18 rejected outlines, 17 both |
| Clipped or possible contact | 3 | P10, P39, P46. P02 also had a clipping flag and already failed the outline check |
| Uncertain | 2 | P07 and P20 |
| Eligible for onset reading | **0** | No width comparison possible |

The [sheet counts](sheets.csv) retain each physical bifolio. [Admission records](admission.csv) distinguish unreadable approaches from cases with no approach. A clipped stroke cannot establish continuous writing through a stem. An excluded row cannot supply an empty entrance. Occupied, unoccupied, late and uncertain **pilot outcomes** are all unobserved.

The standing production reconstruction in `production_order_evidence_v0_1` supports major ink outlines generally preceding principal text. We required continuous paired contours in the exposed guides. Paint alone could not establish an obstacle and the order of individual strokes remains unknown. An open span to the leaf edge or gutter gives only an upper bound on usable space and depends heavily on horizontal position. The primary comparison required two plant boundaries.

## What the known examples tested

The coordinator selected eight development examples on six sides of three other bifolios in quire A, after inspecting the full photographs. The two geometry readers received these interspersed with the pilot views. Two different onset readers saw only standardized entrance crops anchored to the preset references. The entrance covered three local body heights, with the ordinary body centre within one height vertically. The detection area did not grow with corridor width.

| Check | Result | Interpretation |
|---|---|---|
| Both readers within all four numerical tolerances | 7/8 | The approximate coordinates were often recoverable |
| Both also confident and in agreement with the reference boundary type | **2/8** | K2 and K4 only. Required at least 6/8 and all four size-by-occupancy combinations |
| Onset calls against the fixed labels | 8/8 for each reader | Both recognized the four filled and four blank crops. One blank crop was misplaced |
| Known control mask overrun | 1/8 | K5 invalid for validating the true entrance |

**I registered K5 on f7r incorrectly.** I placed the far edge at x 1600. Both readers placed it at 1500. The curtain at 1513 exposed about 13 pixels past the actual stalk in that view. With H = 22, the keyed interval 1600–1666 misses the expected 1500–1566 entirely. The detector readers correctly saw a blank patch at the supplied location. That answer cannot validate the true entrance. The original crop, reading and failure are retained. No replacement was attempted.

K1, K3 and K8 failed confidence despite close numerical readings. On K6 and K7 both readers located the limit closely but called it a leaf edge where the key specified gutter. The confidence failures alone preclude six successes. In 15 of 16 control readings H was smaller than the coordinator's reference, with one tie. A smaller H expands the normalized width and shrinks the entrance in pixels. These readings cannot establish whose scale is right.

The [control results](calibration.csv) and [coordinate differences](projection_check.csv) separate projection, detection and registration. A later check of the wider control crops found no clear delayed first run in the three interpretable empty controls. Detection of delayed starts remains unvalidated.

## Independence and the decision to stop

The [design and roster commit](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-83ee4cad19) followed masked screening. Geometry readings had been commissioned. The rules were recorded before the coordinator inspected those results or generated any onset views. Only development controls reached onset reading. The coordinator knew their answers.

The geometry readers reported using only their masked packets and the onset readers only the entrance sheet. These were separate AI contexts in the same model family and shared workspace. Access was separated by instructions. No technical isolation or independent human replication is claimed. In [14 directed crop overlaps](masking.csv), no registered protected pixels were reopened in another view. That check addresses the cross-panel problem identified in 3-02. It cannot certify a wrongly placed mask, displaced writing, tall strokes or contextual clues from neighboring rows. K5 demonstrates the difference.

An independent critical investigator confirmed the empty intersection of approach and geometry, the control defect and the limited room for matching. Even before detailed exclusions, at most ten disjoint same-side pairs could have been formed. The design needed eight pairs on at least four sheets after matching on stalk, position, passage role, spacing and approach. No pair reached that step. Passage role and local chronology were never established for a matched sample.

**No prediction model was fitted.** Neither the gain over omitting width nor the gain over substituting a matched width has an estimate or a physical-sheet uncertainty interval. The practical target of a 0.01 reduction in Brier loss against each comparator remains untested. The data neither support nor constrain accommodation, copying, composition or coordinated layout. They establish a limitation of this way of registering opportunities. No run length or form was scored.

For author review. The active corpus and historical decisions are unchanged. Priority 1 remains closed at calibration. Priority 3 has not begun.
