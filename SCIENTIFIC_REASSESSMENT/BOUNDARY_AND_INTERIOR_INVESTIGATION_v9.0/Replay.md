# Materials and replay

**Senior · 16 December 2026.** Parent [5341238](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-5341238823). [Active v9.0 index](../../01_CANONICAL_CORPUS/CURRENT/v9.0-parts/INDEX.json) identifies the approved JSON, SHA-256 `8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979`. This is an additional investigation. No edits to that material, the register or previous results are needed.

Six specialist analyses cover join attribution, interior placement, alternative readings, line and drawing boundaries, star entries and critical controls. The coordinator added masked reconstruction, local context checks, synthesis and a clean replay. These analyses share a model background and overlap in source material. An independent implementation in the reading checks reproduces the order and edit-distance decisions for the original 325 Q20 exchanges trained on other star sheets. All 31 published CSVs reproduced byte for byte from scripts in a separate working directory.

## Source copies

Supply the same numbered project inputs used in the [Grey Mass study](../GREY_MASS_INVESTIGATION_v9.0/Replay.md), one file for each indicated prefix. The line records contain 32,052 groups on 204 page sides. Analysis is restricted to those records except for explicitly stated use of raw locus order, star markers and variant readings. The word “sheet” denotes the recorded physical bifolio ID. No new photographs, coordinate measurements or annotations were collected.

| File prefix and identity | SHA-256 |
|---|---|
| 01- Step 4A v0.6 line records | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| 04- transliteration pack v1 | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |
| 05- IVTFF parser | `c06aa81fa1a41c8d716e5da0653013b568a00ca9ae17a4be4e7f1bfac612fe85` |

Use a working copy of this investigation folder, Bash, Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 as tested on Linux. Run from the investigation folder. A different numerical library may affect floating-point strings and optimization. The final split step replaces two long generated CSVs with browser-sized parts after their use as inputs. Each part repeats the header.

```bash
set -e
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
src=/absolute/path/to/project_sources
python joins/joins.py "$src"/01-*.jsonl
python order/order.py "$src"
python order/mask.py "$src"
python context/Context.py "$src"
python critical/challenge.py "$src"
python detail/boundaries.py "$src"
python reading/readings.py "$src"
python masked/mask.py "$src"/01-*.jsonl
python masked/local.py "$src"/01-*.jsonl
python masked/alignment.py "$src"/01-*.jsonl
python split.py
sha256sum -c SHA256SUMS
```

## Interpretation

- [Join design](joins/Design.md), [entry design](context/Plan.md) and [mask design](masked/Plan.md) document internal decisions before those scores. [Nearby spelling prediction](masked/LocalPlan.md) followed the initial results. The blend and displaced-neighbour analyses came later. Known historical findings influenced the questions. No formal preregistration, untouched manuscript or independent historical sample is implied.
- Scores condition on the opportunities a test supplies. Exchanges, two-join assignments, repeat rates, mean log probabilities and first choices answer different questions. Sheet resampling with predictions held fixed captures one kind of uncertainty. The refitted placement shuffles answer the more specific question of exchangeability under the stated restrictions.
- Exploratory searches, overlapping observations, transcription uncertainty, training sample size and section effects limit generalization. No omnibus significance claim or inference of historical purpose is made. The term “entry” uses provisional star starts in the ZL transcription. It makes no assumption about where an idea ends.
