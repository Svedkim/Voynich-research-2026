# Study 3 · Final native run with the page-edge crop

**26 December 2026 · UNANSWERED · Study 3 parked**

Currier A had **0 of 40** possible evaluation turns. Currier B had **0 of 40**. Each required B sheet had 0 of 4. No evaluation sheet could contribute against the minimum of ten. The study ended before scoring. The manuscript spacing question remains open.

[Code lock](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-5900383891) · [Amendment 4](AMENDMENT_04_2026-12-26.md) · [Native counts](coverage.json) · [Folio diagnostics](diagnostics.json) · [Control](border.json) · [Output manifest](OUTPUT.json) · [Checksums](SHA256SUMS)

## Line recovery

The bordered synthetic page contained 10 lines. Without the crop both projections returned one rectangle covering all 900 × 1,200 pixels. With the crop both found all ten expected rectangles exactly, in one column. The reconciled count was 10.

On the Yale originals the following are raw horizontal band counts after cropping. The masks use the same paper reference P. A missing joint count means that the two sets of bands did not reconcile. It does not mean the scan contained zero lines.

| Side | P−45 | P−65 | Reconciled | Step 4A list | Decision |
|---|---:|---:|---|---:|---|
| f33r | 2 | 6 | Missing | 7 | Withheld |
| f34r | 2 | 5 | Missing | 15 | Withheld |
| f78r | 3 | 5 | Missing | 41 | Withheld |

## Retention

| Scope | Sides kept | Sides withheld | Scanned | Columns kept | Columns withheld | Unresolved sides on scans | Unscanned sides | Possible turns |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 0 | 138 | 127 | 0 | 100 | 27 | 11 | 0 |
| Calibration | 0 | 70 | 65 | 0 | 51 | 14 | 5 | 0 |
| Evaluation | 0 | 68 | 62 | 0 | 49 | 13 | 6 | 0 |
| E-1 | 0 | 4 | 4 | 0 | 3 | 1 | 0 | 0 |
| E-2 | 0 | 4 | 4 | 0 | 3 | 1 | 0 | 0 |
| M-2 | 0 | 4 | 3 | 0 | 3 | 0 | 1 | 0 |
| M-4 | 0 | 4 | 4 | 0 | 3 | 1 | 0 | 0 |

The four named Currier B sheets are part of evaluation. The 35 bifolios contained 138 physical sides and 144 logical IDs. Six suffix sides accounted for 12 IDs. The remaining five unscanned sides comprised three shared views, one partial view and one outside the M-2 section. Each side is counted once. Column counts are unknown on those 11 sides and on the 27 scans without an agreed partition. The other 100 scans each supplied one candidate column.

## Where the usable rows were lost

1. **27 of 127** scans had unresolved gutters under the unchanged partition rule.
2. **98 of 100** single-column candidates failed band reconciliation. On 90 the two masks gave different counts. On eight the counts agreed but the band geometry failed the matching rule.
3. **2 of 100** produced a joint count. Each yielded one band, against lists of 6 and 12 lines respectively. Both failed exact count equality. No column reached the height check. There were zero usable rows against 2,020 listed lines on the scanned sides.

Every scan had a nonempty reduced interior. The full-height block seen in [PR 26](../study03_native_2026-12-26/RESULTS.md) no longer described any of the three requested projection pairs or the two joint matches. This control establishes recovery on the known bordered fixture. It cannot establish native line recall. Interior illustrations, other marks and residual edge effects could still affect projection. The run did not distinguish their contributions.

## Decision and verification

All 127 original TIFFs (4,003,167,990 bytes) passed size and SHA-256 verification. Anonymous workers processed 65 calibration and 62 evaluation images twice each. Both phase replays matched byte for byte. A separate readback checked the dispositions and denominators and counted potential partners by distinct row indices. The optimistic evaluation ceiling was already zero before any further exclusions or sampling. [Worker access log](access.jsonl)

No block sampling, spacing measurement, olchedy screen, census or scientific scoring followed. The v1.4 design, roster, exclusions, arms, holds and overlap freeze are unchanged. There was no post-run tuning. The earlier result stands for its finder. This is the last attempt.
