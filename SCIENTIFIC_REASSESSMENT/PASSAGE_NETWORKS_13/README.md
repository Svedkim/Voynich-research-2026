# Passage networks 13 · Ink and intervals

**21 December 2026 · Photographic review complete.** This follow-up uses all 14 pairs shortlisted in [Study 12](../PASSAGE_NETWORKS_12/README.md), the focal passage and its surroundings. Registered for review after [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md). The corpus and transcriptions remain unchanged.

[Illustrated report](Voynich_Ink_and_Intervals_13.pdf) · [Offline explorer](Voynich_Ink_Explorer_13.html) · [Evidence part 1](Voynich_Photographic_Evidence_13.zip.001) · [Part 2](Voynich_Photographic_Evidence_13.zip.002) · [Join and verify](join.py) · [Part digests](PARTS.sha256) · [Original digests](SHA256SUMS)

## What the ink shows

The 28 sides of the 14 pairs use 25 distinct lines. Four contextual lines bring coverage to 29 rows on 19 Yale photographs of Beinecke MS 408. Three pairs reuse f108r.49 and two reuse f84r.22. Each reading concerns the same manuscript.

- On f75v.44 and f83v.14 the openings before the two corresponding q forms measure 35/39 and 47/48 scan pixels. Between the two editorial blocks they measure 25/6. The gap at `qol|keey` on f75v.44 remains unresolved at 18 pixels.
- At the transition after `ol` in 12 literal occurrences of `olchedy`, five recorded divisions measure 18–27 pixels and seven joins 4–9. The ranges stay separate across nine settings. Page 2 and `analysis/local_olchedy.csv` show two within-line contrasts. **f75v.44** has openings of 25, 25 and 4 pixels. **f80r.16** has 5 pixels in `solchedy` and 18 in `ol chedy`, starting at unspaced offsets 1 and 20. All four readings agree about the transition at those two f80r.16 sites. The second line was already in the table and adds no observations to the twelve.
- The comparison across f75v.46–47 and f80v.31 retains 24 of 25 exact characters across the readings. The first loop is uncertain.
- Of 56 match endpoints, 40 are inside main groups. Against selected nearby breaks, 39 show less clearance in a 17-column window and one ties. The ordering holds for 38 throughout 27 settings. Some cuts intersect strokes. An algorithmic endpoint can locate a recurrence without establishing a written division.

Transcriptions guided selection and measurement. The visible gaps were available to transcribers. These cases cannot estimate a manuscript-wide frequency, establish intended units, or identify the cause of a gap. No historical interpretation is assigned. Option A, Experiment 01 and the 25,140-pair design stay on hold. Physical Boundary remains closed.

## Reproduce the evidence

The GitHub connector limits a single request to 16 MiB including base64 encoding. The ZIP is therefore stored in two consecutive byte ranges. Download both parts, PARTS.sha256 and join.py into one folder. Run `python join.py` there (Windows also supports `py join.py`). This reconstructs and verifies the original 16,281,795-byte archive. The original PDF and HTML are ordinary standalone files. Open the HTML locally with JavaScript. Live browser rendering remains unverified.

On Linux with Python 3.11+, NumPy and Pillow, use a fresh directory containing all the files.

```sh
python3 join.py
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Photographic_Evidence_13.zip extracted
cd extracted/Study13
sha256sum -c SHA256SUMS
python3 replay.py
```

The included README describes the optional full-TIFF replay. Consolidation rechecked the lossless rows and replayed all principal tables. Original TIFF verification belongs to the initial investigation. The HTML matches the original build byte for byte. The delivered PDF has SHA-256 `2c5fb700342274ab636f7d3d52c8ec60190e8f4012f363dd3e658505da33ce35`. The archive's presentation_digests.txt describes the reproducible earlier build `a12d2401e47478be21951eacc7ba3818945b50affdb4f6ac6615c45b04ca3600`. The PDF serialization and metadata differ. Extracted text, decoded page streams, images and all six page renders at 72, 150 and 300 dpi agree. Both the delivered PDF and the original archive are preserved.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
