"""Read saved 19 Nov forensic tables only. No predictor, split or resampling.
python3 check_loss.py FORENSIC_ZIP [--csv]
With --csv, print the complete existing C vs B sheet comparison to stdout.
Without it, check loss.csv beside this script and print the decomposition.
"""
import csv
from io import StringIO
from math import isclose
from pathlib import Path
from statistics import mean
import sys
from zipfile import ZipFile

if not __debug__ or len(sys.argv) not in (2, 3) or sys.argv[2:] not in ([], ["--csv"]):
    raise SystemExit(__doc__)

with ZipFile(sys.argv[1]) as z:
    def table(name):
        return list(csv.DictReader(StringIO(z.read("tables/" + name + ".csv").decode("utf-8-sig"))))

    parts = table("probability_parts_by_bifolio")
    summary = {(r["representation"], r["comparison"], r["component"]): r
               for r in table("probability_parts_summary")}
    halves = {(r["representation"], r["physical_bifolio"], r["half"]): r
              for r in table("stretch_halves")}
    sheets = {(r["representation"], r["physical_bifolio"]): r for r in table("bifolios")}
    inside = {(r["representation"], r["physical_bifolio"]): r for r in table("positions")
              if r["event_position"] == "inside_letter"}

def check(a, b):
    assert isclose(float(a), float(b), rel_tol=1e-10, abs_tol=1e-8), (a, b)

columns = ["onset", "word_boundary_binary", "which_letter", "original_total"]
detail = StringIO()
writer = csv.writer(detail, lineterminator="\n")
writer.writerow(["representation", "bifolio", "events", "onset_n", "space_n", "inside_letter_n",
                 "onset_bits", "actual_space_bits", "continuation_at_letter_bits", "binary_bits",
                 "conditional_identity_bits", "total_bits", "total_bpc",
                 "first_n", "first_bpc", "second_n", "second_bpc"])
diagnostics = []
for rep, n in [("primary", 72026), ("raw_zl", 30297), ("it", 71572)]:
    for pair in ["Cminus-B", "C-Cminus", "C-B"]:
        rows = [r for r in parts if (r["representation"], r["comparison"]) == (rep, pair)]
        assert len(rows) == len(set(r["group"] for r in rows)) == 15
        assert sum(int(r["events"]) for r in rows) == n
        means = []
        for col in columns:
            avg = mean(float(r[col]) / int(r["events"]) for r in rows)
            check(avg, summary[rep, pair, col]["equal_bifolio_bpc"])
            means.append(round(avg, 9))
        diagnostics.append((rep, pair, means))
    # rows here are the C vs B forecasts from the same scored material.
    for r in rows:
        key = rep, r["group"]
        first, second = (halves[key + (h,)] for h in ["first", "second"])
        counts = [int(r[k]) for k in ["onset_n", "space_n", "continuation_letter_n"]]
        onset, binary, identity, total = (float(r[k]) for k in columns)
        space, more = float(r["space_at_actual_space"]), float(r["continue_at_actual_letter"])
        assert sum(counts) == int(first["events"]) + int(second["events"]) == int(r["events"])
        check(space + more, binary)
        check(more + identity, inside[key]["bits_C_B"])
        check(onset + binary + identity, total)
        check(float(first["bits_C_B"]) + float(second["bits_C_B"]), total)
        check(total / sum(counts), sheets[key]["bpc_C_B"])
        writer.writerow([*key, sum(counts), *counts, onset, space, more, binary, identity, total,
                         sheets[key]["bpc_C_B"], first["events"], first["bpc_C_B"],
                         second["events"], second["bpc_C_B"]])
    if rep == "primary":
        assert all(float(inside[rep, r["group"]]["bits_C_B"]) > 0 for r in rows)
        losses = [r for r in rows if float(r["original_total"]) < 0]
        assert {r["group"] for r in losses} == {"T-1", "T-3", "M-5"}
        assert all(float(r["original_total"]) * float(r["which_letter"]) > 0 for r in rows)
        diagnostics.append(("Losses, events and total bits", sum(int(r["events"]) for r in losses),
                            sum(float(r["original_total"]) for r in losses)))
        diagnostics.append(("Conditional identity per interior letter",
                            mean(float(r["which_letter"]) / int(r["continuation_letter_n"]) for r in rows)))
if sys.argv[2:]:
    sys.stdout.write(detail.getvalue())
else:
    assert detail.getvalue() == Path(__file__).with_name("loss.csv").read_text(encoding="utf-8")
    for item in diagnostics:
        print(*item)
