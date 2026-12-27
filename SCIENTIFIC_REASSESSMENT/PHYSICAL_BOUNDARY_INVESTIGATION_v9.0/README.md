# Physical Boundary Investigation

**Senior v9.0 · 16 December 2026 · Stopped at feasibility and calibration · For author review**

When context favours a wider spelling, does the writing switch to a narrower one as a plant gets in the way? Does the writer tighten spacing before reaching the plant? **Both questions remain open.** The available rows put a hard ceiling on one comparison. The photographic calibration fell short for the other. We stopped before scoring writing behaviour as required by [design v0.2](PROPOSED_DESIGN.md).

| Decision | What was measured | Consequence |
|---|---|---|
| Spelling choice | At most **19** disjoint four-row sets before any geometry, width or cue test | Below the optimistic planning screen of 39. Which alternative occurred remained concealed in the support outputs. |
| Physical spacing | **14/24** and **15/24** registrations passed for the two masked readers. Each needed 20. | No evaluation measurements. Both readers correctly rejected the four deliberately defective controls. |
| Ordinary join, post-obstacle recovery, grey mass and other diagnostics | All require valid registration | Unscored. No new inference about the earlier Atlas or Boundary and Interior results. |

[Planning record](LOCK.md) · [Independent critique](review/Audit.md) · [Materials and replay](Replay.md)

## What the photographs taught us

![Masked and visible views of a straight stem on f8v and a leaf tip on f2v.](calibration/Contours.jpg)

On **f8v**, the thin stem continues above and below the covered band. Its near edge is easy to project. On **f2v**, the lower tip of the leaf barely enters the band. A pen travelling slightly lower might meet the upright stalk first. Both readers withheld a firm answer. These are illustrations selected after calibration. The red marks indicate the projected band, not an observed pen path.

**Even a precisely measured outline can be the wrong constraint for a line.** In 12 of the 24 original rows the visible reader described the writing rising or falling away from the projected horizontal band. Six of those rows counted among the 14 joint successes. This retrospective observation explains why simply raising the tolerance would leave a key problem unsolved. A projected intersection and the writing's local path are distinct measurements.

### What counted as a pass

We reserved quire A for calibration. On ten page sides from four bifolios we selected 24 candidate rows from page overviews and left-hand strips, then interleaved two clipped fields and two projections between text bodies. Two readers saw the beginning of the row and the illustration above and below a covered band. A third reader measured the visible outline in the same band. They shared a model family. The packets test a measurement procedure, not the eyesight of independent human observers.

| Of 24 nominated rows | Cedar | Pine |
|---|---:|---:|
| Reader accepted | 16 | 16 |
| Both this reader and the visible reader accepted | 15 | 15 |
| Median absolute error on those 15, in native pixels | 2 | 3 |
| Same object within the 22-pixel tolerance | 14 | 15 |

On the 15 rows both masked readers accepted, their point estimates were never more than five pixels apart. That precision concerns a selected subset. **The main loss was deciding when a measurement was defensible.** Both withheld a decision on seven of the same rows. On C27 the visible reference was uncertain despite two confident masked readings. On C20 one confident estimate missed by 27 pixels. Even accepting both disputed cases could not get either reader to 20.

The 22-pixel scale is an approximate body height for this calibration. Actual row slopes and local heights were not validated. The full projected band was masked after the entry strip, but drifting writing and tall strokes can remain visible. The measurements cannot establish that the writer anticipated a stem, shortened anything or intended an interruption.

[All readings and decisions](calibration/Assessment.csv) · [Reader criteria](calibration/Instructions.md) · [Cedar](calibration/Cedar.csv) · [Pine](calibration/Pine.csv) · [Visible reference](calibration/Reference.csv)

**All photographic comparisons**, with the masked view above the corresponding visible view

[C01–04](calibration/Panel1.jpg) · [C05–08](calibration/Panel2.jpg) · [C09–12](calibration/Panel3.jpg) · [C13–16](calibration/Panel4.jpg) · [C17–20](calibration/Panel5.jpg) · [C21–24](calibration/Panel6.jpg) · [C25–28](calibration/Panel7.jpg)

## Why 1,311 Atlas comparisons yield so few possible tests here

The [Pattern Atlas](../PATTERN_ATLAS_v9.0/README.md) offered two spellings and asked which of two contexts each suited. Its 69.30% result across 1,311 paired assignments demonstrates a contextual preference. The new test holds that cue fixed and needs a different kind of evidence.

For the same underlying letter string after removing an optional initial `q`, the same preceding ending, position, hand and prose role, we need **four different rows**. Two would provide a real tight and roomy approach to a drawing. Two would provide equivalent positions on unobstructed rows with an imaginary boundary. None of the four can be reused in another set.

| Blinded counting step | Remaining support |
|---|---:|
| Herbal paragraph-interior rows outside quire A | 976 |
| Positions starting with `o` or `qo` after at least one group | 1,696 |
| Distinct combinations of the matching criteria | 1,451 |
| Combinations with at least four rows | 21 |
| Maximum simultaneous sets once reused rows are disallowed | **19** |

Two different pairs of combinations competed for only six and seven distinct rows respectively. Each pair needed eight to supply two sets. The custodian solved the assignment directly. The reviewer confirmed that four of the 210 ways to choose 19 combinations are feasible and none of the ways to choose 20 is feasible. **Every possible set would need more than one physical sheet.** Even admitting quire A raises the ceiling only to 21.

This is a deliberately generous upper bound under Step 4A. It counts even positions beyond marked interruptions, never requires evidence that both alternatives were in training and ignores whether any real or imaginary boundary could be registered. No set has been shown to satisfy the photographic requirements. The procedure pools both choices on input and publishes no chosen variants. It does not establish which member is wider, whether a contextual preference holds on a given approach or whether the two spellings mean the same thing.

### Why stop at 19?

The design left numerical power targets for the planning stage. An independent reviewer suggested an effect of 25 percentage points and 80% power before seeing the counts. We adopted the 39-set screen **with the ceiling known**, using an optimistic standard deviation of 0.5 for a set's four-cell difference. This is a planning choice. The only exact limit is 19.

| Assumed set standard deviation | Independent sets needed for 25 points |
|---|---:|
| 0.35 | 19 |
| 0.50 | 39 |
| 0.75 | 86 |
| 1.00 | 153 |

At 19 complete independent sets the standard deviation would have to be at most 0.3535 for the stated target under the approximation. The actual variation and losses from physical matching are unknown. Unusually consistent or large effects could in principle be detectable with fewer cases. The separate geometry stop would still apply.

[Capacity analysis](custody/README.md) · [Full ceilings](custody/support.csv) · [Scope and sensitivity checks](review/Audit.md)

## What would make a future attempt informative?

The first priority would be to **validate the projected path of the writing** using calibration material only. Before revealing a later part of a row, predict its vertical position from the early strokes. Measure the prediction error at the plant. Carry that vertical uncertainty into the choice of the first contour. A site where the plausible paths switch between leaf and stem must stay ambiguous. This is a proposal for later consideration.

The spelling question needs a different comparison even if registration improves. One option for review is to estimate how physical span changes the probability assigned by the Atlas across multiple bases, with separate checks on each frequent base and each held-out sheet. Pooling would introduce a shared-effect assumption and would answer a broader question. It would not identify the historical interchangeability of any particular pair.

No successor study has started. No evaluation positions were scored, no historical decision was revised, and the active corpus and navigation remain unchanged.
