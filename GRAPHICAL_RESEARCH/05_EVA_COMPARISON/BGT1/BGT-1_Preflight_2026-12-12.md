# BGT-1 · Boundary and Grouping Transfer Test

**Preflight of v0.1 · 12 December 2026 · Voynich-Graphical-Research · Awaiting author review**

**Revise before freezing.** The proposed photographic sample fits the training data. A decisive predictive test at 0.02 bits per target is possible only under favorable precision assumptions. The clearest test asks whether an unbroken sequence helps predict what follows the same sequence written with one certain internal space, and vice versa. No eligible family in this inventory had a certain separator moving between two different internal positions.

| Question | Preflight assessment |
|---|---|
| Is there a new scientific question? | Yes, if the decisive comparison isolates borrowing between two independently checked spacing variants. Part of the search has already been done. |
| Are there 12 families and 12 controls? | Yes at the transcription and source-availability level. There are 21 eligible period-versus-absence families. At least 16 can supply four distinct lines apiece without sharing a line across families. |
| Can the images settle it? | Original sources are accessible. Finding the precise interface and confirming the same graphical components remain open. Require two independent measurements before revealing separators. |
| Are 48 sites sufficient? | For an operational photographic screen. Prediction needs all eligible occurrences of the successful families on separate sheets. Rarer layouts are scarce. |
| Should v0.1 proceed unchanged? | No. Set the target, masking, borrowing rule, sheet weighting and precision criteria first. Consider moving five untouched development sheets to evaluation. |

**Review scope**

The two leads reconciled transcription and photographic coverage. Separate reviews covered earlier work, statistical design and an adversarial challenge. This review counted availability on training sheets only. No family, location, control, split or measurement rule was frozen. The team did not annotate BGT photographs, analyze flanking text, fit a predictor or inspect BGT predictive outcomes. No current investigator should serve as a blind reader. Stages 1–5A, Senior v8.8.47 and Junior retain their existing status.

## 1. What the test would add

- **URT-0 remains `MIXED_UNIT_SENSITIVITY`.** U1 failed its bifolio robustness condition despite a pooled +4.19 percentage points. U2 failed its practical depth criterion. The 32–64 merge region was descriptive. U3 passed. After erasing separators, BPE-64 crossed 388/1,812 comma positions (21.41%) and 527/20,100 period positions (2.62%). The quire interval for the difference was +9.72 to +21.89 points. This establishes different behavior under that procedure. It does not tell us the physical width, lexical status or historical function of a gap. [S1]
- **The November search is the closest overlap.** “One different gap” already counted 11,963 cross-sheet occurrence pairs matching one apparent group to two without repeated flanks. These pairs reuse occurrences. After excluding the discovery sheets, neither ZL nor Takahashi yielded new four-versus-five or doubly flanked three-versus-four passages. All 199 ZL shuffles also yielded zero on the strict comparison. Some photographs showed a spacing difference while sign identity remained doubtful. Use Phase A for eligibility alone. Requiring repeated neighbors would duplicate the earlier question and bias Phase C. [S2]
- **Other checks constrain interpretation.** November records already cover edition-dependent joins, disagreement and gap width versus uncertainty. A different predictor gained 0.01414 bits with sheet weighting and 0.00710 with character weighting. Its extra sharing gain was 0.000548 with a 95% bifolio interval of −0.00079 to +0.00195. These results motivate a matched control and fixed weighting. Their effect sizes cannot supply BGT's variance. [S3]
- **Stage 5A tested recovery at supplied addresses.** Of 84 clear targets, 74 matched at high placement confidence in at least one of three readings, including 45 fixed regroupings. One was tentative and nine missed. The audit preserved a recorded break at KF076. The reviewers saw proposed intervals. This leaves reverse localization, independent gap measurement and predictive utility open. Stages 1–4 retain their original primary, supplementary and control findings. [G]

