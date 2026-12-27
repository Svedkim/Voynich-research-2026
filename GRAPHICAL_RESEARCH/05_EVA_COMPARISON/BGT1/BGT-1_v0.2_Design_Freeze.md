# BGT-1 v0.2 · Boundary and Grouping Transfer Test

**Frozen 12 December 2026 · Voynich-Graphical-Research · Author and coordinator only**

This is the binding design for the single authorized investigation. It incorporates the accepted 12 December preflight and the author's decision. The exact implementation choices below resolve the options left open there. The design and partition are committed before the training sample is drawn. The sample is then locked before photographs. No successor or change to the Senior or Junior projects is authorized.

## Question and limits

Does training on one layout of an exact sequence improve prediction of the first letter after the other layout, given that the end of the sequence is visible? The matched comparison tests borrowing. The photographic screen tests whether repeated physical variation can be demonstrated. Neither determines meaning, wordhood or historical sign identity. Context dependence, writing mechanics and predictive benefit can coexist. Preserve contradictory results and the original URT-0 and Stages 1–5A conclusions.

## Data and partition

Read the 411,671-byte native ZL3b-n.txt snapshot (Eva- 2.0 M 5) from the pinned pack. Its SHA-256 is `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`. The accepted availability routine supplies the input checks and window definition. No STA conversions or normalized token tables supply letters.

Group all leaves, faces, panels and derivatives by native quire and bifolio, cross-referenced to Step 4a. Use the 50 sheets with P0 or P1. Sort by increasing count of those loci, then ID. Within each consecutive block of five sort by ascending SHA-256 of ASCII `BGT-1-v0.1|` followed by ID. Retain this original salt. Take ranks 1–3 for training, rank 5 for evaluation, and rank 4 for evaluation in odd-numbered blocks or development in even-numbered blocks. Blocks begin at 1.

| Partition | Bifolios | Paragraph loci | Allowed use |
|---|---:|---:|---|
| Training | 30 | 2,370 | Discovery, photography, calibration and fitting |
| Development | 5 | 438 | Secondary context predictions only, after photographic clearance |
| Evaluation | 15 | 1,149 | Single locked primary comparison after photographic clearance |

The exact assignments are in `partition.csv`, SHA-256 `7f3f9b7a3f7274dbe6121d46746aa6822986fb93342ae38586d78da5d9f113d0`. This is a study-specific holdout. File checks and locus metadata may span partitions. No reserved text enters discovery or selection. No reseeding or replacement is permitted.

## Phase A · Sample

Use whole adjacent apparent pieces of literal case-sensitive ASCII letters in P0/P1, one piece or two, totalling 4–8 letters. Join file wraps within a locus. Preserve each gap as period, comma or absence, and both outer edges. Exclude the whole affected piece at any nonliteral markup, ligature, alternative, unknown, rare code, text tag, comment or drawing. Outer paragraph tags mark limits. No bridging across excluded pieces or lines. A visible right period or comma is required. A candidate has either one internal period or no internal separator. Require both layouts on at least two sheets each and at least four distinct sheets in union. Use only the preflight's 183 direct Yale sides with a unique Step 5B row for each sampled locus. Line coordinates are hints only.

**Draw.** Use SHA-256 in ascending order over UTF-8 fields joined by `|`, beginning with the seed `BGT-1-v0.2|2026-12-12`. The family key is `family|letters`. The occurrence key is `site|letters|locus_id|start|end`, using zero-based, end-exclusive offsets in the joined raw body including any opening paragraph tag. Use lexicographic tie breaks on the input fields. Pick the first feasible 12-family combination in this order. Solve for the first feasible assignment in family order, period pair then unmarked pair, by increasing site ranks within each pair. Require four distinct physical sheets within each quartet and disjoint loci across the whole draw. Resolve conflicts by backtracking before lock. No ordering by frequency, external characters, image properties or ease of reading.

