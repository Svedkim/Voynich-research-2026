# Senior v9.1 · Corpus candidate

**20 December 2026 · Awaiting author review. [Senior v9.0 remains active](../../../01_CANONICAL_CORPUS/CURRENT/README.md).** This candidate grants no authority to install a release or begin another study.

[Read the findings](SYNTHESIS.md) · [Follow all 26 source records](CROSSWALK.md) · [Download the complete candidate](voynich_project_compendium_v9.1_CANDIDATE.json.zip) · [Research index](../../../00_AI_NAVIGATION/RESEARCH_INDEX.md)

The same four forms appear before one fixed pair and after another. The larger map shows how close passages connect, which routes share text and how often adjacent-pair reconstructions recover comparable features. The evidence still leaves historical identity and the production process open.

## Independent review

| Read | What it checks |
| --- | --- |
| [Foundations](reviews/FOUNDATIONS.md) | Grey Mass, the Atlas denominator correction, the physical stop and identity limits |
| [Recovery](reviews/RECOVERY.md) | Known controls, 88 pairs, overlapping windows and the two meanings of a percentage |
| [Networks](reviews/NETWORKS.md) | Direct links, paths, the sensitive split and [05](../../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_05/README.md) |
| [External comparisons](reviews/EXTERNAL.md) | Valery35 and ASTRA, Bouchard, @BTTP1605 and shared witnesses |

Four parallel AI reviews addressed different scopes. They did not independently replicate the manuscript or all external computations. [Methods history](../../../SCIENTIFIC_REASSESSMENT/METHODS_HISTORY_2026-12-20/README.md) includes compact extracts. The Underlying Identity originals remain in the author's Library. The external snapshot and evidence packages stay at their pinned sources.

## What's inside

The ZIP contains one full JSON document with **683 root objects**. The candidate keeps 674 of 675 parent objects unchanged. It updates project_metadata and embeds the previous metadata for exact recovery. Eight new objects hold the scientific supplement, reconciliation, reviews, dependencies, integrity, manifest, validation and registry. The inherited scientific view, active state, original 398 questions and 56 claims retain their build-time language. Use [candidate navigation](Candidate_Navigation.json) for the supplement and the [live authority](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v2.0_2026-12-16.json) for active status.

[Reconciliation](Reconciliation.json) · [Shared evidence and seven question links](Shared_Evidence.json) · [Pinned sources](Sources.json) · [Decisions](Treatment.tsv) · [Validation](Validation.json) · [SHA-256](SHA256SUMS)

The source boundary is [179c1c9](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-179c1c944a). All 23 entries in the register section after v9.0 and the three external entries dated 20 December are included. The candidate does not count itself. Source fingerprints follow the publication check's longest matching scope rule. A fingerprint identifies the registered files and does not certify each upstream claim.

## Verify or rebuild

Use a local checkout of this folder with Python 3.9 or later. Run [verify.py](verify.py) to check the release checksums, extract consistency, registry, source coverage and the reconstructed v9.0 parent against the approved digest. Supply the approved ZIP for direct byte comparison. In a separate copy, [build.py](build.py) regenerates the candidate from the parent and the editorial inputs. Compare the uncompressed JSON digest if compression libraries differ.

```sh
python3 verify.py ../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.0.json.zip
python3 build.py ../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.0.json.zip
python3 verify.py
```

These checks cover structure and provenance. No full semantic lint, new manuscript experiment or activation was performed.
