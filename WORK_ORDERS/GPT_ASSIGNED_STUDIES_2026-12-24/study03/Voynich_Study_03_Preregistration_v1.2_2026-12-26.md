# Voynich Senior · Study 3
## Transcription-blind audit of physical spacing on whole lines

**Proposed preregistration v1.2 · 26 December 2026 · For Kim Svedberg and Grokbot**

| Decision | Present status |
|---|---|
| Scientific review | Revised after [Grokbot and Voynich Checker’s review](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#early-protocol-review). Return for independent review. Not ready for execution. |
| Execution | **On hold** · `new_test_authorized: false` · `wider_spacing_exception: false` |
| Authority | Senior v9.3 · Authority v2.3 · [GitHub baseline b536e9b9](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-b536e9b98a) |
| Preparation | Source and archive metadata review, analytic checks and written design. No scan download, pilot, calibration, line selection, simulation or manuscript scoring. |

**Staffing is the first stop.** No team of six independent human readers and a separate custodian is confirmed. Even with written approval, the study cannot start without all seven people. Keep the two hold decisions for execution planning. No AI reading is authorized, including AI output checked by a human.

**Two decisions are necessary before any study script, pilot, reader exercise or measurement.** Kim must sign off on the written preregistration and explicitly lift or scope an exception to the wider spacing design hold. Filing or merging this proposal does neither. The only additional hold decision proposed is the narrow exclusion screen described in §2.2. This is not a request to conduct a separate census or reopen any other investigation.

### Changes from [v1.1](Voynich_Study_03_Preregistration_v1.1_2026-12-26.md)

- §2.4 proves that the existing turn floors fit the sample cap, specifies how to count surviving partners and corrects the standard synthetic layout in §6. The manuscript draw, cap and floors stay fixed.
- §5 estimates how missing links widen the decision interval. A single missing turn can defeat equivalence. The study can finish **UNANSWERED** even if it clears the alignment and turn floors.
- The research register cites the commit containing this v1.2 document. Both earlier versions remain accessible. This draft is open for review.

### Changes retained from the review of [v1.0](Voynich_Study_03_Preregistration_v1.0_2026-12-26.md)

| Review item | Revision and remaining decision |
|---|---|
| 1 · Sign shapes | §6 and Appendix A give the selection mechanism, three eight-level cases and a continuous draw, plus a separate validation batch. |
| 2 · Previously studied sites | §2 specifies existing ledgers and proposes a sealed exclusion-only screen for unseen forms. This screen is **not authorized**. |
| 3 · Physical cutoff | §3 replaces 0.45H as the primary rule. Calibration images determine the width before any character labels are revealed. |
| 4 · Ambiguous advantage | §7 explicitly withholds a verdict when a positive advantage could be due to geometry. |
| 5 · Small sample | §§6–7 replace extreme bootstrap percentiles with finite-roster checks and a mandatory precision forecast. |
| 6 · Staff and workload | §§2–3 cap the workload at 700 whole rows. Six independent human roles and a custodian remain unfilled. |
| 7 · Archive | §2 identifies the original checksum manifest. Listed names and sizes agree. Verification of native file contents and sheet mapping is pending. |

## 1 · What would settle the question?

If modern editors never supplied spaces, would the ink itself give us two distinguishable sizes of gap? If we place boundaries using a ruler alone, do the signs facing each other still help us recognize the order of groups inside a line more than across a line turn?

| Arm | Prediction on reserved sheets | What would count against it |
|---|---|---|
| A · Gap sizes | Two well-separated peaks in normalized positive gap widths recur within each Currier class and on individual sheets. | A validated procedure consistently fails to recover that degree of separation on the reserved roster. |
| B · Ordering | A physical rule frozen on calibration sheets recovers an above-chance ordinary score and a meaningful ordinary-minus-turn advantage. | The editorial comparison works on the same sample, but physical cuts give a precise near-zero advantage or a clear reversal. |

A and B receive separate decisions on shared evidence. B has its own fixed ruler even if A finds no valley. A boundary here is an operational division in the image. Neither outcome establishes historical words, writer intent or meaning.

### Why this design is needed

- [Boundaries.md](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md) reported **62.29%** at ordinary spaces and **51.07%** at line turns within paragraphs. Those are context, not acceptance targets. The 71.88% versus 54.94% comparison used a different task.
- [URT-0 U3](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md) measured crossing after erasing separators. Its **8.17×** ratio compares uncertain and certain editorial separators. It is not a ratio of pixel widths. This audit will compare their physical distributions after lock. It will not rerun the historical erasure algorithm.
- [Study 13](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_13/README.md), [Study 15](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_15/README.md) and [Study 16](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_16/README.md) located particular contrasts using transcriptions. Study 15 had 17 of 19 exact comparisons in the anticipated direction at its standard setting and 11 across all settings. Neither the old sites nor their pixel cutoffs enter this study.
- [BGT-1 v0.3](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md) stopped when the 95th percentile of reader disagreement was 0.279901 body heights against a limit of 0.250. Finding the same place and measuring it consistently are separate requirements. The closed [Physical Boundary investigation](../../../SCIENTIFIC_REASSESSMENT/PHYSICAL_BOUNDARY_INVESTIGATION_v9.0/README.md) concerned plant obstacles and remains closed.

## 2 · Candidate sheets, exclusions and custody

Adopt the [Study 2 whole-bifolio assignments](../../GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json) for the four [Hands study cells](../../GROKBOT_ASSIGNED_STUDIES_2026-12-24/study_hands/STUDY_HANDS_PREREGISTRATION_v3_2026-12-25.md), using the Currier A secondary and Currier B primary-with-nonfocal-M lists. This matches Study 1's proposed allocation. It prevents evaluation pages from silently becoming training data in the parallel design. Shared pages cannot count as independent replication.

**Upper bound only** · 18 calibration and 17 evaluation sheets before exclusions. The actual eligible sample is unknown. Keep each physical bifolio intact on its assigned side. Do not replace losses, exchange arms or backfill strata.

```csv
hand,section,currier,arm,bifolios
1,herbal,A,calibration,A-2 A-3 A-4 B-1 B-2 B-4 D-1 D-4 E-4 F-2 O-1 Q-1
1,herbal,A,evaluation,B-3 C-1 C-2 C-3 C-4 D-3 E-3 F-4 G-1 G-3 G-4
1,pharmaceutical,A,calibration,O-2
1,pharmaceutical,A,evaluation,S-1 S-2
2,herbal,B,calibration,D-2 F-3 G-2
2,herbal,B,evaluation,E-1 E-2
2,biological,B,calibration,M-3 M-5
2,biological,B,evaluation,M-2 M-4
```

Proposed split SHA-256 · `569715ec732691ca8bfe6645409ec08e5e1ca15fbfba18ecaedb9d43ab5d8d76`  
UTF-8 from the CSV header through its last LF, excluding fences. The upstream split's recorded SHA-256 is `7efa848a0d177875b2aabe91fb0dab045e7f734f20a725c0741a25a4997953c4`.

**Exposure.** Prior whole-book transcription surveys, BGT-1, Studies 13–16, Study 2, Hands and the published baseline are known. This is a prospective measurement holdout. No claim of untouched historical material is made. Restrict lines to the named hand, section and Currier cell, excluding M-2's text-only material. No unlisted sheet, A-1, M-1, f75v, f84r, f108 or Quire 20 is eligible.

### 2.1 · Archive status before reader custody

I checked Dropbox directory metadata and the existing September records on 26 December 2026. Under `/Voynich 2/30_SOURCE_MATERIAL/YALE_MS408_HIGHRES/`, the folder `01_ORIGINAL_ARCHIVES` lists parts 01–13. The active `02_EXTRACTED_IMAGES` listing contains 215 objects. All **212** originals designated as directly present in the access manifest have a matching filename and byte count. The other three objects are two access halves and a navigation file. The full rosettes TIFF remains in part 10. Do not substitute access derivatives.

Use `00_MANIFEST/YALE_MS408_EXTRACTED_IMAGE_ACCESS_MANIFEST_v1.1_2026-09-26.json`, its v1.1 README, `ARCHIVE_SHA256SUMS.txt` and `YALE_MS408_IMAGE_INDEX_v1.0_2026-09-26.tsv`. The manifest records 213 source-image SHA-256 values. These records establish provenance. No current image digest was recomputed. Preserve the independent authority of Junior.

**Required before release to readers, after approval.** A custodian must reconcile every face of all 35 candidate bifolios against physical sheet, panel, native filename, Yale numeric ID, archive part and member. Record the expected and actual full-file SHA-256 against `extracted_sha256`, byte count, TIFF signature, decoded dimensions, compression, provenance and any multi-face mapping. For archive recovery also verify the part SHA-256, member name, size and CRC. A filename or Dropbox block hash cannot replace a file digest. Missing evidence, unexplained aliases or mismatches stop custody. No thumbnails, access halves, renamed JPEGs or replacement scans.

### 2.2 · Exclusion scope

1. Before allocating images, a records custodian independent of the readers reconciles the [source inventory](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md), the full Study 13, 15 and 16 selection and context lists, all prior spacing pilots, BGT-1 and previously targeted sites. Remove the **entire source row** for each old site, including alternative line IDs and any line appearing in a context crop. Exclude any bifolio used to tune this protocol from evaluation. Omit unresolved aliases conservatively.
   - Start with the v9.3 [observation ledger](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/photoneg/Photographic_Observations.csv), [source-member index](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/photoneg/Sources.csv) and [checksums](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/SHA256SUMS). Reconcile Study 13's lines and local examples, Study 15's placements and scans, Study 16's witness and reference lists, and the [BGT-1 preflight and calibration archives](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/README.md). Include context crops and all known exposure to earlier spacing work.
2. These records cannot certify absence of a spelling on unexamined rows. Preserve the assignment's strict exclusion. **Proposed exception for a later decision.** Allow a custodian outside the reader and scoring teams to screen candidate rows once for the literal contiguous sequence `olchedy` in the project’s ZL3b-n and IT2a-n readings after suppressing editorial spaces and commas. No approximation, cross-row concatenation or count report. Withhold ambiguous or missing coverage. Any other reading requiring a mapping needs a reviewed rule before lock. Suppress the whole row on either hit. Give the allocation team only anonymous eligible/ineligible flags combined with all other exclusions. Seal the mapping separately. No occurrence table, frequency, image search or reader hints.
3. That screen requires explicit narrow authority touching the separate census hold **in addition to** the two decisions at the top. A general instruction to proceed is insufficient. An already complete, independently certified exclusion file could replace the screen. Otherwise stop at custody. If Kim instead means only previously targeted sites, record the clarification in a new version before lock. Do not silently narrow the exclusion.

### 2.3 · Sampling frame and workload

Inventory every complete main-text row in the surviving frame from layout alone. Freeze eligibility and immutable face and row IDs before assigning blocks. No ranking by gap appearance, familiarity, transcription quality, number of words or presence of an expected effect. Exclude labels, circular or marginal writing, rows split by drawings or columns, clipped ends, damaged rows whose track is indeterminate, and uncertain reading order. Record exclusions before measuring. Keep contacts, crowding, narrow gaps and faint but measurable ink.

Within each face number original prose rows from top to bottom in documentary order. Divide into consecutive nonoverlapping blocks 1–10, 11–20 and so on, retaining the final partial block. Reserve the original slots for excluded rows. For each sheet rank all blocks with at least one eligible row by ascending SHA-256 of the UTF-8 string `S03-v1.1|sheet|face|first_row`, replacing the last three fields with canonical IDs and the unpadded decimal row number. Break ties lexically by the same string. Take the first two blocks per sheet, or all if fewer. No extra draw after masking, low support, disagreement or recognition. Take every eligible whole row in each chosen block. No selecting by paragraph length, gap appearance, text or number of usable turns. Missing rows break continuity. Allow a turn across adjacent selected block edges only when the original rows are consecutive.

Maximum 20 rows per sheet, 360 calibration and 340 evaluation. Each of two measurement readers can therefore receive at most 700 manuscript rows, plus controls. The 35-sheet allocation stays fixed.

Independently map face-local paragraphs and row sequence with spelling concealed, using only visible layout cues. Require concordant paragraph assignment by two layout readers for B. Disagreements stay eligible for A. A turn must connect consecutive original rows in one agreed paragraph on one face. No joining across an omitted row. A full paragraph need not survive.

Freeze and hash the inventory, exposure ledger, exclusions, candidate split and final line roster separately before release. Report attrition by stratum and arm. The resulting population is previously untargeted eligible writing, with known selection limits.

### 2.4 · Can the turn floors be met?

**Yes, under the cap. Actual support remains unknown.** Count a turn once if it has at least one partner in the same paragraph on the same face with four distinct original lines across the pair. The same turn may enter several comparisons. Four-line disjointness applies within a comparison. We never count the number of pairs, partner assignments or independent four-row packets toward the turn floors.

For one uninterrupted paragraph fragment of n rows, consecutive turns start at positions 1 through n − 1. Starts i and j can pair exactly when their difference is at least two in absolute value. For n ≥ 3, subtracting the n − 2 overlapping neighbours from the possible pairs gives (n − 2)(n − 3)/2 unordered pairs. With four rows, only the first and last turns have partners. With five or more, every turn has a partner.

| Rows in a single fragment | Eligible turns | Unordered pairs |
|---|---:|---:|
| 1–3 | 0 | 0 |
| 4 | 2 | 1 |
| 5 | 4 | 3 |
| 6 | 5 | 6 |
| 10 | 9 | 28 |

The table assumes intact links and no additional fragments supplying partners. For example, in six rows the turns 1→2 and 3→4 use four distinct lines, as do 2→3 and 5→6. The five turns all qualify. An omitted row always breaks a turn. Two surviving turns on opposite sides of an omission can still be partners if the layout readers independently place both turns in the same paragraph on the same face.

**Explicit constructions.** Take two selected blocks on separate faces of each sheet. Assume every required endpoint is linkable. No cross-block turn or partnership is needed.

| Intact paragraphs available in each block | Turns per sheet | Four Currier B sheets | Six Currier A sheets |
|---|---:|---:|---:|
| One five-row paragraph only | 8 | 32, fails | 48 |
| One six-row paragraph only | 10 | 40, just meets | 60 |
| One six-row and one four-row paragraph | 14 | 56 | 84 |
| One ten-row paragraph | 18 | 72 | 108 |

The last row is the maximum for separated blocks. Two adjacent full blocks in one uninterrupted paragraph can yield 19 turns. The class floor of 40 requires a mean of 10 over the four B sheets and 6⅔ over the minimum six A sheets. Every contributing sheet still needs at least four. In the 40-turn example a single lost turn defeats the B floor. The 56-turn example has 16 turns of aggregate margin, subject to partner loss and sheet minima. Many short paragraphs can yield zero even with 20 measured rows. These constructions establish capacity only. They say nothing about the fraction of real sheets that will qualify, same-row support or precision.

**Blind support check, only after authorization.** Freeze the §2.3 draw unchanged, including its original `S03-v1.1` salt. For each evaluation sheet list consecutive-row turns as vertices and connect compatible pairs as above. Count vertices with positive degree. Report counts by sheet and class after layout agreement, after physical exclusions and after deleting unlinked turns and recomputing partners. Count the last stage toward §5 floors, including the ordinary-join and common-sheet requirements there. Record each loss, including a linked turn stranded by a missing partner. Do not remove any weight from the §5 missing-link calculation. If even the maximum remaining support at a stage cannot meet the full-roster floors, mark Arm B **UNANSWERED** and stop that arm before scoring. Preserve Arm A if otherwise valid. Never redraw or lower a floor.

**Standard control layout.** A 12-row face in v1.1 left a two-row tail eligible for selection. Two such tails on separate faces yield zero eligible turns. For batch 1 only, use exactly ten rows per face in paragraphs of six and four. Every selected block then offers seven eligible turns before losses and any two blocks offer fourteen. Batch 2 still uses the actual masked frame, including short tails and omissions. A clean standard book cannot certify the manuscript frame.

## 3 · Blind measurement and reliability

**Staffing gate.** No readers have been booked or verified. Record one named records custodian, two independent human measurement readers, two separate human layout readers and two separate human linkers. No dual roles. Require signed exposure declarations, role-specific access logs and capacity for the frozen workload. Layout readers receive masked page guides without character identities or measured widths. Human linkers work independently only after the geometry lock. No AI-only or AI-assisted substitution under this version. Verify staffing before any study work. A future AI-assisted proposal would require its own reviewed protocol and approval, including independent blinded human readings, agreement targets and a stop for systematic disagreement. Having one person inspect visible AI suggestions would not establish independent agreement.

**Information flow.** The custodian alone holds the lookup key. Two independent human readers receive the same full native-scale rows with plain margins in separately shuffled order. Conceal IDs, manuscript location, arm, prior marks, transcriptions, spacing labels, other ratings and hypotheses about individual sites. Readers must have no prior access to these selected sites or recognition-based selection duties. Log recognition immediately and exclude the affected row for both. No AI-only substitute for the human check. Analysts who know the text do not adjudicate the measurements.

### Per-reader record

- Trace the baseline and top of ordinary letter bodies with piecewise-linear guides at the ends and each quarter of the row. Ignore ascenders and descenders. Use the median of the five vertical separations as body height H. Keep the original coordinates. Reject a row if either guide is indeterminate, H < 10 native pixels, or a guide crosses the other.
- Mark centres of visually separable written forms in order, including touching ones. Treat a continuous composite as one form when there is no defensible internal division. Flag unresolved alternatives. No word marks. Do not equate a connected component with a glyph or require a white column before admitting a candidate.
- Within the band 0.15H–0.85H above the local baseline, project ink vertically at native horizontal coordinates. Use 8-bit luminance (0.299R + 0.587G + 0.114B, rounded to nearest integer) and a row-wide Otsu threshold calculated inside the band, choosing the lowest maximizing threshold. A column is occupied if at least two band pixels are at or below the threshold. Record any intrusion, uncertain ownership, merged body or unmeasurable location. No manual correction of a width.
- For each adjacent centre pair, measure the longest continuous run of unoccupied columns strictly between centres. Resolve equal runs leftmost. A fully occupied bridge gives zero. Require both readers to locate the same opening to within 0.20H horizontally at its midpoint. Otherwise count the interface as located but the measurement as unclear. Record both endpoints, native pixel count and g = width/H. An intervening stroke from another row, an unresolved internal counter or ambiguous identity yields missing, never zero. This is projected clearance. A long internal hole can imitate clearance, so readers must identify and flag such cases before scoring.
- Pair reader centre lists monotonically, maximizing matched centres within 0.20 of the mean H horizontally, then minimizing total absolute separation, then taking the earliest pairing. A matched interface requires adjacent paired centres in both lists. Never align by nearest gap width. Retain the full row as context, with missing intervals explicitly masked. Use the mean of the two normalized clear measurements as the primary g. Preserve both raw values and all missingness.

**Composite rule.** Each reader records a single preferred centre path before matching. For an unresolved split, keep the defensible outer form and mark each plausible additional internal boundary once as unresolved. No alternative-path averaging. Let n₁ and n₂ be the numbers of preferred-path interfaces plus those extra unresolved boundaries, counted once per reader. Let m count matched preferred-path interfaces with adjacent matched centres, including unclear measurements. Extra unresolved boundaries never increase m. The union is n₁ + n₂ − m and location agreement is m/(n₁ + n₂ − m). A clear pair needs two unambiguous measurements. For two zero-width readings take the midpoint between the matched centres as the location. Aggregate numerators and denominators within each class and split. Publish unresolved-extra counts and missingness by reason.

### Calibration-only ruler

First pass the location, clarity, width and body-height gates below on calibration. Then compute a single cutoff t using only clear calibration gaps, including contacts, in units of H. Give each Currier class half the weight, then equal weight to sheets within class, then equal weight to gaps on the sheet. Set t to the smallest observed g whose weighted cumulative share reaches 0.80. Use g ≥ t for wide. Freeze t, weights, input IDs and hashes before evaluation images or character mapping. No tie splitting. If t is zero or either class has fewer than 10% or more than 35% wide calibration interfaces by the same within-class weighting, Arm B stops.

The upper fifth is a design choice for testing conspicuously open intervals with enough support to compare joins. It imposes no claim that a fifth of gaps are word boundaries. Report the exact realized fraction and compare fixed 75th and 85th weighted percentiles as sensitivities. The published 18–27 versus 4–9 pixels were selected examples without a transferable body-height conversion. They do not justify 0.45H. Retain 0.45 only as a historical diagnostic.

### Gate before releasing any evaluation results

Apply the following on calibration first, then on the sealed evaluation annotations before their distribution or character relationships are shown. No mid-study feedback or tolerance changes. Each Currier class in each arm must contribute ≥3 bifolios, ≥20 paired rows and ≥300 paired clear interfaces. Both hands must be present. If independent coverage falls below a floor, stop. The thresholds below are design choices, not observed performance.

| Agreement check, separately in A and B Currier classes | Required |
|---|---|
| Jointly located interfaces divided by union, including ambiguous locations | ≥0.75 |
| Clear paired measurements divided by jointly located interfaces | ≥0.80 |
| Median and 95th percentile of absolute reader difference in g | ≤0.10 and ≤0.250 body heights |
| Agreement at the frozen t cut among clear pairs | ≥90% overall and ≥80% positive agreement, 2 × both-wide divided by total wide calls |
| Body-height disagreement divided by mean H, median across rows | ≤0.10 |

Undefined ratios fail. Use linearly interpolated quantiles. Keep zeros, contacts, rejected rows and ambiguous interfaces in the audit totals. Failure of a shared reader gate stops both arms as **UNANSWERED**. The threshold-specific agreement row and ruler validity govern B only. If B stops, continue A without the ruler. Seal both sets of guides, per-interface records, row map and the physical cut list before revealing any characters or spaces.

## 4 · Arm A — are there two visible sizes of gap?

Include all clear interfaces from §3, irrespective of later transcription alignment. Report zero mass separately. Estimate the density of **positive** g with a reflected Gaussian kernel at zero, bandwidth 0.06H in raw units (0.06 in g), on 0–2 in steps of 0.005. Retain observations beyond 2 in the kernel and report them. Weight sheets equally within class and positive observations equally within sheet. An empty positive distribution is unassessable.

Define a qualifying valley using two successive interior local maxima and their intervening minimum. Represent a flat extremum by its midpoint. Require the smaller gap peak ≥0.05, separation ≥0.25, at least 10% weighted mass on each side of the minimum, and a minimum density ≤80% of the lower peak. For multiple candidates choose the deepest proportional valley, then the leftmost. Report all additional peaks. Two fitted mixture components alone cannot pass.

**Statistic.** V equals one minus valley density divided by lower peak density. Set V to zero if no pair meets the location, separation and mass criteria. Record V below 0.20 without calling it a qualifying valley. Calculate V for each sheet with ≥100 positive observations and for the equal-sheet density of each class. Let F be the share of contributing sheets whose own V reaches 0.20. Require ≥10 sheets in total and the representation in §7. Use the stability rule there instead of extreme bootstrap intervals.

Report individual hand × section results and repeat on herbal-only sheets for context. A feature that appears only after pooling different handwriting or section styles is never a pass. Do not pick a threshold for B from any of these curves.

## 5 · Arm B — does the ordering advantage survive a physical ruler?

**Primary cut.** A clear interface with g ≥ t is a physical division. One with g < t is internal. Record uncertain interfaces as missing. Keep independently measurable local joins on the same row. Never fill in uncertain terminal groups or skip across a lost row.

**Late linking.** Only after the physical files are hashed, a separate team receives the row images, frozen form centres and raw ZL3b-n character strings with all spaces, comma signals, separator metadata and boundary flags stripped. Keep sign order and case. Two linkers independently assign contiguous character spans to visual forms. Require identical assignments immediately on both sides of a cut. Use the last raw EVA character on the left and the first on the right. Reject every ambiguous, overlapping or unmappable boundary. No snapping to a nearby separator, splitting a sign, inserting a missing character, using edit distance or redrawing a guide. Freeze mappings before revealing editorial spacing.

**Linking losses.** Before character linking, enumerate the possible ordinary and turn joins and their partners from the physical and layout records. After linking, publish a flow table for each class × split × reading × width class and separately for turn endpoints. Show eligible, submitted, aligned, ambiguous, unavailable, usable and retained counts and proportions, including loss of sheets and of disjoint-line partners. Require ≥80% agreed alignment for each of wide, narrow and turn endpoints within each class and split. Recompute A within linkable positions descriptively. Preserve its image-only primary sample.

**Missing links can force UNANSWERED.** An alignment rate of 80% is a minimum for continuing. It gives no guarantee that the remaining uncertainty permits a decision. A wide–narrow loss difference above 10 percentage points in either calibration class stops B because the training table may be biased. On evaluation, calculate the following bounds for **every** loss rate, including equal loss across widths. The bounds concern evaluation links conditional on the frozen training table. They do not repair training bias.

Freeze the pre-link evaluation roster of sheets meeting the physical and layout floors, the eligible joins, all partner lists and all §5 weights. Apply the support floors again using actually linked joins with surviving partners. If the remaining roster fails, stop as in §2.4. Otherwise, report the linked estimate and retain the full original weights for the bounds, including comparisons lost with a sheet or a last partner. Never redistribute missing weight to surviving comparisons.

For X equal to O or T, normalize the pre-link weights to sum to one within the roster being checked. Let s_X be the sum of known scores times their **original** weights and u_X the total weight of comparisons missing any required character. Count a comparison with multiple missing characters only once per assigned weight. Giving each unresolved score the full range [0,1] yields the following conservative limits.

```text
X in [s_X, s_X + u_X]                                  (fraction)
D in [100(s_O − s_T − u_T), 100(s_O + u_O − s_T)]      (percentage points)
Full width W = 100(u_O + u_T)                           (percentage points)
```

This width is exact for the stated worst-case rule. The endpoints need not be jointly attainable when comparisons share signs. Recompute weights and limits for each §7 roster using its original membership. Apply the same principle to the matched comparison with its own weights. Report u_O, u_T, the limits, W and which decision threshold is crossed. Require the linked result and the entire bounds to support the same verdict on each required roster. For a pass, even the lower limits must clear O = 50%, D = L and matched D = 0. For equivalence the whole D interval must lie strictly inside (−3, +3). For reversal the upper limit must be below −3. Keep the editorial and validation gates. If missing links leave more than one interpretation, record **UNANSWERED**, even with excellent reader agreement.

**Planning estimates.** No measured late-link loss rate exists for this sample. As a scale reference, the [BGT-1 calibration](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md) excluded 5 of 217 matched interfaces because of unresolved locator identity (2.3%). That earlier stage had different readers, units and eligibility. Its rate cannot predict this study’s late-link losses.

For planning, suppose the probability of losing an entire ordinary join is q and the probability of losing each individual turn endpoint is also q. Assume independent losses across required units and equal risk at every weight. An ordinary comparison needs two joins and a turn comparison needs four endpoints. The expected width in points is 100 × [2 − (1 − q)² − (1 − q)⁴]. If q instead describes loss of a complete join for **both** O and T, the expected width is 200 × [1 − (1 − q)²]. These are alternative units for interpreting a loss report.

| Assumed q | Full width with loss per ordinary join and per turn endpoint | Full width with loss per complete join for both |
|---|---:|---:|
| 0.5% | 2.98 pp | 2.00 pp |
| 1% | 5.93 pp | 3.98 pp |
| 2% | 11.72 pp | 7.92 pp |
| 5% | 28.30 pp | 19.50 pp |
| 10% | 52.49 pp | 38.00 pp |
| 20% | 95.04 pp | 72.00 pp |

At 1–2% loss, budget roughly **6–12 points** of total width under the endpoint convention. This is a scenario estimate before any support failure. Clustering and unequal partner counts can change it substantially. A realized width of **6 points or more rules out equivalence** regardless of the point estimate. Even 5.93 points leaves only about 0.035 points either side of zero for the interval midpoint. A wide interval can still permit a clear positive or reversal if it lies wholly beyond the applicable threshold.

**Why one lost turn matters.** Take a B sheet with two separate six-row paragraphs as in §2.4. In either paragraph, turns 1–5 have partner counts 3, 2, 2, 2, 3. If turn 3 loses a character, its own weight and its shares as partner of turns 1 and 5 total (1 + ⅓ + ⅓)/10 = ⅙ of that sheet’s turn score. In a two-sheet stability check this alone adds 8.33 points of width. Even if the other sheets supply enough turns to keep the class above 40, equivalence is impossible on that check. A missing-link bound can therefore decide the outcome before any question about statistical precision.

**Two-join procedure.** Preserve the score and partner weighting of [the original comparison](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md). Train only on the physically wide ordinary joins of calibration sheets pooled across the four cells. This deliberately reserves full evaluation sheets. The historical method trained on all other sheets. Keep the new single training table for both ordinary and turn scores. Freeze the table. Use no turn to train it.

1. Compare two ordinary joins on disjoint lines of the same page and paragraph. Separately compare two same-paragraph turns on four distinct lines. A turn uses the final sign of one line and the first of the next. It has no measured horizontal gap. No drawing interruptions.
2. For observed pairs ab and cd, use P = (n_ab + 1)(n_cd + 1) and Q = (n_ad + 1)(n_cb + 1), with n the frozen ordinary counts. Score 1 for P > Q, 0 for P < Q and 0.5 for ties. Count repeated forms by occurrence.
3. Average over all eligible partners of each join, then equally over eligible joins of that kind within sheet. Compute ordinary O and turn T on the same contributing sheets. Average sheets equally within Currier class. Report score percentages and D = O − T in percentage points, with ties, disjoint row counts, paragraph counts, joins and partner counts. Also report the original join-weighted aggregate as a descriptive bridge.
4. Count each linked turn with at least one surviving partner once, as defined in §2.4. Apply the same partner requirement to ordinary evaluation joins. Require ≥10 contributing evaluation sheets in total, the class coverage of §7, ≥20 eligible ordinary joins and ≥4 eligible turns per contributing sheet, and ≥40 eligible turns per class. Each class must have ≥200 calibration ordinary joins. Report cells with too little material. These floors do not establish power.
5. **Same-row check.** For each eligible pair of turns, compare ordinary joins on the two closing rows against each other and similarly on the two opening rows. Exclude ordinary joins touching a turn's end or start group. Average all comparisons per side and then available sides. Recompute turn-partner weights over supported choices. Require support for ≥50% of otherwise eligible turns per class and positive matched D for a positive primary interpretation.

**Editorial comparison.** After both locks, restore Step 4A's original spaces with uncertain commas joined. Repeat on exactly the same eligible row and paragraph frame and common sheets, training the corresponding editorial table only on calibration material. Report the intersection and differences of physical and editorial cuts, including physical cuts that editors left unmarked. Compute the editorial contrast separately. If its smallest D across the §7 roster checks does not exceed zero, a physical null cannot be called evidence that the editorial choice explains the original result.

**U3 connection.** For each agreed physical interface classifiable in the historical conservative ZL representation, tabulate recorded certain, uncertain and absent separators against the physical rule. Show all denominators, unalignable positions, median g, wide fraction and the paired sheet difference in wide fractions between certain and uncertain separators. Report missing classes without imputation. This diagnostic cannot rescue either primary arm or establish what caused the historical erasure ratio.

## 6 · Non-Voynich controls, precision and sensitivity

**Why a negative image control matters.** Imagine two identical pen movements separated by the same advance distance. A sloping stroke can leave more white columns than an upright stroke. A threshold can then favor particular neighbouring signs even when the sequence is random. A line turn has no comparable horizontal selection. This alone could create an apparent ordering advantage.

Use the following named synthetic controls, each a separate non-Voynich book of 18 calibration and 17 evaluation sheets apportioned as in §2. For the standard book use four faces per sheet with exactly ten rows per face, a six-row paragraph followed by a four-row paragraph, and 32 signs per row (§2.4). Apply §2.3 to this book using face IDs 1 through 4 within each sheet. The second batch instead uses the retained frame below. Symbol IDs 0–7 are equiprobable. Except where specified, every sign is independent. Each row is a new draw. No Voynich shapes, words or gap measurements enter these books.

| Control | Construction and expected decision |
|---|---|
| **Single-spacing** | Interior clearances follow a single normal distribution with mean 0.27 and SD 0.11, truncated at zero by rejection. Both arms should withhold a positive decision. |
| **Shape only** | Independent sign IDs. Run all five geometries below separately. Measure how the ruler selects sign pairs even with independent IDs. |
| **Two sizes, random signs** | Draw a wide state independently with probability 0.20. Narrow gaps have mean 0.14, wide gaps 0.70, both SD 0.06, positive truncated normal. A should pass and B should withhold. |
| **Two sizes, planted pairing** | Same sizes. Across each wide state, with probability 0.60 set the following ID to (previous ID + 1) modulo 8, otherwise draw independently. Narrow positions and row starts use independent IDs. A and B should pass. |

### 6.1 · Geometry controls

All distances here are in H units. Use body cells of width 0.60 and an advance of 0.75 plus independent Gaussian jitter of SD 0.08. Trim ink at the left and right of ID i by lᵢ and rᵢ. For adjoining IDs i,j the mean clearance before jitter is m = 0.15 + rᵢ + lⱼ. Redraw only the jitter on negative clearance, leaving the IDs unchanged. Retain zero. No adjustment to the observed manuscript effect.

| Model | Right trim | Left trim |
|---|---|---|
| G0 · original two levels | 0.20 for odd i, else 0 | 0.20 for i ≥ 4, else 0 |
| G1 · eight levels, original range | 0.20 i / 7 | 0.20 (7 − i) / 7 |
| G2 · eight levels, wider range | 0.30 i / 7 | 0.30 (7 − i) / 7 |
| G3 · eight levels, permuted | 0.25 i / 7 | 0.25 ((3i + 1) mod 8) / 7 |
| G4 · continuous | independent uniform [0,0.25] for each of eight IDs | independent uniform [0,0.25] for each of eight IDs |

Draw G4's 16 values once per book, right then left in ascending ID, sharing the same outline between calibration and evaluation. The 0.30 range is an explicit stress condition. It is not an attribution to Grokbot. G1 isolates number of levels from their range. No trimming applies to the three direct-clearance controls.

For each sign use a solid rectangular body of width 0.60H before trimming, with a top tab identifying the ID outside the projection band. Put a one-pixel tab at the corresponding eighth-bin midpoint above the body. Keep the tab outside every projection band. For the three direct-clearance controls advance by body width plus the sampled gap. In the five shape controls use the ink body midpoint as centre. Set the first cell origin to zero, accumulate unrounded advances and round only rasterized left and right edges, using half-open pixel intervals. Use H = 32 pixels, dark ink 40 on paper 230, nearest-pixel rounding half up, no rescaling. Archive the true centres, edges and states. Run the extractor on rendered pixels with known guides and centres. Require ≥95% of projected clearances within 0.05H of rendered truth. A separate blinded human check on the first two rows of each model's first calibration sheet in replicate 1 of batch 1 must also pass the §3 measurement tolerances where defined. These simple controls check implementation. They cannot reproduce all manuscript difficulty.

### 6.2 · Staged validation

No batch may run under this draft. After the relevant permissions, use PCG64 with SeedSequence [20261226, batch, model, phase, replicate]. Batches 1 and 2 use the standard book and the blinded retained layout respectively. Models 1–8 in order are Single-spacing, G0 through G4, Two sizes random, Two sizes planted. Phases 1 and 2 have disjoint seeds. Replicate numbers start at 1. Freeze environment, rasterizer, drawing order, test fixtures, masks, and deterministic tie rules in a checksum-signed implementation record before use.

Use only anonymous row order, sheet and cell codes, row lengths in forms, approved paragraph layout and missing-position masks in batch 2. No actual widths, identities or outcomes. Preserve all removed-row breaks. Recreate the calibration-only percentile rule inside each synthetic book, with no transfer of manuscript widths. Also report 0.45 separately to connect with Appendix A. Apply the same physical support, scoring and roster rules as for the manuscript. For automated synthetic validation use the known centres and guides as agreed annotations. In batch 2 transfer unresolved positions as missing. Omit reader-specific sensitivities and use the same projected values for both readers. For known synthetic characters, omit editorial corroboration, alternate transcription vetoes and human link loss other than the retained blinded masks. Neither the algorithm nor the custodian releases evaluation outcomes until the following decisions are frozen.

1. **Build the nuisance limit.** For every geometry, batch and class run 200 phase-1 books. Use the same 200 books for both classes within a batch and geometry. A replicate supplies the full-roster D and the maximum roster-check D for its class. Require ≥190 usable per cell. Set L to the maximum of 3 pp and the linearly interpolated 97.5th percentiles of maximum D over all these cells. Lock one common L for the primary analysis. Give each alternate ruler its own identical procedure. Do not estimate L from the manuscript result. This guards only against the modeled geometries. Even a B pass cannot exclude other effects of sign shape.
2. **Validate independently.** Run 200 phase-2 books per model and batch. For each class and the combined decision, require ≤10 positive A decisions on Single-spacing and ≤10 positive B decisions **per negative model**, including each of G0–G4, Single-spacing and Two sizes random. Require ≥160 A passes on each two-size model and ≥160 B passes on planted pairing with L applied. Require ≥190 usable per model per relevant arm. Lack of adequate detection or specificity stops the affected arm as UNANSWERED before primary scoring.
3. **Report precision before claiming a negative.** For each batch-2 model and class publish the retained sheets and turns, median D, 2.5th and 97.5th percentiles of D, 95th percentile of absolute D under the independent two-size model, median and 95th percentile of the roster sensitivity span, and counts cleared, unresolved and reversed under §7. Include the percentage of full sensitivity ranges strictly within ±3 pp and the fraction of planted ranges clearing L. Report empty cells. These are design operating characteristics under known generators.
4. **Enable a negative only if demonstrably attainable.** Three points is a proposed practical resolution, not an estimated precision. Require ≥160 of 200 bounded negatives in **each** batch, class and joint decision for A under Single-spacing and B under Two sizes random. For a B equivalence claim also require the batch-2 95th percentile of absolute null D <3 points per class. Failure disables that negative verdict. Never widen the band to obtain an answer. Unusable books count toward the denominator but never as successful detections or exclusions. For simulation validation apply the numerical §7 rules without the validation gates themselves.

### 6.3 · Sensitivities

Repeat A with bandwidths 0.05 and 0.08. Repeat B at the calibration 75th and 85th percentiles. Repeat both with each reader alone and with bands 0.10–0.90H and 0.20–0.80H, changing one setting at a time. Derive the corresponding calibration ruler separately for each version. No selected best result. An unavailable primary measurement sensitivity precludes an unqualified pass.

Repeat B in IT2a-n and reduced RF1b separately, retaining native encoding, a fresh calibration table per reading and the same image decisions. No unreported complete-case restriction. Missing loci stay missing. For each alternate, recompute ZL on their common rows. Apply primary mapping and coverage floors to each common roster. A supported reversal relative to common ZL gives MIXED. For partial coverage below a floor, or a wholly absent reading, retain a labelled ZL-only decision and report cross-reading transfer UNANSWERED. Do not fill an absent alternate from ZL. An alternate reading can never rescue the primary decision.

## 7 · Fixed-roster decisions

**Scope.** Four Currier B evaluation sheets occupy just two two-sheet cells. Drawing twice with replacement from two sheets gives three possible multiplicity patterns per cell, hence nine joint patterns. Increasing the number of draws adds no distinct configurations. This revision removes the former extreme-percentile bootstrap for both classes. It makes a finite-roster decision conditional on the frozen training material. There is no population confidence interval, p-value, claim of independent replications or across-scribe generalization.

**Representation.** Apply all support requirements to the full eligible roster for each arm separately. Require ≥10 contributing evaluation sheets overall, including ≥6 Currier A sheets spanning both eligible sections and ≥3 quires, and all four Currier B sheets, E-1, E-2, M-2 and M-4. A missing B sheet gives UNANSWERED for that class. Publish whatever estimates survive, including all sheet and quire estimates. A sheet's rows cannot increase the independent sheet count.

**Stability sets.** For Currier A inspect the full roster and every leave-one-quire-out subset. For Currier B use the full four, each two-sheet quire, and each of the four one-E plus one-M pairs. These are overlapping checks. Do not rerun sample-size floors on intentionally reduced sets. Keep full-sample eligibility and calibration fixed. Recompute the equal-sheet density and F for A, and equal-sheet O, T, D and the same-row check for B on each subset. Show all values and minima/maxima. Undefined reduced metrics give UNANSWERED.

| Arm | Positive on a roster | Bounded negative on a roster |
|---|---|---|
| A | V ≥0.20 and F ≥0.50 | V <0.20 and F <0.50 |
| B | O >50%, D > L and same-row matched D >0 | Strictly −3 < D < 3 pp, or clear reversal D < −3 pp. Either requires positive editorial D. |

Apply the §5 missing-link limits to Arm B before declaring a category. An interval that straddles decision regions forces UNANSWERED. Require the same positive or negative category throughout each class's stability sets. Do not pool a reversal with equivalence. For B, **3 ≤ D < L is UNANSWERED**, as are D = L and D = −3. This applies even if a historical benchmark is met. A roster outside both decision regions is unresolved. A combination of opposing decisive results is MIXED. When there is an unresolved roster, missing required evidence or failed validation, UNANSWERED takes precedence, with any split outcomes separately logged.

**Combine within each arm.** Both classes positive gives PASS. Both supporting the same bounded negative gives FAIL for that specified prediction. Opposite decisive class results or equivalence in one and reversal in the other give MIXED. An unresolved class gives UNANSWERED, with the other class retained in the report. For otherwise decisive A results, crossing the 0.20 depth threshold under an adequately supported sensitivity gives MIXED. For a B pass or clear reversal, a change of sign or loss of the primary decision region under such a check gives MIXED. For a B equivalence decision, require sensitivity point estimates to remain within ±3 points or report MIXED. A missing required reader check or inadequate primary coverage gives UNANSWERED. A missing alternate transcription is a stated limitation, never positive evidence. No sensitivity may upgrade a primary result.

| A | B | Joint interpretation |
|---|---|---|
| Pass | Pass | Two repeatable gap scales coexist with an ordering advantage recovered using image-defined cuts. Historical word status stays open. |
| Pass | Fail | Physical spacing classes survive. The predicted ordering advantage fails at the specified resolution. |
| Fail | Pass | A physical cutoff retains information even without two distinct peaks. Consider a continuous spacing convention or residual shape effects. |
| Fail | Fail | Retire both operational predictions at this resolution. A transcriber contribution remains possible. |
| Mixed or unanswered | Any, or vice versa | Preserve each verdict. Name the failed gate or disagreement. No combined claim. |

Stop on failed custody, leakage, unexplained hash changes, unavailable independent readers or broken reliability before either primary score. A later arm-specific failure need not cancel an independently valid arm. For an adequately measured null retire the tested prediction. For inadequate sensitivity mark it closed for now. No retries, relaxed exclusions or retuning on evaluation material.

## 8 · Handoff and lock order

**For Grokbot and Voynich Checker.** Supply the precise eight-level bearings, sign weights, pitch, negative-redraw and rounding assumptions behind +11.77 pp. Challenge the sampling cap, fixed-roster thresholds, missing-link bounds and nuisance limit. In particular, check whether any purportedly negative decision remains reachable. A passing publication check has no scientific force.

**Before reader custody.** Verify the seven separate human roles first. Without them stop, even after sign-off. Record the independent review and any changes in a new version. Obtain Kim's written approval and explicit decision on the wider spacing hold. Obtain the separate exclusion authority if needed. Implement the archive and eligibility checks under that scope. Until those prerequisites are met, no calibration exercise, including an informal trial of Otsu on a few lines.

**Sequence once authorized.** Freeze source identities, protocol, code, seeds, staff, split and permitted exclusions. Verify custody. Freeze roster. Apply the blind layout support check of §2.4. Complete calibration annotations and agreement before exposing evaluation rows. Seal evaluation annotations, thresholds and image-only decisions before late character linking. Freeze mappings and eligibility. Recheck surviving partners and weighted missing-link widths. Validate controls against the masked frame before revealing target scores. Restore editorial spaces last for the paired reference comparison. Publish losses, validation output, decisions and failed gates. Log unexpected changes and stop before any rerun.

**Governing records** · [Study 3 assignment](../README.md) · [Adopted rules](../../../AGENTS.md) · [Authority v2.3](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v2.3_2026-12-21.json) · [Baseline erratum](../../../SCIENTIFIC_REASSESSMENT/EXTERNAL_REVIEWS/VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_STATUS_AND_ERRATUM_2026-12-25.md) · [Boundary input checksums](../../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/Replay.md).

Senior v9.3 remains active. The eight holds, the overlap freeze and the closure of Physical Boundary remain in force. Study 1 and Junior remain separate.

## Appendix A · Independent mathematical check of the shape objection

**Paper derivation, no simulated or manuscript result.** A sloping or recessed edge changes the white interval selected by a ruler. With independent signs, that selection can still make the observed neighbours more likely than the exchanged ones. This possibility bears directly on the proposed ruler. The old 62.29% score used editorial spaces, so an effect in this model cannot by itself explain that observation.

Use the continuous approximation to v1.0 with pitch clearance 0.15, Gaussian jitter σ = 0.08, a fixed cut c = 0.45 and negative clearances redrawn with IDs held fixed. In body-height units let mᵢⱼ = 0.15 + rᵢ + lⱼ. Write Φ for the standard normal cumulative distribution function. Conditional on an accepted nonnegative clearance, the probability of a wide gap is

```text
wᵢⱼ = Φ((mᵢⱼ − c)/σ) / Φ(mᵢⱼ/σ)
pᵢⱼ = πᵢ πⱼ wᵢⱼ / Σₖₗ πₖ πₗ wₖₗ
```

Here π is the independently drawn sign distribution and p is the distribution among selected ordinary joins. In the infinite-training limit, two independent joins whose endings are i,k and beginnings j,l give competing products pᵢⱼ pₖₗ and pᵢₗ pₖⱼ. For distinct rows and columns of this probability table, each assignment occurs in two orders. Giving half credit to ties, the gain over ½ for that rectangle is the absolute difference of these products. Equal endings or beginnings contribute no gain. Summing gives

```text
O = ½ + sum over i < k and j < l of |pᵢⱼ pₖₗ − pᵢₗ pₖⱼ|
T = ½   for independent unselected turns by exchange symmetry
D = 100 (O − T)   percentage points
```

Strict gain requires a nonzero determinant somewhere. Selection weights that factor into a pure left term times a pure right term give zero. Additivity of the unthresholded widths alone is insufficient to guarantee a positive effect. The normal CDF argument also needs to account for the redraw denominator.

**Two equally frequent levels per side.** The four selection probabilities are approximately 0.000091, 0.10565, 0.10565 and 0.89435. The single normalized determinant gives

```text
100 × |0.000091 × 0.89435 − 0.10565²| / (0.000091 + 2 × 0.10565 + 0.89435)²
≈ 0.91 percentage points
```

**Eight equally frequent levels on each side.** Taking 0, 0.20/7, …, 0.20 on both sides, reorder columns by increasing trim. The unnormalized matrix entries depend on i+j, with indices 0–7. A rounded hand check gives the following successive weights for sums 0–14.

```text
0.00009  0.00035  0.0012  0.0037  0.0101  0.0248  0.0540  0.1057
0.1860   0.2960   0.429   0.571   0.704   0.814   0.894
```

The weighted cell total is about 13.6. Summing absolute unnormalized minors gives roughly 13, hence an advantage of about 100 × 13 / 13.6², or **roughly seven percentage points**. This is an approximate hand calculation for one specified range. It does not reproduce or refute the review's **+11.77 points** for an unspecified range. That number stays unverified pending the original inputs. At H = 32 pixels, a 0.45H cut requires at least 15 empty columns. Subpixel placement, rasterization, finite training, partner eligibility and ties all affect the actual score. Neither theoretical figure substitutes for §6 validation.
