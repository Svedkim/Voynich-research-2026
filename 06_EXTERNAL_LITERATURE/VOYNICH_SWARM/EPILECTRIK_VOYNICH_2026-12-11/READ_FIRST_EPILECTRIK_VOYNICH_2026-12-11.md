# READ FIRST — epilectrik/voynich

Acquisition review: 2026-12-11. EXTERNAL REFERENCE ONLY — NOT MERGED — NOT INDEPENDENTLY REPLICATED. Senior v8.8.47 remains paused; Junior independent. No change to authority or authorization for experiments.

Destination: `/Voynich Manuscript/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/EPILECTRIK_VOYNICH_2026-12-11/`.

## Frozen acquisition

- Repository: https://github.com/epilectrik/voynich
- Commit: `173cdfdab3671bc44874e5c8428cde7201640d5b` — latest listed GitHub commit verified on 2026-12-11, committed 2026-12-08 05:08:43 UTC. Changelog v7.49 dated 2026-12-07. [Commit](https://github.com/epilectrik/voynich/commit/173cdfdab3671bc44874e5c8428cde7201640d5b)
- [Download original ZIP](https://github.com/epilectrik/voynich/archive/173cdfdab3671bc44874e5c8428cde7201640d5b.zip). Preserve original name and extracted working directory. Keep this READ FIRST beside both. This review did not download or hash the archive or write to Dropbox. Verify archive and extracted contents after manual acquisition; do not run unreviewed code.
- Distinct from sunkencity999, Ayan Bandyopadhyay and TheVoynich.org; AI assistance documented, but actual multi-agent deployment has not been independently verified.

## First reading path

All links below point to the frozen commit. Git blob SHA identifiers are not SHA-256 checksums. Sources inspected through GitHub connector; some reads were bounded to initial lines.

1. [WHAT_WE_CLAIM.md](https://github.com/epilectrik/voynich/blob/173cdfdab3671bc44874e5c8428cde7201640d5b/WHAT_WE_CLAIM.md) — current stated claims and exclusions, open hypotheses, no translation. Blob `9b2feb53f3fe3d12bdbd4d94b0622835d05896e5`.
2. [CHANGELOG.md](https://github.com/epilectrik/voynich/blob/173cdfdab3671bc44874e5c8428cde7201640d5b/context/SYSTEM/CHANGELOG.md) — v7.49 correction trail, controlling recent changes. Blob `f90db28342d2ec0c1b58583ab161b348cfbbc5cd`.
3. [STRATEGIC_REVIEW_2026-09-27.md](https://github.com/epilectrik/voynich/blob/173cdfdab3671bc44874e5c8428cde7201640d5b/context/SYSTEM/STRATEGIC_REVIEW_2026-09-27.md) — foundational reassessment, corrected source readings, rival controls. Blob `b67614ef8b95f2c840aff2bef390ae0a3eb53255`.
4. [CONSTRAINT_TABLE.txt](https://github.com/epilectrik/voynich/blob/173cdfdab3671bc44874e5c8428cde7201640d5b/context/CONSTRAINT_TABLE.txt) — their designated authority for live rows and tiers; full table not independently inspected in this scout.
5. [CLAIMS INDEX](https://github.com/epilectrik/voynich/blob/173cdfdab3671bc44874e5c8428cde7201640d5b/context/CLAIMS/INDEX.md) — historical provenance, supersessions and demotions. Blob `fb37f1734df996d180509567823cb1a68adc6952`.
6. [README](https://github.com/epilectrik/voynich/blob/173cdfdab3671bc44874e5c8428cde7201640d5b/README.md) — overview. Its status table is stale (770 phases / 1,894 live rows), use commit/changelog for current totals.
7. `phases/` — consult the actual directory names and phase-specific preregistration/results. The guessed path `phases/PHASE_807/INDEX.md` returned 404; do not assume phase folders are uniformly named. Begin with phases 752, 757–763, 797–807.

## Scientific triage (source-reported only)

Primary dataset: H track of EVA interlinear, 23,243 Currier B tokens on 83 folios; ZL 3b and other tracks used as checks. Transcriptions share reading lineage; not independent ink observations. Counts and parser decisions differ from Senior. Match estimands before comparing.

| Priority | Record | Reported result and qualification |
|---|---|---|
| High | C2101–C2103 | Consecutive lines avoid same initial glyph. Added to human-approved headline 2026-12-07. Compare our existing line-boundary suppression and local repertoires; first-glyph avoidance is a specific estimand, not automatically novel. |
| High | PHASE_752/759 | Bifolium vocabulary affinity beyond distance/length, facing-page affinity absent; Aberdeen Bestiary reportedly shows opposite pattern. H-track p=.0007 herbal pure-A, .013 Q13, .017 Q20. Their own registration rule not met (requires at least two strata below .01 and second track). LEAD ONLY. Compare our physical-sheet work, control hand, section, quire, sequence and physical adjacency. |
| High | C1212/C1563 PHASE_761 | Final-to-initial glyph MI excess .228 bits H, .243 ZL, .215 definite spaces; uncertain separators inflate pooled value. Compare with Senior Step 4 and Swarm W2; distinct null/units. |
| High | C2082 PHASE_763 | Last two glyphs of word predict next class beyond last-to-first glyph coupling; k-specific routing fails controls. Check target-class construction and leakage before replication. |
| High | C2080 PHASE_757 | Naibbe as published excluded on 64 declared variants, 1000 ciphertexts per variant. Compare discriminators and matched controls; does not exclude every verbose cipher or modification. |
| Medium-high | C2112 PHASE_799 | Terminal-suffix and qo share trend downward within B paragraphs beyond line length, both nulls p=.0001; interior marginal, qo attribution unresolved, parser-dependent. No semantic inference. |
| Medium-high | C2113 PHASE_807 | C932 effect carried by first folio line on registered parser, residual parser-dependent; C933 MIDDLE effect remains in body lines on both parsers; PREFIX unresolved. Compare against page/line state studies. |
| Medium | C549/C1002, PHASE_757/760 | Adjacent prefix alternation and ending persistence, repetition consistent with line composition, held-out previous-word information .040 bits/token after boundary term. Compare matched nulls and word-unit choices; no inference that all order is absent. |
| Medium | C2031/C1967 PHASE_755/758 | Period-2 e-depth alternation length-confounded across sections, channel gradient reported across tracks. Distinguish glyph units from EVA letter encoding. |
| Reference | C2077 | Tested Timm–Schinner implementation excluded; do not generalize to all copying mechanisms. |

## Corrections essential to preserve

- v7.49 commit reports 1,911 live records: T0 0, T1 38, T2 1695, T3 174, T4 4; 807 phases. These are registry counts, not independent discoveries. Tier 0 is now a human-approved summary with basis at Tier 2, no live Tier-0 row. The 49-class clause and folio-vocabulary clause were removed from headline. The 49 classes are hand-feature Ward clusters of the 480 most frequent types, 69.5% of tokens; one rerun had a silent constant fallback. Coverage is not evidence of a recovered grammar.
- PHASE_797/798: 225 flag-selected records audited, 91 affected and 4 possibly affected in changelog; commit describes flags on 92 rows. Different counts must be reconciled against native audit, not silently equated. Numeric line order rerun of 28 rows; C963 and C1400 demoted. Do not ingest historical claims without flags and supersessions.
- September review found many highly cited claims had not faced modern nulls, transliteration-unit artifacts (EVA bench ligatures/minim strings), wrong nulls and source drift. Earlier closed-loop control program and kernel-centric reading lost support, not logically disproved. Procedural notation is Tier 3 hypothesis; no operational meanings recovered.
- C2081: token zero-bigram suppression reduced under joint line-composition/position/edge null; class hazard taxonomy withdrawn. Do not import older safety-layer claims.
- Pseudo-Lullian Testamentum chapter matching failed source-specific controls; an OCR splice falsely converted alternative four/nine counts into sequential operations. f75r four-token repeat correspondence is post hoc, not a demonstrated translation. Keep source identity, genre controls and multiplicity.
- Their one-token-per-word and syllabary exclusions depend on their tested assumptions and controls; no universal exclusion of natural language or encodings.

## Our disposition

Preserve full archive first. Most promising comparison leads are bifolium-vs-facing-page contrast, explicit line-start avoidance, controlled next-class prediction and Naibbe benchmark. Compare to Senior and previously acquired Swarm before commissioning any replication. Novelty not established by this limited scout. No independent rerun or corpus merge. Archive local original ZIP, extracted copy, this guide. Use actual registry tiers and correction trail rather than older overview claims. Do not equate their tiers with ours.

