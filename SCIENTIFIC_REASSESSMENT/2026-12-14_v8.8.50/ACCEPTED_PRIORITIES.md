# Accepted scientific priorities — 14 December 2026

The author accepts the [independent integrated scientific reassessment](README.md) of active Senior v8.8.50 and requests that its three priorities be recorded and Priority 1's material and feasibility assessed. The report is preserved at commit `aa42ccedcc464e139cdebd26ba9517e2a1188cba`. Acceptance of the assessment is not promotion of its tentative historical reconstructions.

## Ranked programme

1. **Paragraph interiors — does a change survive the opening line?** Compare exact-form sharing within and across adjacent paragraphs at the same three-row separation, excluding the old final and new initial rows from scoring. Related route 3-07. Status: completed at calibration; stopped before manuscript scoring. Scientific question unresolved. [Published closeout](../PRIORITY_1_PARAGRAPH_INTERIORS/README.md).
2. **Physical writing space — where could writing have resumed?** Independently register available space beyond a specified outline before seeing far-side writing. Include empty opportunities and use a fixed-width entrance band. Completed at feasibility; no eligible pilot onset and no width-effect estimate. [Published closeout](../PRIORITY_2_PHYSICAL_RESUMPTION/README.md).
3. **Marker usability — do the marks help you find your place?** Randomized row-retrieval task comparing original, erased, uniform and displaced markers. Requires clean stimuli and independent participants. A modern usability benefit would not prove historical intent. Not started.

Historical equivalence and independently anchored historical sources retain high interpretive value. This order comes from the accepted reassessment; it does not resolve those other questions or authorize reopening their closed designs.

## Priority 1 — available material

Project-mounted files were read directly; corresponding Dropbox paths and sizes were confirmed. The existing Step 4A records contain 3,986 retained loci, 32,052 tokens, 707 processed paragraphs and 50 mapped bifolios. The native ZL source is needed because compacted derived line indices need not represent consecutive actual rows.

| Material | Availability |
|---|---|
| Step 4A v0.6 JSONL | 3,177,722 bytes; local SHA-256 `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| Native transcription pack v1 | 1,838,689 bytes; local SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |
| Native readings | Extracted ZL3b-n, RF1b-er, IT2a-n and GC2a-n each matched their embedded source SHA-256 (after removal of packaging separator newlines only) |
| Physical metadata | Step 4A includes page, physical bifolio, Currier, hand, illustration and line-role fields |
| Yale high-resolution photographs | All 13 canonical ZIP parts present by Dropbox directory listing; image bytes and candidate divisions not newly verified |
| Prior studies | OPEN03 in Recovery 1-04, GM1/MU1 and Step 4C in Recovery 1-06; prior decisions stand |

Dropbox paths relative to `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/`: `TOKEN_AND_LINE_TABLES/voynich_step4a_line_records_v0.6.jsonl`, `TRANSLITERATIONS/voynich_transliteration_corpus_pack_v1.txt`, `YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. The transcription pack is also preserved in `GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/`. Original reports: [OPEN03](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-04_Threshold_Misses/locality.md), [GM1 and MU1](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/mu_gm.md).

## Metadata-only feasibility screen

A preliminary scan on the project-mounted data counted 740 explicitly opened and closed native ZL P paragraphs, forming 533 neighboring paragraph pairs within logical pages. Ten right-hand Pt titles were counted as part of their preceding rows (IVTFF §6.4). The ten-row span is old rows n−4 through n and new rows 1 through 5, including the two unscored boundary rows. Paragraph markers are editorial (IVTFF §6.9), not independently validated historical units.

| Cumulative provisional screen | Boundaries | Logical pages | Mapped physical bifolios |
|---|---:|---:|---:|
| Both paragraphs have ≥6 actual rows | 78 | 57 | 29 |
| Consecutive ten-row native span, no skipped loci | 74 | 55 | 28 |
| All ten rows P0 | 63 | 48 | 28 |
| All ten retained in Step 4A; no recorded drawing interruptions or attached titles | 44 | 30 | 18 |
| Illustrative length screen: four scored rows each ≥5 tokens; max−min ≤2 | 21 | 17 | 11 |

The first two counts each include one pair without mapped page/bifolio metadata. The later screens require suitable mapped P0 records. The 44 candidates contain 11 Currier A and 33 B boundaries. Only three (f79r, f80r, f88v) have exactly six rows in both paragraphs, on two sheets M-5 and O-2. All four scored addresses occur in each of RF1b-er, IT2a-n and GC2a-n for all 44 candidates. IT and GC mark the corresponding new initial row as a paragraph start in all 44; RF requires the mapped paragraph roster. Neither alternate-reading availability nor matching paragraph tags validates the physical divisions independently. The illustrative length screen is not a frozen eligibility rule.

