# Passage networks 16 · The M-1 Passage

**21 December 2026 · Complete for review after [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md).** The corpus and transcription remain unchanged. The separate [f108 investigation](../PASSAGE_F108/README.md) is complete for review. [The Missing Fourth](../PASSAGE_MISSING_FOURTH/README.md) is complete for review. [Local Placement](../PASSAGE_LOCAL_PLACEMENT/README.md) is complete for review. [The M-1–f108 connection](../PASSAGE_M1_F108/README.md) is complete for review. [IPR-1](../PASSAGE_IPR_1/README.md) is complete and inconclusive. Study 17 remains on hold for discussion.

[Illustrated report](Voynich_The_M1_Passage_16.pdf) · [Offline atlas](Voynich_M1_Atlas_16.html) · [Decision summary](Voynich_M1_Decision_16.md) · [Checksums for all four deliverables](SHA256SUMS)

**Evidence ZIP** · [Part 001](Voynich_M1_Evidence_16.zip.001) · [Part 002](Voynich_M1_Evidence_16.zip.002) · [Part checksums](PARTS.sha256) · [Join and verify](join.py)

## Two comparisons share the same ink

The only exact four-group pair in the eligible main within-line inventory overlaps the only one-edit five-group pair. On f84r.22 they share 18 of the 20 characters in the exact four. Both comparisons qualify in all four readings. Count the shared positions only once when assessing how much distinct material they cover.

| Main reading | Before | Shared middle | After |
| --- | --- | --- | --- |
| f75v.47 | ol | shedy qokedy qokeedy | qotar olshedy |
| f84r.22 | ol | shedy qokedy qokeedy | qokeedy chedy |
| f84r.15 | dar | shedy qokedy qokeedy | qokedy chedy |

The top two rows agree through four groups and the first two characters of the next. The lower two agree from `shedy` through `chedy` except for one `e`. See report pages 1–3 for the alignment, the opening after `ol` where a stroke from above enters the measurement band, and the disputed `t` or `k` on f75v.47. The atlas opens locally with JavaScript enabled.

The six stages cover photographic spacing, extent across readings, returns and flanking groups, network positions, physical context and reconstruction controls. Removing both focal lines leaves eight of nine primary disjoint matches on M-1. Its rate ranks first among 45 leaf pairs under the primary rule and eleventh under the stricter rule. Moving both comparison starts one group right removes all common direct partners. In main, the edit limit alone forces that absence.

Allowing recorded line turns and changing the constraints on fragment length both affect the reconstruction counts. The overlap was selected after inspection. These findings support a structural comparison and leave intention, meaning, historical units and copying direction unresolved.

## Bonus Round

The main reading has seven occurrences of `olshedyqokedy` with both outer boundaries intact when internal spaces are ignored and permitted line turns retained. Four have a following group starting with `q`.

| Location | Prefix and continuation in main |
| --- | --- |
| f75v.47 and f84r.22 | `ol shedy qokedy qokeedy` |
| f81v.18 | `ol shedy qokedy qokedy` |
| f84v.16–17 | `olshedy qokedy / qokeey` |

The slash marks a line turn. The three remaining continuations are `rshedy`, `lshedy` and `shedy`. See `Study16/network/prefix.csv` for all readings. The f84r.15 and f84r.22 comparison above shows `qokedy` and `qokeedy` between the same neighbours. This raises a question for future discussion. When recurring passages differ internally, how often do their surroundings stay intact, and which changes recur at corresponding positions? Any broader test would need to account for frequency, adjacent pairs, location, overlapping spans and alternative readings.

### Discussion before Study 17

After removing both focal lines, all four consecutive triples from the six-group passage on f84r.22 have other witnesses. In main, the first two occur on f81v.18 and f84r.15. The last two occur on **opposite sides of f108**.

| Location | Existing Study 16 evidence |
| --- | --- |
| f108r.48 | Exact triple `qokedy qokeedy qokeedy` within a six-group comparison |
| f108r.49 | Separate 31-character comparison with five edits, starting inside a group and covering 19 core characters on f84r.22 |
| f108v.52 | Exact triple `qokeedy qokeedy chedy` |

The two triples share a pair on f84r.22. The three rows represent different comparisons on one leaf. See the atlas photographs and matches, `Study16/context/triples.csv` and `Study16/network/highlights.csv`. The [f108 follow-up](../PASSAGE_F108/README.md) checked all 103 rows on the two faces, including the [overlap on f108v.52](../PASSAGE_F108/README.md#bonus-round).

## Recover and verify the evidence

The upload limit required two parts. Download both parts, PARTS.sha256 and join.py into one folder. Run `py join.py` on Windows or `python3 join.py` on Linux. The script verifies the parts and reconstructs the original 17,383,112-byte `Voynich_M1_Evidence_16.zip`. To verify all four deliverables and replay the analysis, also download the PDF, HTML, decision and SHA256SUMS. From a clean directory on Linux with Python 3.11+, Pillow, NumPy, DejaVu Sans and GNU g++ with OpenMP, run the following.

```sh
python3 join.py
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_M1_Evidence_16.zip extracted
cd extracted
sha256sum -c SHA256SUMS
python3 -B Study16/replay.py
```

The archive provides the source tables, native excerpts from nine verified Yale photographs of Beinecke MS 408, coordinates, reader records, controls and replay scripts. The original TIFFs remain in the project image archive. See `Study16/README.md` for the optional source checks. Replay verified 76 data files including inputs. The atlas passed desktop and phone-width interaction checks. The saved report and regenerated report rendered identically on all eight pages at 150 dpi despite a difference in file bytes.

[Quire M](../PASSAGE_QUIRE_M/README.md) · [Study 12](../PASSAGE_NETWORKS_12/README.md) · [Study 15](../PASSAGE_NETWORKS_15/README.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
