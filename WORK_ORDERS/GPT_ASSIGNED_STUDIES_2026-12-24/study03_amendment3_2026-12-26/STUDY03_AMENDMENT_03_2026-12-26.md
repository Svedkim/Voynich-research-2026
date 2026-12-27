# Study 3 · Amendment 3 · Column line height

**26 December 2026 · Author-approved addition to the [Amendment 2 rules](../study03_amendment2_2026-12-26/STUDY03_AMENDMENT_02_2026-12-26.md)**

Kim accepts the [earlier stop](../study03_amendment2_2026-12-26/RESULTS.md) and authorizes a new run under v1.4 and Amendments 1 and 2 with this single addition. Existing study-only execution, spacing exception and narrow automatic screen permissions carry forward. No census. The other holds, overlap freeze, Physical Boundary closure and Junior’s independence remain unchanged.

## One added rule

Within each valid column whose detected line count equals its transcription count, use **all** detected lines, including unsupported slots, before masking or assigning IDs. For each unpadded MAP-0 band or supplied box take its native height h as bottom exclusive edge minus top edge. Compute the column median M, averaging the two middle values for an even count.

**Drop the entire column if any h < 0.6M or h > 1.6M.** Both endpoints pass. The limits are fixed. Retain the original positions and missing status. No deleting outliers, recalculation, imputation, rescaling, alternative crop or second draw. Other count, order, mask and omission rules stand.

The [matcher](match.py) uses twice the median, T, as an integer. It drops on 10h < 3T or 10h > 8T. Empty or unordered frames remain ineligible. The same comparison applies to both synthetic paths and any subsequent native column.

## Frozen gate and progression

Repeat [the same first gate](../study03_amendment2_2026-12-26/INPUT.json) with the same image, generator, locator, supplied boxes, scorer, thresholds, resolutions, seeds, 200 base scenes per resolution, five paired variants, isolated workers and exact replay. Only the matcher changes. Require the previous input and band hashes in [the prior receipt](../study03_amendment2_2026-12-26/receipt.json). The scorer retains its original X code for non-count omissions. The sealed predictions distinguish height drops.

Clean precision must be ≥98% and recall ≥95%, with zero wrong usable identities. All 200 split-only and 200 merge-only discrepancies per path and resolution must be rejected for count. Both adjacent and separated split-plus-merge cases allow zero wrong usable identities. All 20 cells are required. One gate failure stops the run without retuning.

On a pass proceed directly under existing permission to the native-stage prerequisites, keeping the full source lock, remaining blind controls and custody checks intact. Preserve bounded omissions for undocumented shared panels and suffixes, without treating them as a universal stop. Report actual column dispositions overall and separately on E-1, E-2, M-2 and M-4 if reached. Unobserved counts are missing. Apply the unchanged turn and support rules before scientific scoring. No result authorizes a substitute roster.

[Stage manifest](INPUT.json) · [Detached hash](INPUT.sha256) · [Execution order](execute.py) · [Scorer](score.py). The recorded commands assume a clean parent with this directory named `pack`. The worker runtime may be reused only with the pinned image digest.