No similarity, exact pair-sharing, effect size, significance, or outcome-dependent selection was computed. These counts are not a validated analysis sample or a demonstration of sufficient sensitivity.

## Historical recommendation before Priority 1 execution

Astra should undertake a bounded design and feasibility check of Priority 1, then execute only upon separate authorization and if the fixed design is scientifically adequate. The key issue is line role in longer paragraphs, not missing text. At exactly six rows on both sides the symmetric comparison matches second/penultimate roles, but only two physical sheets support that subset. Verify actual consecutiveness and paragraph divisions without using target spellings to select them. Fix interior-token, role/length and ambiguity policies and calibration before scores. Check known-answer edge-only versus sustained-change examples. If the available material cannot support the distinction, retain the limitation and stop rather than tune distance or inclusion rules after reveal.

Keep the report, live corpus, imported graphical subtree, and all historical decisions intact. Senior remains paused except for this authorized non-scoring feasibility assessment; Junior remains independent. No new scientific experiment has started. The Bystroushaak ZIP is present in Dropbox but remains a separate, unverified acquisition.

## Priority 1 closeout — 14 December 2026

The author reports completion and publication. [Report](../PRIORITY_1_PARAGRAPH_INTERIORS/README.md) · [Frozen design](../PRIORITY_1_PARAGRAPH_INTERIORS/DESIGN.md) · [Decision](../PRIORITY_1_PARAGRAPH_INTERIORS/decision.json). Publication commit `8260939bbcb3e336d1b47b2983ed61b37143b227`. The preceding preparation and recommendation are retained as dated history.

**STOP_BEFORE_TARGET_SCORING.** Of the 44 provisional candidates, only two boundaries on two physical bifolios met the frozen role, paragraph-agreement and length requirements. Synthetic calibration detected the planted 0.005 difference in 0.20% of trials and excluded that magnitude under the boundary-only null in 0.13%, both against 80% required. The two specificity conditions passed. On longer paragraphs, repeated second/penultimate-row roles can reproduce the same three-pair score distribution as a sustained repertoire difference. No actual manuscript similarity, estimate or significance test was computed. The underlying paragraph question remains open and prior scientific verdicts stand.

Priority 2 is the next recommended investigation, subject to separate author authorization. Priority 3 remains unstarted. No scientific promotion, automatic successor or corpus modification. Senior remains paused and Junior independent.

## Priority 2 closeout — 14 December 2026

The author reports completion and publication. [Report](../PRIORITY_2_PHYSICAL_RESUMPTION/README.md) · [Design](../PRIORITY_2_PHYSICAL_RESUMPTION/Design.md) · [Comparison record](../PRIORITY_2_PHYSICAL_RESUMPTION/comparisons.csv). Publication commit `3a31031ed054f0ed9c3f72023f3947605de08f71`. **STOPPED_AT_FEASIBILITY.** A bounded detector screen nominated 195 stripes on 30 sides of eight physical bifolios; 51 possible stalk crossings and 28 detailed masked sites followed. The two readers agreed on a clear approaching row at one site and reliable corridor geometry at three others, with no intersection. Zero pilot sites qualified for onset reading. Known-example geometry admission passed 2/8 against at least 6/8 required. One reference entrance (K5) was incorrectly registered, invalidating that detection check. All pilot occupancy and prediction outcomes are unobserved. No width model, practical Brier-loss contrast, run-length or form result exists. The question remains unresolved. Preserve the actual observer records and original Recovery 3-02 findings; do not count exclusions as empty entrances.

Priority 3 remains unstarted. The author has expressed concern about proximity to a scientific lead, and the assistant recommends reviewing its historical payoff and considering a targeted historical-anchor investigation before authorizing another study. This recommendation is not a change to the accepted priority order or authorization to execute. No new corpus, scientific promotion, automatic successor or alteration of historical decisions. Senior remains paused and Junior independent.

## Open reconnaissance accepted — 14 December 2026

The author accepts the [first exploratory report](../OPEN_SCIENTIFIC_RECONNAISSANCE/README.md), publication commit `c7bc1b2177733fec03f12acc896bbca71da5295d`, and authorizes [continued reconnaissance](../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION.md). Focus on the zodiac angular correspondences and immediate repeated sequences with changed spacing, retaining freedom to follow better clues. The raised-mark lead is secondary. The first-round observations are accepted as exploratory evidence, not promoted historical conclusions. Priority 3 is deferred. No corpus revision, reopened stopped design or use of reserved evidence is authorized. Senior remains paused for its previous programme; Junior remains independent.
