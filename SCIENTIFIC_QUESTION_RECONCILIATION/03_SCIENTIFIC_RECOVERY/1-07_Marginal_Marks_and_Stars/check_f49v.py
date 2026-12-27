"""Retrospective record checks. Run python check_f49v.py MRT.zip VP.zip.

Use the archived MRT-1 and Variable Positions evidence ZIPs, in that order.
Only saved tabular and JSON members are read. No image or OCR operations.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
from statistics import median
import sys
from zipfile import ZipFile


def tsv(z, member):
    return list(csv.DictReader(io.StringIO(z.read(member).decode("utf-8-sig")), delimiter="\t"))


def check(mrt, vp):
    rows = tsv(mrt, "f49v_occurrences.tsv")
    assert len(rows) == 26
    for n, row in enumerate(rows, 1):
        assert int(row["entry"]) == int(row["primary_prose_row"]) == n
        assert row["alignment_confidence"] == "high"
        assert row["margin_ZL_locus"] == f"f49v.{2*n-1}"
        assert row["prose_ZL_locus"] == f"f49v.{2*n}"
    advances = json.loads(mrt.read("observed_vertical_advances.json"))
    for track, record in advances.items():
        y = [int(row[track + "_y_body"]) for row in rows]
        dy = [b - a for a, b in zip(y, y[1:])]
        assert dy == record["advances_in_order"]
        assert median(dy) == record["median_all_advances"]
        assert dy[12] == record["row13_to_row14"] == max(dy[1:])
        assert dy[16] == record["row17_to_row18"]
        print(track, "1-2, 13-14, 17-18, median", dy[0], dy[12], dy[16], median(dy))
        if track.startswith("margin"):
            assert dy[0] > dy[12]
            marks = tsv(mrt, "annotations/" + track + ".tsv")
            kept = [r[track + "_id"] for r in rows]
            marks = [m for m in marks if m["id"].startswith(kept[0][0])]
            assert len(marks) == 27 and kept == [m["id"] for i, m in enumerate(marks) if i != 13]
            trace = marks[13]
            assert trace["confidence"] == "low" and int(trace["y_body"]) == 1703
            assert y[12] < 1703 < y[13]
            print("Including", trace["id"], "makes the same marks occupy",
                  [[i + 1 for i, m in enumerate(marks) if m["id"] in kept[s:s+5]] for s in (1, 9, 16)])
        else:
            assert dy[12] == max(dy)
    by_file = {"ZL3b-n.txt": "ZL", "RF1b-e.txt": "RF_reduced",
               "RF1b-er.txt": "RF_extended", "GC2a-n.txt": "v101", "IT2a-n.txt": "Takahashi"}
    signs = tsv(vp, "explore_arch/diagrams/marginal_signs.tsv")
    for source, column in by_file.items():
        readings = [r for r in signs if r["source"] == source and r["stream"] == "f49v:margin"]
        assert len(readings) == 26
        for vp_row, mrt_row in zip(readings, rows):
            assert vp_row["number_within_register"] == mrt_row["entry"]
            assert vp_row["entry"] == mrt_row[column]
        print(source, "in MRT column", column, [r["entry"] for r in readings])
    saved = json.loads(mrt.read("f49v_role_and_offset_comparison.json"))
    scenarios = json.loads(mrt.read("role_scenarios.json"))
    assert len(saved) == 9 and scenarios["prose_line_count"] == 26
    for case in scenarios["scenarios"]:
        starts = case["opening_rows"]
        roles = {i: "O" if i in starts else "C" if i+1 in starts or i == 26 else "I"
                 for i in range(1, 27)}
        for shift in (-1, 0, 1):
            entry, = [r for r in saved if r["case"] == case["name"] and r["shift"] == shift]
            spans = [list(range(s+shift, s+shift+5)) for s in (2, 10, 17)]
            strings = ["".join(roles[i] for i in span) for span in spans]
            unanimous = [i for i, slot in enumerate(zip(*strings), 1) if len(set(slot)) == 1]
            between = [[i for i in starts if a[-1] < i <= b[0]] for a, b in zip(spans, spans[1:])]
            assert entry["windows"] == spans and entry["opening_rows"] == starts
            assert entry["within_window_roles"] == strings
            assert entry["centers_roles"] == [s[1] for s in strings]
            assert entry["unanimous_slots"] == unanimous
            assert entry["unanimous_boundary_slots"] == [i for i in unanimous if strings[0][i-1] != "I"] == []
            assert entry["interval_openings"] == between
            print(starts, shift, strings, unanimous, between)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 3:
        sys.exit("Run python check_f49v.py MRT.zip VP.zip with assertions enabled")
    a, b = map(Path, sys.argv[1:])
    assert hashlib.sha256(a.read_bytes()).hexdigest() == "c2f3e5700cc27a6c8624601d7371c3afb9a8a420ef5bccf455f67a7037b837b3"
    assert hashlib.sha256(b.read_bytes()).hexdigest() == "305eea9824453eea044a52dfe2066633799a25a678fb9790370e5d7ce9358d1c"
    with ZipFile(a) as first, ZipFile(b) as second:
        check(first, second)
