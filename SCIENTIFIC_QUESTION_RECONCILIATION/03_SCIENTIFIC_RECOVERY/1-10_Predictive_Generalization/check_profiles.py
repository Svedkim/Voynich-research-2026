"""Read existing forensic tables only. No pickles, fit, predictions or new tests."""
import csv
from collections import Counter
import io
import json
from statistics import median
import sys
from zipfile import ZipFile

if len(sys.argv) != 2 or not __debug__:
    raise SystemExit('python3 check_profiles.py FORENSIC_TABLES_AND_CODE.zip')

with ZipFile(sys.argv[1]) as z:
    def rows(name):
        data = io.StringIO(z.read("tables/" + name).decode("utf-8-sig"))
        return list(csv.DictReader(data, delimiter="\t" if name.endswith(".tsv") else ","))

    pages = rows("profile_page_roster.tsv")
    cells = rows("profile_cells.tsv")
    variation = rows("profile_variation.tsv")
    winners = rows("terminal_winner_labels.csv")
    states = rows("primary_segment_states.csv")
    summary = json.loads(z.read("tables/profile_summary.json"))

assert Counter(p["partition"] for p in pages) == {"training":104, "development":42}
assert Counter(p["currier_language"] for p in pages) == {"A":94, "B":43, "UNKNOWN":9}
assert sum(int(p["scored_characters"]) for p in pages) == 128153 == summary["n_total_events"]
labels = ("currier_language", "lfd_hand", "illustration_code")

def group(row, prefix=""):
    return tuple(row[prefix + k] for k in labels)

for minimum in (0, 1000):
    selected = [p for p in pages if int(p["scored_characters"]) >= minimum]
    n = len(selected)
    print("support", minimum, n, len({p["bifolio"] for p in selected}),
          sum(int(p["scored_characters"]) for p in selected))
    assert n == (33 if minimum else 146)
    # Extract archived variance fractions. The saved cell examples omit most columns.
    for v in variation:
        if int(v["n_pages"]) != n or v["role"] != "both":
            continue
        assert int(v["cells"]) == 349
        if v["annotation"] == "all three":
            assert int(v["categories"]) == len({group(p) for p in selected})
        print(v["annotation"], v["categories"], v["between_fraction"])
for code in ("A","B"):
    selected = [x for x in cells if x["currier_language"] == code and (x["slot"], x["target"]) == ("e","d")]
    print(code, "e to d", sum(int(x["events"]) for x in selected),
          sum(int(x["opportunities"]) for x in selected), median(float(x["stored_ratio"]) for x in selected))
assert len(states) == len(winners) == 68
assert [sum(int(s[k]) for s in states) for k in
        ("committed_words","C_unique_leader_changes","C_comparable_pairs")] == [11381,977,11313]
print("median effective counts", [median(float(s["C_"+k+"_effective"]) for s in states)
                                  for k in ("first","last")])
last = [s for s in winners if s["last_segment_on_page"] == "1"]
assert len(last) == len({s["target_page"] for s in last}) == 58
assert all(group(s, "winner_") == group(pages[int(s["winner_index"])]) for s in last)
supported = {group(p) for p in pages}
assert sum(group(s,"target_") in supported for s in last) == 51
assert [sum(s["target_"+k] == s["winner_"+k] for s in last) for k in labels] == [56,42,48]
assert sum(group(s, "target_") == group(s, "winner_") for s in last) == 39
assert sum(s["winner_currier_language"] == "UNKNOWN" for s in last) == 2
print("58 terminal pages, Currier 56, hand 42, section 48, joint 39/51 supported")
