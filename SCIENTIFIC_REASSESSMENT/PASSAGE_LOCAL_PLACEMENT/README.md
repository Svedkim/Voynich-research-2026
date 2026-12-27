# Local placement and coordinated variation

**21 December 2026 · Complete for review.** A separate investigation following [The Missing Fourth](../PASSAGE_MISSING_FOURTH/README.md), [f108](../PASSAGE_F108/README.md) and [Study 16 · The M-1 Passage](../PASSAGE_NETWORKS_16/README.md). [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md) and all readings remain unchanged. [The M-1–f108 connection](../PASSAGE_M1_F108/README.md) is complete for review. [IPR-1](../PASSAGE_IPR_1/README.md) is complete and inconclusive. Study 17 remains on hold for discussion.

[Illustrated report](Voynich_Local_Placement_and_Coordinated_Variation.pdf) · [Offline placement atlas](Voynich_Placement_Atlas.html) · [Decision](Voynich_Local_Placement_Decision.md) · [Evidence ZIP](Voynich_Local_Placement_Evidence.zip) · [SHA-256 checksums](SHA256SUMS)

Open the downloaded atlas in a browser with JavaScript enabled. All four files retain their original bytes, including the decision's pre-publication status. This entry records their subsequent publication.

## Findings and limits

- Among same-face, same-hand comparisons, an initial `d` favours line starts (1,051/1,088) and final `m` over `r` favours endings (340/347). Removing reuse leaves 270/292 and 134/140. A `d` immediately before final `y` behaves differently.
- On 16 reserved sheets the primary masked prediction model improved on only eight. A later exploratory test of visible immediate endings improved on 14 after controlling for wider rates. Preserving line totals explains much of the observed agreement. These sheets had already appeared in earlier surveys.
- Among 172 changed triples matching after removal of `d`, only 17 retain its count. In a broader search 66 of 805 pairs with two insertions or deletions preserve the character inventory, including 19 whole-group exchanges. Controls provide little support for general compensation.
- On f108v.38 and .52 the matched spans measure 481 and 480 pixels over three groups. Including one preceding group gives 670 and 712. Width equality depends on the chosen boundaries.

## Bonus Round

All five same-face cases among those 66 occur on f108. Four avoid reused groups. In a fresh set of fixed-length adjacent-pair reconstructions, 9 of 2,999 put at least five on one leaf with none elsewhere. Allowing lengths to vary gives 49 of 2,999. The condition was chosen after inspecting these data. These are exploratory frequencies.

At f108v.52 the same `chedy` differs from `cheedy` on .33 and from `chey` on .38. The overlapping triples share two groups. The first, `qokeedy qokeedy chedy`, occurs only here and at f84r.22 in each of the four readings. The readings share the same ink. Any relationships implied by the duplicate must be counted only once when assessing additional evidence.

## Verification

From this folder, use a fresh working directory for extraction.

```sh
sha256sum -c SHA256SUMS
unzip Voynich_Local_Placement_Evidence.zip -d extracted
cd extracted
sha256sum -c SHA256SUMS
python3 -B Place/replay.py
```

See the extracted README for environment details, optional original-image verification, raw transcription checks and report generation. [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Repository home](../../README.md)