**Shams.** Select three other spellings with exactly one clean internal layout throughout the training inventory, including line ends, and no internal comma. Exclude every line supporting any direct-source eligible candidate pair. Require four visible-edge direct sites on four distinct sheets per control and no shared lines. Use the same combination and site rules with `sham` as the family key. Use the unique internal period offset if present, otherwise rank internal offsets 1 to length minus one by `interface|letters|offset` and take the first. Make two matched pairs among the four locations. Of the three possible matchings minimize, in order, total hand mismatches, paragraph start mismatches, absolute page line-index differences, absolute Step 5B height differences as a coarse writing-scale proxy, and pairing index. Unknown hands do not earn a match. Pairings are (01,23), (02,13), (03,12) in site order. Within each pair use `arm|letters|locus_id` to assign the earlier hash to pseudo-period and the other to pseudo-absence. The image-based scale is unknown at draw time.

**Calibration.** Take eight separate direct training rows on different sheets, outside the pilot pages and all eligible candidate loci, containing no sampled central spelling as a clean one- or two-piece window. Use ascending `calibration|locus_id` order, skipping repeated sheets. No pilot or control can be used for calibration. Lock the draw, the source scan IDs and hashes, changed offsets, sham labels, calibration locations and normalized layout ledger. If infeasible, record the shortage and stop. No substitutions after lock.

## Phase B · Physical evidence

**Access stop comes first.** Two fresh independent investigators must each be confined to the instructions, their own masked images and their own annotations. They cannot inherit the investigation, read the project or source directories, retrieve transcriptions, access the key or see each other's work. A shared unrestricted workspace, even under an instruction to ignore sources, is insufficient. If isolation cannot be enforced, stop before calibration or pilot observation. Algorithms may assist but cannot substitute for the investigators.

Use original Yale TIFFs with matching source hashes. Register whole rows at native scale by block, line order and exterior landmarks. No assigning token x coordinates from Step 5B. A separate locator with a gap-stripped reading must lock component correspondences using anchors on both sides or a line edge before seeing measurements or expected breaks. Keep unclear maps as unresolved. Never shift to a more obvious gap. Give readers whole unmarked rows, scrubbed of file and location metadata, target positions, groupings and status. Randomize independently with separate private random permutations for each reader. Interleave all 60 pilot and control locations. Hold calibration separately.

Each reader records all recognizable ordered components, ink contacts, overlap, mergers, doubtful identity and signed edge gaps. Estimate local body height h in native pixels from the median of the nearest five intact ordinary bodies, using at least three. Exclude ascenders and descenders. Use the middle 60% of the baseline-to-body-top band, measuring rightmost and leftmost body ink of the two adjacent components. The gap is (left edge of right component − right edge of left component − 1) / h for inclusive pixel coordinates. Record contacts separately and retain negative overlaps. No numerical gap for an indivisible composite, uncertain registration or insufficient scale.

On calibration only, match homologous gaps by locked component order and landmarks. Require at least 24 clear joint gaps across at least six rows and joint registration of at least 75% of the union of identified interfaces. Use the linear 95th percentile of absolute differences in normalized gaps. Apply a one-pixel floor using the smaller local h for each comparison. Stop if the percentile exceeds 0.25 body heights or coverage is insufficient. These calibration cutoffs are operational choices fixed before imaging. Lock tolerance before pilot viewing.

Freeze both full records independently before joining any key. For each reader require all four sites aligned and compatible in identity. The smaller period gap must exceed the larger unmarked gap by more than the tolerance, with the pixel floor applied using the smallest h in that reader's quartet. Both readers must pass in that direction. Record confirmed variation, transcription contrast without demonstrated physical variation, disputed identity or unresolved alignment. Keep reversed and discordant results, missing locations and all-site observer agreement. A sham fails if unassessable or if both readers show the same separation beyond tolerance in either direction. **Stop before C and D on any failed sham or fewer than eight confirming families out of 12.** Missing information cannot be counted as success or as observed equality.

