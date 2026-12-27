#!/usr/bin/env python3
"""Replay the published bounded audits without changing their original scripts.

Only the output directory is retained. The source checkout and native inputs are
linked into a temporary copy of the original workspace layout and remain read-only
inputs to these audit scripts. Python 3.9 or newer is required. The optional image
audit additionally requires Pillow, NumPy, SciPy and the DejaVu Sans fonts.
"""

import argparse
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def parsed_content(path):
    if path.suffix == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    if path.suffix == ".csv":
        with path.open(newline="", encoding="utf-8") as stream:
            return list(csv.DictReader(stream))
    return path.read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", required=True, type=Path)
    parser.add_argument("--pack", required=True, type=Path)
    parser.add_argument("--line-records", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tiffs", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repo = args.repo_root.resolve(strict=True)
    pack = args.pack.resolve(strict=True)
    records = args.line_records.resolve(strict=True)
    source = repo / "SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE"
    if not source.is_dir():
        parser.error("--repo-root must contain the Open Scientific Reconnaissance directory")
    output = args.output.resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("--output must be a new or empty directory")
    output.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("physical", "bounded_audit.py"),
        ("sequences", "audit_prediction.py"),
        ("sequences", "audit_herbal.py"),
        ("zodiac", "verify_zodiac.py"),
    ]
    if args.tiffs is not None:
        args.tiffs = args.tiffs.resolve(strict=True)
        if not args.tiffs.is_dir():
            parser.error("--tiffs must be a directory of canonical numbered TIFF files")
        jobs.append(("physical", "original_image_audit.py"))
    checks = []
    with tempfile.TemporaryDirectory(prefix="voynich_reassessment_") as temporary:
        workspace = Path(temporary)
        project = workspace / "project_sources"
        project.mkdir()
        (project / "04-voynich_transliteration_corpus_pack_v1.txt").symlink_to(pack)
        (project / "01-voynich_step4a_line_records_v0.6.jsonl").symlink_to(records)
        assessment = workspace / "v9_reassessment"
        (assessment / "source").mkdir(parents=True)
        (assessment / "source/repo").symlink_to(repo, target_is_directory=True)
        for owner in {owner for owner, _ in jobs}:
            (assessment / "agents" / owner).mkdir(parents=True)
        (assessment / "agents/physical/source").symlink_to(source, target_is_directory=True)
        if args.tiffs is not None:
            (assessment / "originals").symlink_to(args.tiffs, target_is_directory=True)
        for owner, script in jobs:
            staged = assessment / "agents" / owner / script
            shutil.copyfile(here / "scripts" / script, staged)
            result = subprocess.run(
                [sys.executable, str(staged)], cwd=workspace,
                text=True, capture_output=True, check=False,
            )
            destination = output / owner
            destination.mkdir(exist_ok=True)
            (destination / (script + ".log")).write_text(
                result.stdout + result.stderr, encoding="utf-8"
            )
            if result.returncode:
                print(result.stdout + result.stderr, file=sys.stderr)
                raise SystemExit(f"Audit failed: {script}; see the output log")
            print(f"Completed {script}", flush=True)
        for owner in {owner for owner, _ in jobs}:
            staged = assessment / "agents" / owner
            for file in staged.rglob("*"):
                if not file.is_file() or file.name.endswith(".py"):
                    continue
                # Do not traverse or export the linked source directory.
                relative = file.relative_to(staged)
                if relative.parts[0] == "source":
                    continue
                destination = output / owner / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(file, destination)
                expected_relative = relative
                if relative.parts[0] == "original_checks":
                    expected_relative = Path(*relative.parts[1:])
                expected = here / owner / expected_relative
                if expected.is_file():
                    same = parsed_content(file) == parsed_content(expected)
                    checks.append({"output": str(Path(owner) / relative),
                                   "matches_published_content": same})
    summary = {"completed_audits": [script for _, script in jobs],
               "published_output_checks": checks,
               "all_published_outputs_match": all(row["matches_published_content"] for row in checks)}
    (output / "replay_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    if not checks or not summary["all_published_outputs_match"]:
        raise SystemExit("A replayed output differs from the publication; inspect replay_summary.json")
    print(f"Verified {len(checks)} published output files. Results: {output}")


if __name__ == "__main__":
    main()
