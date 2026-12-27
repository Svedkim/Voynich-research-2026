# Study 3 · Native page-side result

**26 December 2026 · UNANSWERED · 0 eligible turns**

Both masks returned a single band spanning the full scan height on each of **127 verified original Yale TIFFs**. Each corresponding Step 4A page list contained between 6 and 44 ordinary lines. All 127 single-column candidates failed exact count equality. No column reached the median-height check. The remaining support is insufficient for either scientific arm.

[Pre-decode lock](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-59d05922a2) · [Page-side rule](NATIVE_FRAME_2026-12-26.md) · [Machine counts](coverage.json) · [Output manifest](OUTPUT.json) · [Checksums](SHA256SUMS)

## Counts

A page below means a physical side. Columns count only native partitions established on scanned sides. Unscanned sides contribute to the page-withheld denominator and have unknown column counts. Kept means retained after count and height checks. The prior request for documentary column membership has been superseded by the author's instruction to use the page list directly on a single-column side.

| Scope | Sides on roster | Sides scanned | Sides kept | Sides withheld | Columns kept | Columns withheld | Listed lines on scans | Turn ceiling |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All 35 bifolios | 138 | 127 | 0 | 138 | 0 | 127 | 2,020 | 0 |
| Calibration | 70 | 65 | 0 | 70 | 0 | 65 | 1,046 | 0 |
| Evaluation | 68 | 62 | 0 | 68 | 0 | 62 | 974 | 0 |
| E-1 | 4 | 4 | 0 | 4 | 0 | 4 | 48 | 0 |
| E-2 | 4 | 4 | 0 | 4 | 0 | 4 | 56 | 0 |
| M-2 | 4 | 3 | 0 | 4 | 0 | 3 | 116 | 0 |
| M-4 | 4 | 4 | 0 | 4 | 0 | 4 | 131 | 0 |

The four named sheets are subsets of evaluation. Their combined total was 16 physical sides, 15 scanned columns, 351 listed lines and zero retained rows.

**Before decoding**, 11 physical sides were withheld. Six carried 12 suffix-panel IDs. Three more shared an unbounded scan, one had only incomplete views and one was text-only on M-2, outside the biological cell. The 138 physical sides correspond to 144 logical IDs, of which 17 were withheld at this stage. No mosaics or PDF substitutions were made.

**On the 127 decoded sides**, the fixed gutter test called all 127 single-column candidates, none side by side and none unresolved. This is an algorithmic classification. Its ability to recognize actual columns has not been established. Both masks failed to separate rows on every side. No manual column corrections were made.

## What failed

MAP-0 calls a horizontal scanline occupied if there is retained foreground anywhere across the width. It joins occupied runs separated by at most two blank scanlines. The sealed band bounds show that neither mask produced a separating run of three clear scanlines on any of these full scans. The tests require no assessment of individual glyphs to establish this failure.

The [Amendment 3 synthetic pass](../study03_amendment3_2026-12-26/RESULTS.md) remains valid for those fixtures. Its new rule applies **after** equal counts. A single full-height band against a multi-line page list cannot reach it. A dark border, a drawing or dispersed marks could each affect full-width occupancy. This run did not distinguish those explanations. No new crop, contrast, threshold or detector was tried.

## Decision and custody

The predeclared upper bound retained every possible supported turn before later exclusions, sampling and linkage. Even that bound was **0 of 40 required in Currier A and 0 of 40 in Currier B**. Each required B sheet had 0 of 4. Zero evaluation sheets could contribute against a floor of ten. No scientific scoring, olchedy screen, census, mask-based block selection or new exposure of frozen sites followed. Study 3 provides no positive or negative evidence about spacing.

The operation used the author-directed native feasibility route only. It did not execute the full measurement pipeline or treat the prior synthetic pass as validation of native recall. The only workers with scan access were the anonymous geometry workers. All images were 8-bit RGB, top-left orientation, uncompressed, single-directory TIFFs. File size and full-file SHA-256 agreed on 127 of 127 originals, totaling 4,003,167,990 bytes. Both phase replays matched byte for byte. An independent readback of the sealed bands and counts checked every disposition and both full-height endpoints. The hash of the restricted ledger and both replay seals appear in the machine counts. [Worker access sequence](access.jsonl)

Reproduction requires authorized access to the restricted original scans and source tables. Use the [v1.4 preflight folder](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#study-3-preflight) for the page identity file and source paths, the [A3 source inventory](../study03_amendment3_2026-12-26/RESULTS.md) for the Step 4A and FMS1E sources and [v1.4](../study03/Voynich_Study_03_Preregistration_v1.4_2026-12-26.md) for the original split. Stage these in admin as page_identity.jsonl, manifest, yale, lines, fms1.zip and design.md. Use the sealed identity key for an exact byte replay. The [runtime build](build.sh), [input hashes](INPUT.json) and [execution sequence](run.py) are pinned. Source images, private key, crosswalks, masks, per-page coordinates, individual access URLs and anonymous file lookup tables remain outside the public repository.
