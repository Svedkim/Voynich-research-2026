# Reproducing a published result

[Research by topic](RESEARCH_BY_TOPIC.md) · [Glossary](GLOSSARY.md) · [Failed hypotheses](FAILED_HYPOTHESES.md) · [Research index](RESEARCH_INDEX.md) · [Home](../README.md)

**Start with the sheet totals below.** You can check the reported drop in pairing accuracy at a line break with one public CSV and Python 3. A separate ASTRA comparison has a complete replay route using the public transcription pack. The [Step 4A and Step 4B tables](../03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/README.md) are included for the Grey Mass and Boundary and Interior studies. The full Grey Mass comparison panel also requires external texts.

**Planning a blinded replication?** Read the [blinding notice](../README.md#explore-the-research-and-evidence) before browsing the graphical archives. Leave the BGT-1 evidence packages and answer keys unopened. The examples below do not require them.

## Check the three headline percentages

This checks the arithmetic of [the two-join comparison](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md). The question is which of two possible pairings actually occurred. Chance scores 50%. Use the rows labelled `within_paragraph` and weight each sheet by its number of eligible joins. The number of alternative choices is a different quantity.

Use a clean checkout of the [public repository](https://github.com/Svedkim/Voynich-research-2026). Run these examples from its root in a Bash shell and record `git rev-parse HEAD` for your citation. If you need only this first check, download [BoundarySheets.csv](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/BoundarySheets.csv) and set `base = Path(".")` in the example.

```bash
python3 - <<'PY'
import csv
from pathlib import Path
base = Path("SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail")
with (base / "BoundarySheets.csv").open(encoding="utf-8", newline="") as stream:
    rows = [r for r in csv.DictReader(stream) if r["match"] == "within_paragraph"]
for kind in ("space", "marked", "turn"):
    group = [r for r in rows if r["kind"] == kind]
    n = sum(int(r["eligible"]) for r in group)
    score = sum(int(r["eligible"]) * float(r["score_pct"]) for r in group) / n
    print(f"{kind:6} {len(group):2} sheets  {n:5} eligible  {score:.2f}%")
PY
```

| Kind | Location | Sheets | Eligible joins | Score |
| --- | --- | ---: | ---: | ---: |
| `space` | Ordinary space | 50 | 27,314 | 62.29% |
| `marked` | Marked drawing interruption | 38 | 720 | 51.78% |
| `turn` | Next line in the same paragraph | 50 | 2,720 | 51.07% |

Compare with [BoundaryScores.csv](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/BoundaryScores.csv). Sheet values are rounded. This check recovers the point estimates to two decimals. It cannot verify how joins were selected, rebuild the model or regenerate the uncertainty intervals. The separate 71.88% result in the [Grey Mass investigation](../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/README.md) concerns exchanges inside Quire 20. It answers a different question.

## Replay a study using public files

The [ASTRA comparison](../SCIENTIFIC_REASSESSMENT/ASTRA_COMPARISON_01/README.md#reproduce-the-comparison) tests published structural observations. Its [driver](../SCIENTIFIC_REASSESSMENT/ASTRA_COMPARISON_01/replay.py) recalculates 36 tables and checks their bytes against the starting copies. The 14 upstream archives are unnecessary. This reproduces the project’s comparison, without running the external generators.

Use Python 3.12 with NumPy 2.3.5, the reported environment. Keep assertions enabled. The following commands make a temporary copy because the scripts overwrite tables. Run them in the same Bash session, using a Python environment with that NumPy version installed.

```bash
pack="$PWD/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt"
work=$(mktemp -d) &&
cp -R SCIENTIFIC_REASSESSMENT/ASTRA_COMPARISON_01 "$work/astra" &&
(cd "$work/astra" && python3 replay.py "$pack")
```

The expected final line is `36 tables. Changed files []`. A changed table warrants checking the original files, environment and input version before interpreting any difference. The study also documents the alternative of supplying two specific IVTFF files.

## Which files do the two v9.0 studies require?

Each program looks in a single input directory. Use exactly one file per required prefix. The suffixes below preserve the expected file types. SHA-256 values are for the original bytes and can be checked against the [Grey Mass input list](../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/Replay.md#project-inputs) and [Boundary input list](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/Replay.md#source-copies).

| Working filename | Purpose and availability | SHA-256 |
| --- | --- | --- |
| `01-lines.jsonl` | [Step 4A v0.6 line records](../03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/01-lines.jsonl). Both studies. | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| `02-types.csv` | [Step 4B v0.7 token types](../03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/02-types.csv). Grey Mass only. | `d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a` |
| `04-pack.txt` | [Transliteration corpus pack v1](../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt). Both studies. | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |
| `05-parser.py` | [Archived IVTFF parser](../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/parse_ivtff%25281%2529.py). Both full studies. | `c06aa81fa1a41c8d716e5da0653013b568a00ca9ae17a4be4e7f1bfac612fe85` |

The [historical inventory](SOURCE_LOCATIONS.md#dropbox-primary-manuscript-data-and-deferred-migration) records the original names. The [dataset guide](../03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/README.md) describes the fields, derivation and credits. These two files now ship with the public edition. Neither study needs the 03 coordinate file.

Run this in Bash from the root of a clean Git checkout. Keep the shell open for the commands below. Git reads the archived pack and parser directly from the revision so checkout settings cannot alter their line endings. The percent signs in the parser path are literal. The parser under `03_MANUSCRIPT_SOURCE_DATA` has a different digest.

```bash
archive=GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE
tables=03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS
src=$(mktemp -d) &&
cp "$tables/01-lines.jsonl" "$tables/02-types.csv" "$src/" &&
git show "HEAD:$archive/voynich_transliteration_corpus_pack_v1.txt" > "$src/04-pack.txt" &&
git show "HEAD:$archive/parse_ivtff%281%29.py" > "$src/05-parser.py" &&
python3 - "$src" <<'PYTHON'
from pathlib import Path
import hashlib, sys
folder = Path(sys.argv[1])
expected = {
    "01-lines.jsonl": "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b",
    "02-types.csv": "d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a",
    "04-pack.txt": "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52",
    "05-parser.py": "c06aa81fa1a41c8d716e5da0653013b568a00ca9ae17a4be4e7f1bfac612fe85",
}
for name, digest in expected.items():
    if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Checksum mismatch for {name}")
    print(name, "OK")
print("Prepared inputs in", folder)
PYTHON
```

If you downloaded a ZIP instead, copy the two tables and the archived pack and parser to an empty directory under the four working filenames above. Set `src` to its absolute path and run the Python block starting at `python3 - "$src"`. Proceed only if all four checks pass.

### Two checks using the included tables

The following commands keep generated files in a temporary directory. The [Grey Mass levels script](../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/levels/Levels.py) uses inputs 01, 02 and 04. The [boundary script](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/boundaries.py) uses 01 and 04 and requires NumPy. The published comparison used NumPy 2.3.5.

```bash
levels=SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/levels
detail=SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail
out=$(mktemp -d) &&
cp "$levels/Levels.py" "$out/" &&
python3 "$out/Levels.py" "$src" &&
OPENBLAS_NUM_THREADS=1 python3 "$detail/boundaries.py" "$src" "$out" &&
python3 - "$out" "$levels" "$detail" <<'PYTHON'
from pathlib import Path
import hashlib, sys
out, levels, detail = map(Path, sys.argv[1:])
manifest = Path("00_AI_NAVIGATION/PUBLIC_EDITION.sha256").read_text(encoding="utf-8")
checks = {line[66:]: line[:64] for line in manifest.splitlines()}
files = [levels / name for name in ("FixedStarts.csv", "Levels.csv", "RepeatedSpans.csv",
                                    "SearchScope.csv", "Singletons.csv", "StarCoverage.csv")]
files.extend([detail / "BoundaryScores.csv", detail / "BoundarySheets.csv"])
for path in files:
    if hashlib.sha256((out / path.name).read_bytes()).hexdigest() != checks[path.as_posix()]:
        raise SystemExit(f"Output differs from the published file: {path.name}")
    print(path.name, "OK")
PYTHON
```

All eight output files matched the [public checksums](PUBLIC_EDITION.sha256) in the release check. This verifies two parts of the studies. The remaining analyses and comparison texts have their own instructions below.

### Full study instructions

| Goal | Inputs | Instructions |
| --- | --- | --- |
| Rebuild the two-join scores from the line records | 01 and 04 | With NumPy installed, run `python3 SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/boundaries.py "$src" "$src/results"`. Compare the two summary CSVs with the [published files](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/). |
| Regenerate the full Boundary and Interior study | 01, 04, 05 | Follow the [ordered commands](../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/Replay.md#source-copies) in a working copy. They include the final file split and checksum verification. |
| Regenerate Grey Mass and its comparison panel | 01, 02, 04, 05 plus external comparison texts | Use the [pinned source manifest](../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/public_inputs.json), [preparation script](../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/prepare.py) and [full command sequence](../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/Replay.md#running-the-package). Online preparation requires network access. The instructions cover offline staging too. |

## Verify the edition and cite the result

Use the [archive checks](PUBLIC_ARCHIVE.md#verifying-this-edition) on a clean checkout before regenerating tables. The [third-party source guide](../THIRD_PARTY_SOURCES.md) covers the Pattern Atlas, historical texts, images, reuse conditions and omitted sources. When reporting a comparison, include the [citation](../CITATION.cff), report title, commit, input versions, environment and which step you completed. Distinguish checking a table from recalculating it from source material.

[Home](../README.md) · [Scope and limitations](../SCIENTIFIC_REASSESSMENT/FINAL_SYNTHESIS/README.md#reading-the-evidence) · [Report a problem](https://github.com/Svedkim/Voynich-research-2026/issues/new)
