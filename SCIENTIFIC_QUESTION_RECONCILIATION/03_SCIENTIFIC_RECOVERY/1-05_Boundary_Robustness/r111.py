"""Recovery 1-05. Read only the archived Step 4A export and saved results.
Run with Python 3.9+ and the November 19 reproduction ZIP as sole argument.
The all-marker comparisons check the dossier and November audit. Only the
requested first/later split is retrospective. No raw-text detection or fitting.
"""
import hashlib
import io
import json
import math
import sys
from collections import Counter
from zipfile import ZipFile

def compare(a, b, threshold):
    """Pair-specific pooling at 5. Threshold 1 keeps every observed type."""
    x, y = Counter(), Counter()
    for t in sorted(a.keys() | b.keys()):
        k = t if a[t] + b[t] >= threshold else None
        x[k] += a[t]
        y[k] += b[t]
    na, nb = sum(x.values()), sum(y.values())
    total = 0.0
    for k in x:
        p, q = x[k] / na, y[k] / nb
        total += sum(v * math.log2(2 * v / (p + q)) for v in (p, q) if v)
    return total / 2, len(x), x[None], y[None]

def recover(path):
    with ZipFile(path) as archive:
        audit = json.loads(archive.read("audit/package/boundaries/step4a_results.json"))
        bundle = archive.read("audit/native/voynich_step4a_v0.6_bundle.zip")
        with ZipFile(io.BytesIO(bundle)) as native:
            lines = native.read("voynich_step4a_line_records_v0.6.jsonl")
            dossier = native.read("voynich_step4a_positional_dossier_v0.6.json")
        assert lines == archive.read("project_sources/01-voynich_step4a_line_records_v0.6.jsonl")
        assert dossier == archive.read("audit/native/voynich_step4a_positional_dossier_v0.6.json")
    assert hashlib.sha256(lines).hexdigest() == "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b"
    drawing = json.loads(dossier)["drawing_boundaries"]
    refs = {zone: Counter() for zone in ("first", "last", "interior")}
    edges = {group: {"pre": Counter(), "post": Counter()} for group in ("all", "first", "later")}
    counts = Counter()
    for line in lines.splitlines():
        r = json.loads(line)
        w = r["tokens"]
        refs["first"][w[0]] += 1
        refs["last"][w[-1]] += 1
        markers = [b["token_index_after_boundary"] for b in r["drawing_boundaries"]]
        assert markers == sorted(markers)
        counts[len(markers)] += 1
        excluded = set()
        for i, j in enumerate(markers):
            assert 0 < j < len(w)
            excluded.update((j - 1, j))
            for group in ("all", "first" if i == 0 else "later"):
                edges[group]["pre"][w[j - 1]] += 1
                edges[group]["post"][w[j]] += 1
        refs["interior"].update(w[k] for k in range(1, len(w)-1) if k not in excluded)
    assert counts == {0: 3370, 1: 515, 2: 69, 3: 29, 4: 3}
    for key, c in {**refs, **edges["all"]}.items():
        z = audit["zones"][key]
        assert (sum(c.values()), len(c)) == (z["tokens"], z["types"])
    print("ordinal,side,n_edge,types_edge,support,ref,n_ref,jsd_bits,bins,other_edge,other_ref")
    for group, sides in edges.items():
        for side, a in sides.items():
            for threshold, kind in [(5, "pooled"), (1, "full")]:
                for zone, b in refs.items():
                    d, bins, xa, xb = compare(a, b, threshold)
                    if group == "all":
                        k = side + "_vs_" + zone
                        if kind == "pooled":
                            label = "to_uninterrupted_interior" if zone == "interior" else "to_line_" + zone
                            expected = drawing[side + "_drawing_js_divergence"][label]
                            assert abs(expected - audit["reconstructed_historical_js"][k]) < 1e-9
                        else:
                            expected = audit["standard_full_support_js"][k]
                        assert abs(expected - d) < 1e-9
                    print(group, side, sum(a.values()), len(a), kind, zone, sum(b.values()),
                          f"{d:.12f}", bins, xa, xb, sep=",")

if __name__ == "__main__":
    recover(sys.argv[1])
