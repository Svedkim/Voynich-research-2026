# Senior v9.3 · Recurring passages and shared evidence

**Release candidate · 21 December 2026 · Awaiting author approval.** [Senior v9.2](../../../01_CANONICAL_CORPUS/CURRENT/README.md) remains active under [authority v2.2](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v2.2_2026-12-20.json). Junior remains independent.

[Scientific synthesis](SYNTHESIS.md) · [Offline reader](Voynich_Index_v9.3_CANDIDATE.html) · [Activation review](reviews/Activation.md) · [Candidate ZIP](voynich_project_compendium_v9.3_CANDIDATE.json.zip) · [Checksums](SHA256SUMS)

## What has changed

Physical separation varies within recurring writing. Context and position constrain some local contrasts. Earlier discoveries often use the same manuscript material, and conditional reconstruction depends on identifying comparison locations. Independent passage retrieval remains **INCONCLUSIVE**. Nothing here establishes meaning, historical equivalence or a universal grouping rule.

The scientific source revision is [d0c63c67](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-d0c63c6713). All eleven investigations after v9.2 are represented. [Study records and findings](Reconciliation.json) · [Pinned source objects and archive parts](Sources.json) · [Earlier reading sequence](History.json)

| Read or inspect | Contents |
| --- | --- |
| [Reassessment](science/Reassessment.md) and [challenge review](critique/Challenges.md) | Eleven investigations, [recount code](science/recount.py), [results](science/recount.json), alternative interpretations and limitations |
| [Question and claim crosswalk](reconcile/README.md) | 398 questions, 56 claim treatments and 17 linked findings. See the [machine file](reconcile/Crosswalk.json) for each reason and source. |
| [Unified register](Shared_Evidence.json) and [address guide](evidence/README.md) | 58,615 source records across 30 selected tables. Trace by [line](evidence/Lines.json), [source series](evidence/Shared_Evidence.json), record, group or shared edge. |
| [Photographic and negative evidence](photoneg/Photographic_and_Negative.md) | [1,572 photographic records](photoneg/Photographic_Observations.csv) across 57 Yale scans and [17 limiting results](photoneg/Negative_Results.csv) covering all eleven investigations. |
| [Scientific review](reviews/Scientific.md) and [technical review](reviews/Technical.md) | Independent challenges to the assembled candidate and residual qualifications |
| [Navigation](Candidate_Navigation.json), [combined scientific view](Scientific_View_v9.3_CANDIDATE.json) and [validation](Validation.json) | Proposal, reading order, inherited objects and the reversible parent check |

Download the reader and open it locally with JavaScript enabled. Try the manuscript lookup for `IPR-901`, the query `f108v.52:3`, claim `T06`, or photographic observations on `f75v.44`. The reader embeds the records and measurements. Original photographs remain at their existing source locations. The linked evidence ZIPs are separate from the corpus.

## Candidate boundaries

The ZIP contains a single UTF-8 compendium. It preserves 692 inherited objects unchanged, updates project metadata and adds 11 roots. The full location-level CSV files remain external companions, bound by their SHA-256 digests. Keep the package together. Historical study reports describe the state when written. The v9.0 and later approved syntheses are read in order with the proposed supplement. The crosswalk and the latest review determine the scope of the proposal.

Study 17, further reconstruction, the successive-line proposal, the separate olchedy census, the wider spacing design, Option A, Experiment 01 and the 25,140-pair design remain held. Physical Boundary remains closed. No change to transcription, active authority or study authorization follows from this publication.

## Verify in a working copy

Use Python 3.10 or later with assertions enabled. From this folder run the following. For the rebuild use a clean copy of the package and retain the original for comparison. The build accepts either the original approved v9.2 ZIP or its exact JSON member. ZIP compression can vary between environments. Verify the JSON digest independently and preserve the original reviewed ZIP.

```sh
sha256sum -c --quiet SHA256SUMS
python3 -B verify.py
python3 -B reviews/Technical.py .
python3 -B reconcile/audit.py
python3 -B evidence/build.py
python3 -B photoneg/build.py
python3 -B build.py ../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.2.json.zip
python3 -B reader.py
python3 -B verify.py
```

The [IPR-1 archive](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_IPR_1/README.md) underlies the retrieval checks. The study-level source routes and the archive location of each observation may differ. In particular, the prior-count audit used by F13 is stored in IPR-1. The [research index](../../../00_AI_NAVIGATION/RESEARCH_INDEX.md) and [machine register](../../../00_AI_NAVIGATION/RESEARCH_REGISTER.json) lead to all original releases.