## Phase C · Secondary only

Only after B clears, use all clean occurrences of the two qualifying layouts of the passing families on training and development sheets. Predict period versus absence on development using a logistic model with categorical family, attributed hand, Currier group, illustration section, paragraph-start and line position (page line-index bins 1–5, 6–15, 16+ and paragraph line-index bins 0, 1, 2+). Use separate unknown levels. Compare with the identical model adding the four nearest literal characters on either side as position-specific categories, excluding the interior and its edges. Pad missing context with a sentinel, stop at barriers and never cross lines. Use training-only encoding and fixed L2 regularization, inverse strength 1, unpenalized intercept. No held-out sheet geometry can be inferred from unavailable measurements. Describe size and space only where independently measured. Report coverage and sheet-averaged log loss descriptively. Mark unsupported or confounded strata non-estimable. Do not pass any C outputs back to selection or D.

## Phase D · Single comparison

Use all training hits and all held-out hits of the two locked layouts of passing families. Match by visible suffix only. At a collision take greatest spelling length, then lowest family ID. Count each endpoint once. The right period or comma is visible. Predict the immediate next literal native letter. Only after all four forecasts may the scorer exclude an unreadable or marked-up target for every arm together. Never skip ahead. Do not condition on later word completeness. Inputs stop at the latest barrier or line start and cover at most 16 preceding letters with the corresponding separator states. All arms see exactly that prefix. No images, future lengths, source-page statistics or online updates.

Use 52 case-sensitive ASCII letters, a training-only add-half global letter prior at all clean visible edges, and recursive smoothing (observed count vector + 5 × lower-order distribution) / (total count + 5). Fit A and B on the same training edge events. A backs off by complete apparent pieces with separator classes. B backs off by individual letters with gap states and the right edge. Build from the right-edge class, then progressively longer suffixes. Keep partial left pieces out of A's complete-piece table. Both retain the same available history. No tuning sweep.

For family layout v and its counterpart w, form two training count distributions r_v and r_w, each smoothed with five observations of the global prior. Both table versions pool the outer edge classes identically. B retains the actual exterior class. Use these fixed predictions.

- M = 0.5 B + 0.5 r_v.
- C = 0.5 B + 0.5 (0.75 r_v + 0.25 r_w).

Reverse v and w for the other direction. M and C have the same fitted parameters, contexts, data and smoothing. Only C borrows across the pair. Photographic support applies to families. No individual evaluation image is certified by the training pilot.

## Locked decision

Use negative base-two log probability per scored target. Average paired control-minus-C gains by physical bifolio, then weight contributing bifolios equally. Give event-weighted losses and support by sheet, family and layout descriptively. Require at least ten contributing evaluation bifolios and both layouts represented. Use simultaneous 95% Bonferroni t intervals for A−C, B−C and M−C with half-width t(1−0.05/6, G−1) × sample SD of sheet gains / √G. Interpret under approximately independent, comparable sheet means. Sparse or unreliable estimation is inconclusive.

- Positive transferable benefit requires all three point gains at least 0.02 bits and all three lower bounds above zero. Establishing the margin itself would require lower bounds above 0.02.
- An upper bound below 0.02 rules out the practical claim for that comparison. Only the matched M contrast directly excludes practical borrowing. Otherwise preserve uncertainty or lack of specific advantage.
- Report M−C separately for unmarked evidence borrowed into period predictions and period evidence borrowed into unmarked predictions. Show sheet counts, target counts, gains and descriptive intervals. No two-way conclusion unless both directions independently show positive support. No replacement of the joint test by a favorable subgroup.
- An earlier stop leaves both directions unestimated. No rescue, threshold change, new sample, expanded comparison or automatic successor.

**Authority boundary.** Only this independent study is authorized. No change to Senior v8.8.47, Junior, URT-0 or the prior graphical stages.
