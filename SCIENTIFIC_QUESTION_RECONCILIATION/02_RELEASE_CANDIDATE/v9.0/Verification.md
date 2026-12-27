# v9.0 · Verification and reconstruction

[Review guide](README.md) · [Candidate navigation](Candidate_Navigation.json) · [Package checksums](SHA256SUMS) · [Source identities](Sources.json)

## Candidate identity

| Property | Value |
|---|---|
| JSON after extraction | `voynich_project_compendium_v9.0.json` |
| Bytes | 45,324,354 |
| Top-level objects | 675 |
| JSON SHA-256 | `8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979` |
| Git blob of the extracted JSON | `1d863e2c905ddef4597d37a2ac58e473808fab3b` |
| Parent | v8.8.50, 43,594,351 bytes and 665 objects |
| Source revision | [c01a214](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-c01a214ae0) |
| Research through 10 | [da36ea1](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-da36ea1733) |

The archive contains the single compendium. It is complete without the parent. The extracted JSON has its own [checksum](voynich_project_compendium_v9.0.json.sha256). The package manifest covers the ZIP, reader, build tools, documentation and extracts. It excludes itself.

## Checks performed

- Reconstructed v8.8.50 from the canonical GitHub object. Verified its size, SHA-256 and Git identity against the detached authority. The 24 build inputs have recorded identities. The review tables link to 88 distinct files. Their Git identities were checked at the research revision, including two omitted from the review's 400-file source manifest. Seven additional files from the original claim register were checked separately. These checks concern identity and coverage.
- Compared all inherited roots. Only project metadata changed among the original 665. Its 106 merge entries survive, followed by one dated entry. The ten additional roots cover reconnaissance, separate independent assessment, task-specific questions, question navigation, scientific view, research state, integrity, release manifest, validation and registry.
- Preserved 398 prior question records except for additive topical links. All 49 prior dated answers, 28 recovery routes, the 97-node and 134-edge dependency graph, and graphical navigation remain intact. The added evidence links are an overlay. No propagation by mere association.
- Checked coverage of 56 current reviews, six comparisons and all 16 earlier scientific topics. Compared the offline reader's data to the candidate. Tested navigation and search in a simulated document environment. Visual rendering in a full browser was not checked.
- Rebuilt from the recorded repository paths and compared all generated outputs byte for byte. Reviewed the archive and navigation separately. The checks are scoped to identity, preservation, consistency and routing. There was no full historical semantic-linter run or fresh scientific replication. The original assessments and review checks are attributable to their authors.

## Reproduce

Use the downloaded release folder with Python 3.10 or later. The scripts use the standard library. From the release folder in a checkout containing the pinned source bytes, run the following commands. The optional argument to verify.py compares the preserved roots to the parent. With the candidate folder alone, run it without arguments.

```sh
python verify.py ../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.50.json
python build.py ../../.. /tmp/voynich-v9-review
(cd /tmp/voynich-v9-review && sha256sum -c voynich_project_compendium_v9.0.json.sha256)
```

[build.py](build.py) verifies input bytes and uses the curated [editorial readings](Editorial.json) to reconstruct the JSON and machine-readable companions. It writes to a separate directory. The HTML and prose are review aids distributed with the candidate. ZIP compression can vary with the compression library, so use the uncompressed JSON hash to compare independent builds. The candidate does not change the live authority files.
