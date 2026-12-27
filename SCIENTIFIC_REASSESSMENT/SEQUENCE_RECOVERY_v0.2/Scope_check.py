"""Descriptive scope check using the archived main reading. Python standard library."""
import csv, io, json, zipfile
from pathlib import Path

with zipfile.ZipFile(Path(__file__).with_name("Voynich_Recurrence_Evidence_v0.2.zip")) as z:
    runs = json.loads(z.read("runs/main.json"))
    windows = list(csv.DictReader(io.StringIO(z.read("results/main.tsv").decode()), delimiter="\t"))

for label, groups in [("all", [x["w"] for run in runs for x in run]),
                      ("prose", [x["w"] for run in runs for x in run if not x["c"]])]:
    print(label, len(groups), "usable positions,", len(set(groups)), "distinct strings")

words = {"qokeedy", "qokeey", "qokey", "qokedy"}
variants = set()
for length in [3, 4, 5]:
    total = without = without_all = 0
    for row in windows:
        if row["scope"] != "A" or row["layer"] != "fixed" or int(row["L"]) != length:
            continue
        r, i, t, j = (int(row[key]) for key in ("r", "i", "t", "j"))
        first = [x["w"] for x in runs[r][i:i+length]]
        second = [x["w"] for x in runs[t][j:j+length]]
        total += 1
        without += "qokeedy" not in first + second
        without_all += words.isdisjoint(first + second)
        variants.update(tuple(sorted((a,b))) for a,b in zip(first, second) if a != b)
    print(length, "groups:", total, "pairs,", without, "without qokeedy,", without_all, "without any of the four example strings")
print(len(variants), "distinct unordered pairs of differing strings in eligible matches of 3 to 5 prose groups")
