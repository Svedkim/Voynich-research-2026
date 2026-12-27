# Passage networks 15 · Where the space falls

**21 December 2026 · Photographic investigation complete for review.** [Study 16 · The M-1 Passage](../PASSAGE_NETWORKS_16/README.md) is complete for review. The separate [f108 investigation](../PASSAGE_F108/README.md) is complete for review. [The Missing Fourth](../PASSAGE_MISSING_FOURTH/README.md) is complete for review. [Local Placement](../PASSAGE_LOCAL_PLACEMENT/README.md) is complete for review. [The M-1–f108 connection](../PASSAGE_M1_F108/README.md) is complete for review. [IPR-1](../PASSAGE_IPR_1/README.md) is complete and inconclusive. Study 17 remains on hold for discussion. [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md), the four readings and the passage networks remain unchanged.

[Seven-page illustrated report](Voynich_Where_the_Space_Falls_15.pdf) · [Offline explorer](Voynich_Opening_Explorer_15.html) · [Checksums for all three files](SHA256SUMS)

**Evidence ZIP** · [Part 001](Voynich_Opening_Evidence_15.zip.001) · [Part 002](Voynich_Opening_Evidence_15.zip.002) · [Part checksums](PARTS.sha256) · [Reconstruction script](join.py)

## Reading the photographs

Page 2 shows five contrasts on the same manuscript line. Page 4 compares the two positions around `ol` in the endings of `qokalolchedy` and `shedolchedy`. Page 6 shows the eight selected `olsaiin` and `olraiin` examples. To inspect the photographs individually, download the HTML and open it locally with JavaScript enabled. It includes all 53 comparisons and sets of examples, with 102 photographic excerpts.

[Study 14](../PASSAGE_NETWORKS_14/README.md) identified recurring sequences with different recorded divisions. This follow-up measures the openings at those positions. The 102 excerpts come from 51 Yale scans of Beinecke MS 408 and cover 77 lines. Some comparisons reuse the same ink. The 172 main probes cover 158 distinct positions. Two AI readers graded shuffled excerpts without the transcription or the expected pairing. They gave identical grades at 140 positions. The initial localization used the transcription.

| Series | Standard measurement | Both masked readers | All 27 settings |
| --- | ---: | ---: | ---: |
| Five same-line contrasts | 5/5 | 5/5 | 3/5 |
| Exact pairs with alternative divisions | 17/19 | 16/19 | 11/19 |
| Systematic sample of 318 edited pairs | 10/10 | 9/10 | 8/10 |
| Additional same-line edited pairs | 2/2 | 2/2 | 1/2 |

For paired passages, the recorded division had to be wider than the alternative position in each photograph. The same-line contrast series compares a single position across two copies. The columns overlap. Both masked readers and the standard measurement supported the same 14 of the 19 exact comparisons. One standard measurement tied at f56r.7 and pale ink made another unreliable at f8v.7.

The seven unchanged comparison pairs and eight disputed positions provide context. Two f75v.44 measurements and the disputed sites repeat [Study 13](../PASSAGE_NETWORKS_13/README.md). The division in `qolkeey` remains unresolved. Neither complete set of four layouts for `olsaiin` or `olraiin` survives across all readings. The transcriptions helped select the photographs. These local differences establish neither a general spacing rule nor the writer’s intention.

## Recover and verify the evidence

Download both parts, PARTS.sha256 and join.py to the same folder. Run `py join.py` on Windows or `python3 join.py` on Linux. The split accommodates the upload limit. The script verifies the parts and the original 13,526,058-byte `Voynich_Opening_Evidence_15.zip`. To check all three deliverables, also download the PDF, HTML and SHA256SUMS. In a fresh directory with Python, Pillow, NumPy and GNU coreutils, run the following.

```sh
python3 join.py
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Opening_Evidence_15.zip extracted
cd extracted/Study15
sha256sum -c SHA256SUMS
python3 -B controls.py
python3 -B verify.py
sha256sum -c SHA256SUMS
```

The archive includes the methods, lossless PNGs, measurements, coordinates, source hashes, reading tables and replay code. See `Study15/README.md` for optional source checks, plate regeneration and software requirements. Original TIFFs remain in the project image archive. A clean replay reproduced all 4,644 fixed-setting measurements. The offline explorer passed browser checks at 410 and 1,200 pixels. The saved PDF differs in file bytes from the regenerated report. All seven pages rendered identically at 150 dpi.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