**Distinct question.** With the same visible text and the same two training tables, does allowing one verified layout to contribute to the other improve prediction on other physical sheets? This is where BGT can weaken the hypothesis. If a precise result rules out a useful gain against the separate-layout control, the borrowing rule fails even if it beats conventional tokens. Ordinary regularization, shared writing habits and layout constraints could still explain it.

## 2. Availability without opening evaluation outcomes

### Source and partition

Use the native `ZL3b-n.txt` in the [pinned source pack](https://github.com/Svedkim/Voynich-Graphical-Research/blob/42ece3f5d0ba8e742a956ec236c31aff2534c358/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/README.md), IVTFF Eva- 2.0 M 5. Its 411,671 bytes matched SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`. The adjacent `ZL3b.txt` is a converted STA edition. Step 4a supplies IDs and physical metadata only. Step 4b token types and the parser's `word_count` cannot be used to reconstruct boundaries. That helper recodes drawings as periods and can collapse commas.

The native headers give 227 page IDs on 52 bifolios. P0 and P1 are ordinary and displaced paragraph text. All 3,957 such locus/page/sheet keys agree with Step 4a across 204 page IDs and 50 bifolios. Use quire plus within-quire bifolio (`$Q-$B`). Keep opposite sides, conjugate leaves, panels and every derivative of a sheet together.

For this sizing calculation only, sort these 50 IDs by ascending P0/P1 line count, then ID. In each consecutive block of five, sort by SHA-256 of the ASCII string `BGT-1-v0.1|` plus ID. Use the first three for training, fourth for development and fifth for evaluation. This uses structural counts only. The **same 30 training sheets** underlie every figure below. Preserve the untouched pool. Do not search alternative splits for better coverage.

| Allocation | Train sheets / loci | Development | Evaluation |
|---|---:|---:|---:|
| Original proportions | 30 / 2,370 | 10 / 779 | 10 / 808 |
| Recommended before freeze | 30 / 2,370 | 5 / 438 | 15 / 1,149 |

The proposed change prioritizes more independent sheets for estimating uncertainty in the paired losses. It limits the data available for tuning. The recommendation shifts the fourth-ranked ID of blocks 1, 3, 5, 7 and 9 to evaluation. All 20 reserved sheets were used only for source integrity and metadata in this inventory. No BGT candidate or continuation inventory was taken from them. These would be study-specific holdouts in a previously studied manuscript.

### Separator integrity

Keep literal, case-sensitive EVA code characters and one state between every adjacent pair. A period means a certain recorded space, a comma means uncertainty and absence means only that no separator was recorded. Thus `AB.CD`, `AB,CD` and `ABCD` share an index key but recover three distinct strings from their gap vectors. Neither gaps inside markup nor drawing interruptions become ordinary separators.

For this preflight, require four to eight ASCII letters making one or two complete apparent pieces. Outer edges are locus edges or top-level periods/commas. Retain the full state and position of internal and exterior marks. Respect physical file wraps within a locus. Exclude an entire affected piece at markup, alternatives, ligatures, unreadable or rare codes, tags, comments or drawings. Never bridge an exclusion, line or drawing. This conservative interpretation omits some usable material. It does not count arbitrary substrings.

- All 2,370 training bodies reconstructed exactly after joining file wraps. The inventory retained a reversible record of interior states, exterior marks and offsets through counting. There were 16,384 top-level periods and 1,467 commas. Of 20,221 pieces, 1,040 were excluded, including 422 touched by drawings. Clean pieces contained 76,653 unmarked internal positions.
- All 19,641 eligible windows round-tripped exactly. They included 3,608 periods, 915 commas and 89,624 unmarked internal positions, with overlap. Synthetic cases checked all three states and barriers. The checks apply to this preprocessing path. The future model inputs must retain those states too.

### Family counts

Require two witnesses per layout on **four different physical bifolios**. Each layout needs at least two sheets, their union at least four. Counts are distinct spellings per column. Columns overlap. “Visible edge” requires a period or comma after the complete group, available before predicting a character. No following character was consulted for admission.

| Training scope | Any different layout | Presence or position differs, allowing comma | Certain period vs absence | Period moved |
|---|---:|---:|---:|---:|
| All, including line ends | 84 | 81 | 49 | 0 |
| Direct photo pages, including line ends | 59 | 55 | 32 | 0 |
| All, visible edge | 63 | 61 | 34 | 0 |
| **Direct photo pages, visible edge** | **45** | **42** | **21** | **0** |

A period-versus-comma change at one site can reflect a change of confidence alone. Reserve the primary comparison for the 21 period-versus-absence families. Commas remain visible and distinct in the underlying text and outer edges. No claim about moving gaps is supported by this sample definition.

Removing every line shared by two eligible families still leaves 16 with valid four-sheet support. Outside all 299 candidate lines, 224 spellings occur in just one clean layout in training and offer four direct-photo sheets. A line-conflict bound guarantees at least 14 mutually disjoint potential control quartets. Matching, identity and legibility are untested. No locations were chosen.

## 3. Photographs and independent measurement

The official Yale v1.1 manifest represents 213 source scans in 13 archives. The active set has 212 original TIFFs and two lossless halves for the oversized rosettes scan. The live filenames and sizes agree with the access inventory. A nontext cover, Yale 1006074, passed download and SHA-256 comparison. This was a technical access check. The other images were not individually rehashed. Use the original TIFF route even where an older study copy exists. The [earlier manifest](https://github.com/Svedkim/Voynich-Graphical-Research/blob/42ece3f5d0ba8e742a956ec236c31aff2534c358/07_PHOTOGRAPHIC_SOURCES/README.md) records JPEG streams for J–L despite their extensions. [Y]

Of 129 training page IDs, **99 have a direct single-side Yale source and unique Step 5B line records for all 1,986 loci across 28 bifolios**. The other 384 loci on 30 panel or composite IDs have folio hints, only 29 with line coordinates. Keep them outside the photographic pilot by design. Retain their eligible text for prediction.

**A line box cannot identify the gap.** Step 5B did not validate token-level horizontal coordinates. In LC3, scaling to Yale images yielded only 9 usable target-plus-control cells against 24 required, and 3 mass-near cells against 12. VDI-1 replayed annotation geometry without independently validating the ink. A reader cannot be asked to confirm a boundary already implied by the box. [S4]

### Recommended pilot contract for author review

1. **Keep 12 × 4 and 12 controls.** Use a fixed, seeded ordering of eligible families and lines under the four-sheet and disjoint-line constraints. The ordering must be independent of spelling frequency beyond the eligibility minimum. Resolve conflicts before the draw is locked. Do not condition on neighboring signs, continuations, visible width or perceived clarity. Lock both layout IDs, the changed internal offset, crop procedure, controls and the no-replacement rule before viewing candidates.
2. **Separate location from judgment.** A coordinator registers the Yale row using block order and surrounding landmarks. A mapper receives gap-stripped central characters and anchors on both sides, with line starts allowed as anchors. Lock the correspondence or record ambiguity without using the expected break, any gap-width score or a nearest-gap adjustment. EVA characters can form a single composite. Do not allocate equal pixel widths or force a cut inside a composite.
3. **Use two fresh, isolated readers.** Give each a different random order of whole rows or wide, noncentered strips at native scale. Remove filenames, metadata, folio IDs, boxes, target offsets, pairings, status and transcripts. No shared history, source directory, peer annotations or access to the key. Readers record all identifiable components, contacts, overlap, doubtful identity, local body height and intervening signed horizontal gaps. Freeze both records before joining the private positional key. Shared unrestricted project access would leave blinding unverified. If isolation is unavailable, stop.
4. **Calibrate separately.** Use disjoint training material outside the pilot. Fix the body band, edge conventions, handling of touching shapes and a gap tolerance expressed in local body heights. One conservative choice is the 95th percentile of absolute between-reader differences on independently matched calibration gaps with a one-pixel resolution floor. Poor or sparse calibration is a stop. A contact can be recorded without inventing an invisible interface. A comma carries no assumed physical rank.
5. **Make the photographic gate falsifiable.** For each reader independently, require defensible graphical identity and alignment of all four sites. The smaller normalized gap in the period pair must exceed the larger in the unmarked pair by more than the locked tolerance at the specified offset. Both readers must pass. Record each disposition as confirmed physical variation, transcription disagreement without demonstrated variation, disputed graphical identity, or unresolved alignment. Keep reasons, reverse contrasts and disagreements. Report agreement over every assigned site, including detection failures.
6. **Use three matched sham quartets.** Within each unchanged layout, assign a fictitious two-versus-two split before viewing, matching position, hand and scale where feasible. Interleave with candidates. As a proposed safeguard, stop if any quartet shows a concordant separation in either direction under the same rule, or if a control cannot be assessed. Three quartets can reveal a gross problem but cannot establish a low false-positive rate. Require at least eight of the original 12 families. If fewer pass, stop before C or D. A failed screen weakens the photographic premise for this sample. It cannot prove that conventional spacing is correct.

## 4. The prediction comparison

**Fix the target before selecting occurrences.** A complete group is recognizable only after its end is visible. Supply the external period or comma to every model and forecast the first native letter immediately after it. This is conditional onset prediction. It does not evaluate whether a break should have occurred. If the end mark is hidden, the whole-group design can leak the answer through eligibility.

- Use all occurrences of the two frozen layouts of each passing family in the appropriate split. Photographic support is at family level. Evaluation occurrences inherit no individual ink certification. Exclude other layouts from this comparison by rule. No filtering on held-out survival.
- Match suffixes of the visible prefix only. Resolve coincident hits once per target by longest complete eligible spelling then fixed ID. Do not inspect the next character or the later end of a token. Emit predictions before a separate scorer checks target legibility. If the immediate target is markup or unreadable, log one common unscorable event without skipping ahead. Keep rare but valid letters in a fixed, smoothed alphabet.
- Use the same line-local prefix, e.g. 16 code letters with all intervening and bounding states, for every arm. Break at drawings and exclusions. The window must encode the full longest family and edges. Give all arms the same training events, vocabulary, external information, smoothing opportunity and normalized next-letter loss. Keep photo features, future line length and full-sheet statistics out. Fit on training only. Limit development to global settings with a predeclared fallback. Freeze all settings before Phase C. No online adaptation on evaluation sheets.

| Arm | Proposed construction |
|---|---|
| A · conventional | Back off by complete apparent pieces, retaining boundary class and an open-vocabulary next-letter distribution. |
| B · boundary-aware | Smoothed suffix counts over literal letters and separator states, including histories long enough for the entire family. |
| M · separate layouts | Add a continuation table for each exact spacing variant to the B prediction. |
| C · shared layouts | Use the very same two tables. Borrow a fixed fraction from the other layout while retaining the current one. |

For example, let `r_v` and `r_w` be the two training continuation distributions smoothed with the same positive prior. For layout v use `M = (1−β)B + βr_v` and `C = (1−β)B + β(0.75r_v + 0.25r_w)`. Swap v and w for the other layout. The mixing fractions are design suggestions, with no optimization against BGT outcomes. Use one common positive β, fixed in advance or chosen symmetrically on development. Both models retain two tables and identical parameter budgets. Only borrowing differs. Keep the external boundary class in B and apply the same conditioning convention to both tables.

**Phase C stays secondary.** Its four following characters include the answer to D. Keep it on training → development only, after D is specified, and never use its results to alter D. Predict which frozen layout occurred from a baseline with family, attributed hand, Currier, section and line/paragraph position, then add up to four literal codes per side. Fix missing-context rules. Avoid token counts or positions that encode the disputed split. Use measured writing size and remaining space only where independently available. The selected 48 photographs cannot adjust the whole corpus. Sparse overlap or confounded hands and sections make a contrast non-estimable. A null diagnostic does not establish interchangeable units.

## 5. Precision and decision

The photographic sample and predictive denominator are different. Across all training pages, the 21 direct-source families have 390 visible endpoints on 28 sheets. The less frequent layouts account for 114 of these endpoints, counting each family separately. Only nine families have at least five occurrences of both layouts, three have at least ten, and none have twenty. Only six have both layouts on five or more sheets.

| Passing families | Training ceilings, total / rarer | 10-sheet illustration | 15-sheet illustration |
|---|---:|---:|---:|
| 8 | 286 / 77 | 98 / 26 | 139 / 37 |
| 12 | 334 / 94 | 114 / 32 | 162 / 46 |

Each ceiling sums the largest counts independently. The two maxima need not be attained by the same families. The illustrations simply multiply by 808/2,370 or 1,149/2,370. They are optimistic scenarios, **neither forecasts nor bounds on held-out counts**. Actual support could be far lower or differently distributed. Including any layout would lift the 12-family total ceiling to 1,142 but the rarer ceiling only to 97. This is a poor reason to broaden the question.

**Keep 0.02 bits as a proposed practical margin.** It corresponds to one bit per 50 targets or about 1.38% lower perplexity. No evidence here establishes it as a natural cutoff. Prefer 30/5/15 if tuning is kept minimal. Five development sheets are too few for per-family tuning. Do not lower the margin to secure a positive.

**Proposed inference.** Average paired gains `loss(control) − loss(C)` in bits within each contributing physical bifolio, then give bifolios equal weight. This explicit change protects against one long sheet dominating the result. Report the raw character-weighted estimate descriptively. Give support by sheet, family and training-defined layout frequency, including empty cells. A result concentrated in one layout cannot establish two-way transfer.

For planning, use simultaneous 95% Bonferroni t intervals for the three gains versus A, B and M. With G informative bifolios and sample SD s of paired sheet means, the half-width is `t(1−0.05/6, G−1) × s / √G`. This approximation assumes independent, comparably precise, roughly Gaussian sheet means. Shared quires, sparse sheets, skew and heavy tails can make it optimistic. Apply the calculation to actual contributing sheets, never the nominal allocation.

| Contributing sheets | Half-width as a multiple of s | Maximum observed s at zero gain to exclude +0.02 | Population SD for 80% chance of exclusion at true zero |
|---:|---:|---:|---:|
| 8 | 1.106 | 0.01809 | 0.01379 |
| 10 | 0.928 | 0.02156 | 0.01635 |
| 15 | 0.702 | 0.02850 | 0.02144 |

These probabilities concern **one comparison**. For example, with a true sheet SD of 0.03 and zero gain, the chance of excluding +0.02 rises from 27% at ten sheets to 47% at fifteen. With independent, balanced target gains of SD 0.10, about 330 targets would be needed at fifteen sheets for 80% exclusion, or 420 with within-sheet correlation 0.01. At SD 0.05, about 90 would suffice. These are assumptions, not measured BGT dispersions. The design cannot promise a decisive verdict.

### Proposed verdicts

- **Positive transfer** requires every point gain to reach 0.02 and every lower bound to exceed zero. This demonstrates a positive gain with an observed practical size. Only lower bounds above 0.02 establish that size with corresponding confidence. At a true gain of exactly 0.02, a symmetric unbiased estimate clears the point threshold only half the time even before other requirements.
- **Scoped negative** follows if a simultaneous upper bound is below 0.02 for a required comparison. Specify which one failed. Only exclusion against M directly rules out a practical borrowing gain under this rule.
- **No special advantage demonstrated** if C beats A alone or cannot beat M. If the relevant interval still permits a useful gain, record the result as inconclusive. A failed photo gate, insufficient cross-sheet support or unreliable intervals are also inconclusive for prediction. As an operational floor, require ten contributing evaluation bifolios for the proposed 15-sheet design, with both layouts represented in the evaluation pool. This floor cannot guarantee power.
- **Interpretation.** Context sensitivity and useful sharing can coexist. A predictive win would not eliminate handwriting, confidence or available-space effects. A precise loss would weaken this grouping rule without proving a universal conventional segmentation. No post-evaluation substitutions, threshold changes or repeat attempts.

## Source and replay notes

- **[S1]** Dropbox `/Voynich Manuscript/00_AI_NAVIGATION/README_FIRST.md`, `START_HERE.json`, live authority v1.5 and successful activation receipt of 8 December. The supplied v8.8.47 corpus matched SHA-256 `3c909ce43627ad6b12161b5f9ae5e6ec1e9d3eff6956320e36eba474ff60c1bd`. See `urt0_final_scientific_closeout_v0_1.formal_result`, U1 consistency audit and November records R310–312.
- **[S2]** `senior_late_november_december_research_v0_1` → ROLES-LAYOUT → `Voynich_Roles_and_Layout.pdf`, pp. 4–5, 24 November. Also MASKED-GROUPS and NEURAL-STAGE2 for different access and boundary policies.
- **[S3]** `senior_postfreeze_current_scientific_view_v0_1` CV-03/04/08 and `senior_november_reconciliation_evidence_v0_1` NOV26-R001/007/015/016/204/205/208/210/217. External reports are prior evidence with their original limitations.
- **[S4]** `image_text_coupling_step5b_v1_3.coordinate_alignment_test`, `lc3_visual_prefix_extent_pilot_v0_1` and `senior_december_08_research_evidence_v0_1` VDI-1. No independent accuracy of transferred glyph coordinates is assumed.
- **[G]** [Graphical research status](https://github.com/Svedkim/Voynich-Graphical-Research/blob/42ece3f5d0ba8e742a956ec236c31aff2534c358/00_NAVIGATION/RESEARCH_STATUS.md) at commit `42ece3f5d0ba8e742a956ec236c31aff2534c358`, [Stage 5A record](https://github.com/Svedkim/Voynich-Graphical-Research/blob/42ece3f5d0ba8e742a956ec236c31aff2534c358/05_EVA_COMPARISON/STAGE5A_TRANSCRIPTION_AUDIT/README.md), supplied `Stage5A_Audit(1).pdf` pp. 1–3 and `Voynich_Stage5A_Result_Review_2026-12-12.md` §§1–2. The latter records were consulted separately because the repository import was pending.
- **[Y]** `/Voynich 2/30_SOURCE_MATERIAL/YALE_MS408_HIGHRES/00_MANIFEST/YALE_MS408_EXTRACTED_IMAGE_ACCESS_MANIFEST_v1.1_2026-09-26.json` and the live access listing, read only.
- **Replay** · The companion archive contains the aggregate counts in `availability.json`, the training inventory in `availability.py` and the precision calculations in `precision.py`. Run the inventory under standard Python 3.10+ with the native pack, Step 4a v0.6 JSONL, Step 5B v1.3 CSV and Yale v1.1 manifest in that order. It checks the input hashes or manifest-derived direct IDs and prints aggregates. The precision script uses SciPy and reads no manuscript data. Live photographic availability is a dated observation separate from the replay.

The preflight is supplied privately for this project. Automatic approval review blocked the GitHub transfer of the report, counts and inventory code because sending non-public material to that destination lacked explicit authorization. GitHub accepted only a detached object for the generic precision script, which reads no manuscript data. No branch, commit or repository file was created.

**Stopped for author review.** No BGT-1 scientific execution, activation or change to project authority.
