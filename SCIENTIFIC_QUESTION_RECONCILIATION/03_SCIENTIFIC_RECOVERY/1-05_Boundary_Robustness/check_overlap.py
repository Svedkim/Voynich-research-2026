"""Recover r120 roster intersections and paired descriptive summaries. Python 3.10+.

Usage: python check_overlap.py BND1.zip BND3.zip BND4O.zip BND4S.zip step4a.jsonl step4b.csv
Append --pairs to send a CSV of the matched target IDs and their values to stdout.
No fits, rematching, significance tests or changes to source files.
"""
import argparse
import csv
import hashlib
import io
import itertools
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean
import sys
from zipfile import ZipFile


@dataclass
class Target:
    name: str
    locus: str
    k: int             # number of tokens before the marker
    bifolio: str
    superiority: float
    controls: dict     # control locus -> score at the corresponding position


def check_hash(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected SHA-256 for {path}")


def read_study(study, path):
    """Use the saved target summaries. Check them against all original mappings."""
    opening = study in ("BND3", "BND4O")
    prefix = {"BND1": "voynich_BND1_", "BND3": "voynich_BND3_LO1_",
              "BND4O": "primary_execution/voynich_BND4O_",
              "BND4S": "BND4S_v0.1/primary_execution/voynich_BND4S_"}[study]
    with ZipFile(path) as archive:
        def rows(file):
            data = archive.read(prefix + file + ".csv").decode("utf-8-sig")
            return list(csv.DictReader(io.StringIO(data)))

        if study == "BND3":
            targets = rows("target_results_v0.1")
            mappings = rows("primary_roster_v0.1_FROZEN")
            external = {r["row_id"]: float(r["predicted_LO1_open_probability"])
                        for r in rows("external_row_scores_v0.1")}
        else:
            targets = rows("target_scores_v0.1")
            mappings = rows("mapping_scores_v0.1")

    key = "target_key" if study == "BND4O" else "target_id"
    by_id = defaultdict(list)
    for r in mappings:
        by_id[r[key]].append(r)
    assert len(by_id) == len(targets) and set(by_id) == {r[key] for r in targets}
    result = []
    for row in targets:
        name = row[key]
        controls = {}
        for r in by_id[name]:
            if opening:
                if study == "BND3":
                    tid, cid = name, r["control_id"]
                    t, c = external[tid], external[cid]
                else:
                    tid, cid = r["target_row_id"], r["control_row_id"]
                    t, c = float(r["target_score"]), float(r["control_score"])
                locus, k = tid.rsplit("@", 1)
                clocus, ck = cid.rsplit("@", 1)
            else:
                locus, k = r["target_locus_id"], r["target_token_ordinal"]
                clocus, ck = r["control_locus_id"], r["control_token_ordinal"]
                t, c = float(r["target_stop_score"]), float(r["control_stop_score"])
            assert t == float(row["target_score" if opening else "target_stop_score"])
            assert k == ck and clocus not in controls
            assert r["physical_bifolio"] == row["physical_bifolio"]
            controls[clocus] = c
        assert len(controls) == int(row["control_count" if opening else "control_pool_size"])
        value = float(row["matched_superiority" if opening else "target_matched_superiority"])
        assert abs(value - mean((t > c) + 0.5 * (t == c) for c in controls.values())) < 1e-12
        result.append(Target(name, locus, int(k), row["physical_bifolio"], value, controls))
    return result


def paired(first, later, label, records, valid, writer):
    first_by_line = {t.locus: t for t in first}
    assert len(first_by_line) == len(first)
    def scores(rows):
        return {(c, t.k): v for t in rows for c, v in t.controls.items()}
    a, b = scores(first), scores(later)
    common = set(a) & set(b)
    assert all(a[key] == b[key] for key in common)
    print(label, "identical shared control scores across full rosters", len(common), file=sys.stderr)
    groups = defaultdict(list)
    same = 0
    for y in later:
        if y.locus not in first_by_line:
            assert label == "OPEN" and y.locus == "f29v.8,+P0"
            assert records[y.locus]["tokens"][4] == "chcti" and valid["chcti"] == "False"
            print(label, "no first score for", y.name, file=sys.stderr)
            continue
        x = first_by_line[y.locus]
        assert x.k < y.k and x.bifolio == y.bifolio
        groups[y.bifolio].append((x, y))
        same += x.controls.keys() == y.controls.keys()
        for u, v in ((x, y), (y, x)):
            for c in u.controls.keys() - v.controls.keys():
                assert label == "OPEN" and valid[records[c]["tokens"][v.k]] == "False"
        if writer:
            writer.writerow([label, y.bifolio, x.name, y.name, len(x.controls), len(y.controls),
                             len(x.controls.keys() & y.controls.keys()),
                             x.superiority, y.superiority, y.superiority - x.superiority])
    pairs = [p for group in groups.values() for p in group]
    print(label, "pairs, lines, bifolios, same control-locus sets",
          len(pairs), len({x.locus for x, y in pairs}), len(groups), same, file=sys.stderr)
    for side in (0, 1):
        unique = {pair[side].name: pair[side] for pair in pairs}
        print("first" if not side else "later", "mappings, distinct control tokens",
              sum(len(t.controls) for t in unique.values()), len(scores(unique.values())),
              file=sys.stderr)
    # MECH1-T1 full-25 secondary for OPEN. Same arithmetic applied retrospectively to STOP.
    by_block = []
    for group in groups.values():
        by_line = defaultdict(list)
        for x, y in group:
            by_line[x.locus].append(y.superiority)
        contrasts = []
        for locus, later_values in by_line.items():
            initial = first_by_line[locus].superiority
            subsequent = mean(later_values)
            contrasts.append((initial, subsequent, subsequent - initial))
        by_block.append(tuple(map(mean, zip(*contrasts))))
    first_mean, later_mean, contrast = map(mean, zip(*by_block))
    print("first, later, later minus first", first_mean, later_mean, contrast, file=sys.stderr)
    if label == "OPEN":
        # MECH1_T1_results_v0.1 / secondary_nondecision
        # full_25_line_equal_bifolio_later_minus_first_matched_superiority
        assert abs(contrast - (-0.10584415584415585)) < 1e-12


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    names = ("BND1", "BND3", "BND4O", "BND4S")
    for name in (*names, "step4a", "step4b"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--pairs", action="store_true")
    args = parser.parse_args()
    # The OPEN archives are also identified by the MECH1-T1 frozen preregistration.
    check_hash(args.BND3, "cb1b60082ded9b49ddce056c73e0109446bcc710a8024bc9b3c4ef37a1f34d80")
    check_hash(args.BND4O, "3489a7e096d5928546759c20b121c004d7751c8950b702c7d4757e0b0f389dca")
    check_hash(args.BND1, "9ce7860a5928be08ca68c02dd0931b1bdc24bfbd00cc6a85a1d690f88b3f61de")
    check_hash(args.BND4S, "888f29db9d8be4850ee31f0aff1e09c95c81d488943353c0af973bc17c091ca7")
    studies = {s: read_study(s, getattr(args, s)) for s in names}
    check_hash(args.step4a, "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b")
    check_hash(args.step4b, "d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a")
    wanted = {locus for rows in studies.values() for t in rows for locus in (t.locus, *t.controls)}
    with args.step4a.open(encoding="utf-8") as f:
        records = {r["locus_id"]: r for r in map(json.loads, f) if r["locus_id"] in wanted}
    with args.step4b.open(encoding="utf-8-sig") as f:
        valid = {r["token"]: r["three_layer_valid"] for r in csv.DictReader(f)}
    footprints = {}
    for name, rows in studies.items():
        for t in rows:
            record = records[t.locus]
            markers = [b["token_index_after_boundary"] for b in record["drawing_boundaries"]
                       if b["marker"] == "<->"]
            order = markers.index(t.k) + 1
            if name in ("BND1", "BND3"):
                assert order == 1
            else:
                assert order in (2, 3) and f"::b{order}::" in t.name
            assert all(records[c]["currier_language"] == record["currier_language"]
                       for c in t.controls)
        footprints[name] = ({t.locus for t in rows}, {(t.locus, t.k) for t in rows},
                            {t.bifolio for t in rows})
        print(name, "lines, events, bifolios", *map(len, footprints[name]), file=sys.stderr)
    for a, b in itertools.combinations(names, 2):
        print(a, b, "intersection", *(len(x & y) for x, y in zip(footprints[a], footprints[b])),
              file=sys.stderr)
    writer = csv.writer(sys.stdout, lineterminator="\n") if args.pairs else None
    if writer:
        writer.writerow(["side", "bifolio", "first_id", "later_id", "first_controls",
                         "later_controls", "shared_control_loci", "first", "later", "later_minus_first"])
    paired(studies["BND3"], studies["BND4O"], "OPEN", records, valid, writer)
    paired(studies["BND1"], studies["BND4S"], "STOP", records, valid, writer)


if __name__ == "__main__":
    main()
