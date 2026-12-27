# Senior v9.2 · candidate for review

**20 December 2026 · [Senior v9.1 remains active](../../../01_CANONICAL_CORPUS/CURRENT/README.md).** No installation or authority change. The character search across presumed boundaries, dedicated Quire M investigation and Option A remain on hold. Experiment 01 and the 25,140-pair design remain held. Physical Boundary stays closed. Junior remains independent.

Start with the [scientific synthesis](SYNTHESIS.md) and [eight-study crosswalk](CROSSWALK.md). They cover Passage Networks 06 through 11, Exact Midpoints, and T-6 and physical bifolios. The return-window note records the observation followed up in 09. The frozen v9.1 archive predates the release of 37/57/43 for Study 06. The [activation receipt](../../../01_CANONICAL_CORPUS/VALIDATIONS_AND_MERGES/VOYNICH_v9.1_ACTIVATION_RECEIPT_2026-12-20.json) explains its original candidate labels.

## How to inspect the evidence

- [Shared evidence](Shared_Evidence.json) follows selected comparisons across investigations and connects them to 11 historical questions. It also identifies six sets of byte-identical inputs. The dependency examples are selective.
- [Reading register](Reading_Register.json) contains every main within-line link compared in 11, by catalogue ID. For the M-5 comparison inspect keys 15886, 15887 and 15888 under `links`. Check each version’s costs and starts under `aligned`.
- [Physical bifolios](Physical_Bifolios.json) contains 50 sheet profiles and selected original comparison tables. Under `tables`, find ID 15888 in `across/direct_cases.csv`. It is the maximal match in that alignment. The shorter links are nested. The sheet inventory includes permitted line turns.
- Four AI reviewers worked separately on [networks](reviews/Networks.md), [readings](reviews/Readings.md), [sheet assignments](reviews/Sheets.md) and [shared observations](reviews/Independence.md). They reviewed published evidence. No new manuscript experiment or independent replication was conducted.

## Corpus and navigation

[Full candidate ZIP](voynich_project_compendium_v9.2_CANDIDATE.json.zip) · [Machine navigation](Candidate_Navigation.json) · [Reconciliation](Reconciliation.json) · [Source inventory](Sources.json) · [Validation](Validation.json) · [Checksums](SHA256SUMS)

The complete JSON contains 693 top-level records. Ten are new. Only project metadata changes among the 683 inherited records. The original metadata is embedded for exact reconstruction. Read the v9.0 scientific baseline with the v9.1 supplement and then this candidate supplement. No changes were made to the 398 historical questions or the 56 reconnaissance claims. This package carries no scientific vote or authorization to start work.

## Verification

With Python 3 in a clean copy of this directory, run `python verify.py`. To compare directly with the installed parent, run `python verify.py ../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.1.json.zip` from this directory in a checkout. Use the same parent argument with [build.py](build.py) to rebuild in a separate copy. The build regenerates the checksum list. Preserve the published list before rebuilding. ZIP bytes may depend on the compression library. Compare the uncompressed digest in Validation.json.

[extract.py](extract.py) reads the eight archives from the repository root supplied as its argument and prints the tables used in [Extract.json](Extract.json). It joins the two parts of 10 in memory. Use the pinned source revision in Sources.json or the unchanged study directories. Compare the parsed JSON with Extract.json. The verifier checks these tables against the embedded registers, checks the [treatments](Treatment.tsv), validates the archive and reconstructs the parent. It performs targeted integrity checks, without an activation review or a full historical semantic audit.

[Research index](../../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Research register](../../../00_AI_NAVIGATION/RESEARCH_REGISTER.json) · [Verifier](verify.py)
