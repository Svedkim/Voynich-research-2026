# Inputs, review and replay

**15 December 2026** · [Report](README.md) · [Individual decisions](DECISIONS.md) · [All inherited judgments](INVENTORY.md)

The author authorized execution of [the setup](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#continuation-8-setup). Baseline [30baa36](../). The instructions, evidence and adjustments for each comparison are recorded in its section, with the [decision ledger](DECISIONS.md) supplying the residual questions. The six narrower answers are an editorial grouping of distinct claims from this round. No score was assigned to the number of closures.

## Original material

Use the [native project pack](../../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt), SHA-256 `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52`. The five readings are ZL, RF expanded and reduced, GC and IT. The two RF variants in particular are related. A dot marks an editorial separation, a comma signals uncertainty and a bracket gives alternatives. Keep each analysis's own treatment of those marks. No translation is assumed. P0 denotes regular prose and Cc running circular text. One number in an identifier may denote a transcription locus rather than a physical row.

The photographs are [Yale University Library, Beinecke MS 408](https://collections.library.yale.edu/catalog/2002046). Use unaltered TIFFs from Dropbox `/Voynich Manuscript/03_MANUSCRIPT_SOURCE_DATA/YALE_HIGHRES/01_CANONICAL_13_PART_ZIP_SET/`. The [26 digests](SCANS.sha256) cover the source images used or checked, including shared images. In a working directory use filenames consisting of the seven-digit object ID and `.tif`. Keep original ZIPs separately for the marks replay. The following table uses the final three digits after 1006.

| Part | Objects |
|---|---|
| 02 | 104, 108, 109 |
| 03 | 114, 115, 117, 118, 119, 129 |
| 04 | 137, 138 |
| 05 | 151 |
| 06 | 173 |
| 08 | 202, 203, 204, 209 |
| 09 | 214, 218, 219, 221, 226 |
| 12 | 255, 256, 261 |
| 13 | 266 |

The figures illustrate the sites. Measure native pixels, with the origin at the top left. The different checks use different bands, thresholds and exclusions. Comparisons should stay within the stated methods. A projected gap measures empty columns at the specified settings. It does not establish contact, timing or word identity. Ranges over settings capture sensitivity to image choices and are not sampling intervals. No calibrated equivalence margin or independent measure of space available to the writer was obtained for these passages.

## Reproduction

Work on a copy. Use Python 3.10 or newer with Pillow, NumPy and SciPy, DejaVu Sans and ImageMagick 7. Set PACK, TIFF and ZIPS to absolute paths. Each section specifies the manual choices and limits.

```sh
ROOT="$PWD"
(cd "$TIFF" && sha256sum -c "$ROOT/SCANS.sha256")
(cd flanks && python search.py "$PACK" > matches.csv && python measure.py "$TIFF" > measures.csv && python heights.py "$TIFF" > heights.txt && python quartet.py "$TIFF" > quartet.csv)
(cd space && python measure.py "$TIFF" > hashes.txt && python check.py "$TIFF" && python plate.py "$TIFF")
(cd herbal && python measure.py "$TIFF" "$PACK")
(cd alternatives && python both.py "$PACK" && python star.py "$TIFF" "$PACK")
(cd middle && python measure.py "$TIFF" && sh crops.sh "$TIFF")
(cd marks && python check.py "$PACK" > census.txt && python check.py "$PACK" "$ZIPS")
(cd rings && python replay.py "$PACK" && sh crops.sh "$TIFF")
(cd layout && python check.py && python taurus.py)
```

The coordinator reran the eight sets of commands, compared the resulting measurement tables and checked the returned images. No differing reproduced output was found. The illustrated plates are separate from the numerical analysis. The geometry scripts replay arithmetic on human-readable, manually chosen coordinates. The original visual picks themselves are not independently replicated. The f50v crop first came from the archived detail. Rebuilding the four-mark plate entirely from original TIFFs gave an identical JPEG. Visual plates may vary with rendering tools. Use [the file manifest](SHA256SUMS) before replay.

## Exposure and independent criticism

Five specialist investigators worked on the flanked sequences, herbal and line-end cases, raised marks, circular text and diagram geometry. The circular-text investigator also examined the M1/M5 passages. The coordinator examined the returns, reverse opening search, f103v and the synthesis. A separate critic checked the photographic claims, alternative readings, selection effects and proposed conclusions. These were AI investigators with related model backgrounds. They shared the earlier discoveries. No reader was independently blinded to the entire problem.

The [return questions](space/BEFORE.md) and [starred comparison](alternatives/BEFORE.md) were written before the additional measurements, after earlier evidence was known. The flanking and Taurus expectations were communicated during the work before measurement. These are exploratory records with no independent timestamp certification. The critic confirmed the two directions in T05 and the f103v gap ranking, questioned the midpoints on the two borderline zodiac labels, highlighted the artificial left gap imposed by a 41-column mask on f80v, and emphasized disagreement among the opening readings. The additional f103v cutoffs were added following this check. The reviewer also identified a continuing local `qok` sequence that weakens a reversal interpretation. The conclusions preserve those limitations.

**Reuse of evidence.** f18v.2 contributes to H02, H03 and S08. The f23 rows also enter the `shor` comparison. The f21r join belongs to two overlapping triples. The f75v.47 row supplies two comparisons and earlier T03/T06 material. T05 and T08 reuse the same returns. Cancer .34 contains both inner instances. Aries and the bulls share K1. These links help connect observations and prevent treating them as independent confirmations.

All outputs are confined to this continuation. The corpus, historical releases, earlier reports and standing register are preserved. No reserved investigation or follow-on round was launched.
