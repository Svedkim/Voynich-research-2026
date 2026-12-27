# Voynich v8.8.50 · Scientific Recovery Batch II

**Release candidate for author review · 14 December 2026**

[Download the candidate corpus](voynich_project_compendium_v8.8.50.json.zip) · [Read the 33 answers](Reconciliation.md) · [Scientific view](Candidate_Scientific_View.json) · [Recovery register](Recovery_Register.json) · [Validation](voynich_project_compendium_v8.8.50_validation.json)

The live Senior corpus remains **v8.8.49**. Senior is paused and Junior remains independent. The author accepted the nine recovery packages for reconciliation. Approval of this release and any subsequent integrated reassessment remain separate decisions.

## What changed

The nine new procedures clarify 33 questions. They join five completed procedures covering 16 other questions. The candidate retains all 398 historical assessments, including every original verdict, and supplies dated answers for 49 rows. The 14 completed procedures include two photographic pilots whose questions remain unresolved.

**The evidence for local structure survives.** Local inventory helps identify physical context. Neighboring lines resemble one another, and the resemblance declines across paragraph boundaries. The controlled comparisons did not establish directional copying or renewal from a new paragraph’s first line. The exact-token paragraph score of 0.579029 missed the required 0.580 while retaining evidence of a same-paragraph preference.

**Some distinctions depend on what was measured.** Recorded separator classes matter. Historical units remain unknown. Terminal spelling differs from stopping probability. Before an interruption, terminal-like spelling recurs at both orders. After it, results depend on ordinal, reference population and handling of rare forms. N1 stability covers four executable views. Its other two views supplied no estimates.

**The page can be described more precisely than its function.** Recovery 2-01 completed the 29-line f76r comparison. It found no reliable discriminator of marked lines. The early star alternation survives as an observation, while independent classification and exact text linkage stopped at different gates. On f116r exact pairs persist across a layout transition. The changed external associations identify neither a source switch nor a semantic synthesis.

**The same limit applies to models.** Reconstructed coordinates may still lack independent registration. Specific conversions demonstrably lose distinctions, with no established explanation of the wider research plateau. A predictor can adapt without revealing a historical state transition. The eleven failed generators retain their implementation-specific failures. No competing historical family gains support by elimination.

## Orientation for independent investigators

1. Start with [the candidate entry point](START_HERE_CANDIDATE.json) and the [16 current-view entries](Candidate_Scientific_View.json). CV-14 separates interruption populations, CV-15 covers marker reliability and CV-16 covers f116r. Read each result together with its treatment.
2. In the [full question register](Question_Register.json), look up a row under `records`. Read `current_recovery` and `current_reading` first. The original audit measurement, stop, answer and verdict record what was known at that time. For r7 the commissioned work omitted in MRT-1 was completed in Batch I. Its hidden-form neighbor prediction in r11 was a separate task.
3. Follow `scope_notes` into `dependency_review.notes`. The dated `post_recovery.current_treatment` governs reuse. [Batch II changes](Question_Recovery_Updates.json) group the 33 answers and 23 note updates. [Source mappings](Recovery_Batch_II.json) pin each accepted Git tree, report, disposition and source manifest. The [first batch](../v8.8.49/Recovery_Batch_I.json) and the original dependency graph remain intact. Shared targets, readings, simulations and copied files carry no additional independent weight.
4. Consult [graphical research](../../../GRAPHICAL_RESEARCH/README.md), [EVA studies](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/README.md), [photographs](../../../GRAPHICAL_RESEARCH/07_PHOTOGRAPHIC_SOURCES/README.md) and the [evidence annex](../../../GRAPHICAL_RESEARCH_EVIDENCE/README.md). The [consolidation receipt](../../../GRAPHICAL_MIGRATION/CONSOLIDATION_RECEIPT.json) records 184 imported files and 39 duplicate references. Earlier separate-repository directions describe provenance. Original decisions and access restrictions stand. Use [source locations](../../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md) for native evidence under `/Voynich Manuscript/` and the Stage 3, 3B and 4 archives under `/Voynich-Graphical-Research/`.
5. Review the [remaining questions](Recovery_Register.json) without taking the original within-class numbers as a new prioritization. The historical-equivalence, language and notation questions remain open. No new scientific work is scheduled.

## Recovery status

| Routes | Position at this release |
|---|---|
| 1-01 through 1-11 | All eleven existing-evidence procedures complete at their stated scope. |
| 2-01 | Omitted comparison completed. Last mark on row 28 or 29 reverses the width contrast. |
| 3-01 | Pilot complete. Local graphical contact observed, both criteria unmet. |
| 3-02 | Pilot complete. Two disjoint matched pairs on two sheets against eight pairs on four required. Other endpoints untested. |
| 3-03 to 3-05 | Unstarted. Marker, figure and vessel linkage • Visual components and local text • Corrections and stroke order |
| 3-06 to 3-08 | Unstarted. Historical equivalence • Local reuse and transfer • Historical processes and human usability |
| 3-09 to 3-11 | Unstarted. Alignment, tracing and reading order • Known-answer measurement validation • Historical sources and practices |
| 4A, 4B, H | Subsequent answer, infeasible comparisons and excluded conditional routes retained. |

## Release integrity

The [pinned parent](../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.49.json) contains 657 roots. All 656 inherited roots outside project metadata are value-identical. The candidate advances the metadata and adds eight versioned roots, for 665 total. All 97 dependency nodes and 134 edges remain unchanged. The independent scientific check covered the reconciliation, including scope and wording. No new scientific analysis or full semantic audit was performed.

The 43,594,351-byte JSON is inside a single-file ZIP because the publication connector limits requests to 16 MiB. Its [SHA-256](voynich_project_compendium_v8.8.50.json.sha256) and the JSON Git blob ID in the entry point refer to the **uncompressed** corpus. [Package checksums](SHA256SUMS.txt) include the archive. The archive was checked against the original JSON and a separate clean build produced identical corpus and extract bytes.

From this folder in a repository checkout, these optional checks verify the published files and reproduce the candidate without touching live data.

```sh
sha256sum -c SHA256SUMS.txt
python3 package_corpus.py
python3 build_v8850.py --parent ../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.49.json --out rebuilt
(cd rebuilt && sha256sum -c voynich_project_compendium_v8.8.50.json.sha256)
```

The builder uses the Python standard library with assertions enabled. The JSON digest is the stable release identity across ZIP compressors. Release-time validation is scoped to source identity, preservation, links, mappings and lifecycle. This directory does not install the candidate.
