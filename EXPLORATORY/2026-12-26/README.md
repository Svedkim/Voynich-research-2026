# Exploratory work · 26 December 2026

This folder holds **EXPLORATORY** work. It is not preregistered and not locked. It was run at Kim Svedberg's explicit request on 26 December 2026. Kim approved creating `EXPLORATORY/2026-12-26/` at 17:55 Oslo.

It does not change Senior v9.3, the research freeze, governance holds, or `new_test_authorized`.

## Contents

**(a) Knowledge summary.** A plain "what we know" summary, v1.1, with its independent verification by the Voynich Checker.

- [VOYNICH_WHAT_WE_KNOW_v1.1_2026-12-26.md](knowledge_summary/VOYNICH_WHAT_WE_KNOW_v1.1_2026-12-26.md)
- [CHECKER_VERIFY_2026-12-26.md](knowledge_summary/CHECKER_VERIFY_2026-12-26.md)
- [exploratory_check.py](knowledge_summary/exploratory_check.py)

**(b) Three exploratory checks**, scored with Study #2's locked scoring code, with the Checker's verification.

1. Line-resetting generators
2. One-sentence-per-line medieval prose
3. Boundary-rule consistency across Currier A/B and transcriptions

- [REPORT_EXPLORATORY_2026-12-26.md](exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md)
- [CHECKER_VERIFY_EXPLORATORY_2026-12-26.md](exploratory_checks/CHECKER_VERIFY_EXPLORATORY_2026-12-26.md)
- Scripts: `exploratory_checks/scripts/`
- Results: `exploratory_checks/results/`

## Current assessment

**We cannot distinguish meaningful abbreviated writing from structured production without a message.** A line reset in a model trained on Voynich text and sentence boundaries in meaningful recipe prose both weakened pairing across line breaks. The tests do not establish what caused the manuscript’s drop. No prose comparison reproduced the large Voynich advantage for facing signs over whole groups.

One important difference survives the reset. In the full primary Currier B pool, `m` ends 2.1% of all groups but 14.0% of lines. The reset model gives 2.2% for both. [Line-edge data](exploratory_checks/results/check1_edge_profiles.json) · [Current synthesis](../../SCIENTIFIC_REASSESSMENT/CURRENT_SYNTHESIS/README.md)

## Review and reproduction

The [revised report](exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md) incorporates the [Checker’s corrections](exploratory_checks/CHECKER_VERIFY_EXPLORATORY_2026-12-26.md) and documents differences in filtering between prose layouts. The [original report](exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md) and [original checksum list](README.md) remain available. The two verification records preserve the reviewer’s original wording. The knowledge summary predates the three checks and lists them as proposals. Their outcomes are in the revised report.

The Checker rescored the stored corpora and matched all five result files. The generated corpora (about 100 MB) are omitted. Reproduction requires the [Study 2 files](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/RESULTS_README.md), the pinned external inputs and the original or reconstructed directory layout. The archived scripts contain absolute paths. See the report for provenance.

## SHA-256 of the 18 package files

```
4affade998452508180e1cd1915f6c22bfa7bd1591d1eb8899c125ade0bc6c8f  knowledge_summary/VOYNICH_WHAT_WE_KNOW_v1.1_2026-12-26.md
60caee9cfb0f8520ebb2b307b00c0de71bac90cb7bccb807003020f6846d78cc  knowledge_summary/CHECKER_VERIFY_2026-12-26.md
e75babc4eec467745d62e19a4223b1106e5a60b891b4e8ef0f44c561ec41a3f2  knowledge_summary/exploratory_check.py
8c7e0ef33ee1bd0b15b1db5383ce55d986c442f43d89daa814dd04778b0f57aa  exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md
d1a2375d403fec280818e9b33b2ea4d281f3e7495b92e251282ce8e76df04308  exploratory_checks/CHECKER_VERIFY_EXPLORATORY_2026-12-26.md
15c98949481e00b443f5795c819a73c2533118e6c79a4ea32cc85d052c2e0209  exploratory_checks/results/check1_edge_profiles.json
48be64a2cdd60a1de5d433067c452b0f9af7a5442268776c1ec07f741c1aee67  exploratory_checks/results/check1_results.json
e893b5537eef54262b099d8ca481cb8f53d84e69750683ab93b182c3c2849040  exploratory_checks/results/check2_bands.json
ac9a8808161f87a4f1dcd6937d324129bcebd1a52af5b777c1720baae495fd81  exploratory_checks/results/check2_results.json
17039f1b1eaaf38eb026a9d3b56b4635012a5f7ac69f2162e8f36b893d155bc5  exploratory_checks/results/check3_results.json
fe077ab718cd3f58c477d50d65f1955f1bef63fa0983d47f41aea9b10c043c2f  exploratory_checks/scripts/check1_edges.py
ccaa415520df8924b51ff923fe0db6d3e0072e8758cd0a1bf4190ade59f091ba  exploratory_checks/scripts/check1_generate.py
d031e1c98d47ef18162b09f0efe3f80b69177bd9397372a639b1a781e29ae80d  exploratory_checks/scripts/check1_score.py
c79e3b2d304940f7d9312306757e4f179a528911f892a7b98143e6c540766a56  exploratory_checks/scripts/check2_bands.py
6ccc74ba04c8284c67453528dd82bf4d5a6c8190ab4c2572a0a08b6a20f0846c  exploratory_checks/scripts/check2_build.py
866e2d0b9f1ca35d6a651f4a01db2b4d0089745e80aac2cb160f9b537a86c748  exploratory_checks/scripts/check2_score.py
05716b31d478f562702850e403e6d97f41c7b2656cfd82ac6573ad6637448ddd  exploratory_checks/scripts/check3.py
3cb06637c513bd10285a69b1510bf391ec7c16cccb8fbfccc0c73e547a134c74  exploratory_checks/scripts/s2lib.py
```
