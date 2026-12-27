# URT-0 — Unit Representation Transfer Audit

Historical Senior study, closed 1 September 2026. Imported as reference evidence for the graphical/transcription research, not a new execution or authority transfer.

**Start with** [terminal closeout](06_TERMINAL_SCIENTIFIC_CLOSEOUT/voynich_URT0_closeout_corpus_patch_v0.1.json) and [merged canonical record](07_CANONICAL_CORPUS_EXTRACTS/urt0_final_scientific_closeout_v0_1.json).

| Arm | Frozen verdict |
|---|---|
| U1 — edge vs whole-token ordering | FAIL |
| U2 — recurrent intermediate multi-symbol scale | FAIL |
| U3 — space erasure and graded separator permeability | PASS |

Overall: **MIXED_UNIT_SENSITIVITY**. Under the frozen conservative ZL and space-erased BPE-64 representation, crossings occurred at 527/20,100 certain and 388/1,812 uncertain separator positions (2.62% vs 21.41%; 8.17×; quire bootstrap difference interval 9.72–21.89 percentage points). This supports non-exchangeability of the separator classes, not a true unit ontology or lexical/semantic interpretation. No automatic successor or reopening.

## Contents
- 00–04: original preregistration, annex, reviews, freeze and authorization records.
- 05: post-reveal U1 consistency audit.
- 06: terminal patch and complete joint reveal, stored in 19 contiguous parts because the connector rejected a single large upload. Run `python reconstruct_joint_reveal.py` from this directory to assemble the original JSON.
- 07: the three URT-0 root objects extracted from the v8.8.47 compendium.
- [Migration manifest](MIGRATION_MANIFEST.json): source and Git object inventory.

Implementation ZIPs remain in Dropbox by author instruction; the final v0.1.4 ZIP was not recovered. Private reveal keys are excluded. This is a reference archive, not a self-contained executable replay distribution. Dropbox remains authoritative. No scientific rerun or modifications to findings.
