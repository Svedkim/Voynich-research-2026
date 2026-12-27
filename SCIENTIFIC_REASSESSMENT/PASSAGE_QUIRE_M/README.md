# Quire M · Do paired leaves share more passages?

**21 December 2026 · Dedicated investigation complete under approved design v0.2. Work paused.** This structural study follows [T-6 and physical bifolios](../PASSAGE_T6_BIFOLIOS/README.md). It is registered for review alongside [active Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md). The Quire M hold in the 20 December activation record describes the situation before this separate authorization. The character-sequence search across presumed group boundaries and Option A remain on hold. Physical Boundary stays closed.

[Illustrated decision report](Voynich_Quire_M.pdf) · [Offline explorer](Voynich_Quire_M_Explorer.html) · [Evidence, approved design and replay](Voynich_Quire_M_Evidence.zip) · [SHA-256 checksums](SHA256SUMS)

## Decision

The recorded leaf pairs share more passages than most alternative pairings. **The available controls cannot separate sheet membership from text volume, vocabulary and folio separation.** No sheet had two adequate alternatives in every line comparison. The approved interpretation required at least three fully covered sheets.

We reproduced the 68 earlier direct links, including 18 involving a line turn. The new primary count starts again within lines, requires agreement at corresponding positions across joined ZL, split ZL, IT and RF, and maximizes the number of matches without group reuse. It gives 28 matches across the five recorded pairs, distributed 9, 6, 8, 1 and 4 from M-1 to M-5. These analyses share the same [Study 08](../PASSAGE_NETWORKS_08/README.md) evidence.

| Within-line rule | Disjoint matches | Mean rate | Opposite-half median | Reach mean out of 120 | Reach mean out of 945 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primary, four readings | 28 | 40.03 | 29.65 | 11 | 22 |
| Below the edit budget in every reading | 14 | 19.92 | 12.18 | 2 | 2 |

The rate is the equal-weight mean of leaf-pair counts per million eligible four-group start pairs. Each reference includes the recorded assignment. The 120 pair opposite halves and are a subset of the 945. The primary advantage survives removing each sheet separately, excluding facing-page opportunities and allowing unresolved links without known failures only for alternative pairs. M-3 exceeds all four peers at the same separation. M-1 has no peer at its separation.

## Secondary observation · The only higher pairing keeps M-1 through M-3

Under the planned stricter rule, every reading must use fewer total edits than the number of groups. All five sheets contribute, with 3, 4, 4, 1 and 2 disjoint matches. Of all 945 arrangements, only one scores higher. It retains f75 with f84, f76 with f83 and f77 with f82. It replaces f78 with f81 and f79 with f80 by **f78 with f80 and f79 with f81**. Both arrangements have 14 matches. The difference between 19.9553 and 19.9201 comes from the denominators.

The stricter comparison was one of several related checks in a previously selected quire. Its rank is descriptive. It cannot establish original binding, production order or a manuscript-wide association. See `main/assignments.csv` in the evidence ZIP, with mode `strict`, drop `0`, reference `any` and at_least `1`.

## Photographs and limits

Three readers using the same model independently examined 18 masked details from eight verified Yale MS 408 TIFFs. Their preferred readings would break a five-group match on M-2 and allow a conditional six-group span on M-3. That span uses the full edit budget and extends an existing four-group match. All 64 combinations of the six disputed choices retain the five primary counts. The strict rate is reached by two of 120 and by two to four of 945 across those combinations.

Only two of twenty line comparisons had enough matched alternatives, both on M-3. A space on the comparison leaf f75r can reverse one of those differences. The images support local sensitivity checks only. The archive preserves earlier [Study 10](../PASSAGE_NETWORKS_10/README.md) and [Study 11](../PASSAGE_NETWORKS_11/README.md) distinctions and leaves the transcription unchanged. Sheet labels follow project metadata. The binding was not physically inspected.

## Inspect and reproduce

Download the three assets and SHA256SUMS together. Open the HTML locally with JavaScript enabled. The explorer starts at M-3. Try IDs 11512, 14371 and 9365. Its controls and lookups passed simulated document tests. Live browser layout was unverified.

The ZIP includes the original approved design, source extracts, all leaf-pair and assignment tables, full reading decisions, controls, source checksums, original-pixel crops, contexts and replay code. Full TIFFs remain in the project image collection. The numerical replay uses Python 3.10 or later, Bash and sha256sum. Node.js is optional for checking the explorer.

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Quire_M_Evidence.zip extracted
cd extracted/Quire_M
sha256sum --quiet -c SHA256SUMS
bash replay.sh
node check_explorer.js
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json) · [Source revision](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-b1eb643c3c)
