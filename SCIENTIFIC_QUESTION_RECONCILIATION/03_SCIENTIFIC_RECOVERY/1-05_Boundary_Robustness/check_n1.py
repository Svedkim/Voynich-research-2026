#!/usr/bin/env python3
"""Write n1.csv to stdout from PB.zip, N1 frozen roster, Step4A JSONL, pack TXT.

Only reconstruct the fixed attrition cascade. No scores, resampling or fits.
Run without -O so the source and retained-identity assertions are active.
"""
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile
import csv
import hashlib
import json
import re
import sys


def verified(path, digest):
    data = Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, path
    return data.decode("utf-8")


def raw_exclusions(pack, source, needed):
    """Phase B raw_map and AMBIGUOUS, restricted to the roster's loci."""
    part = pack.split(f"===== BEGIN SOURCE: {source} =====\n")[1]
    lines = iter(part.split(f"\n\n===== END SOURCE: {source} =====")[0].splitlines()[3:])
    excluded = {}
    for line in lines:
        while line.endswith("/"):
            continuation = next(lines)
            assert continuation.startswith("/")
            line = line[:-1].rstrip() + continuation[1:].lstrip()
        match = re.match(r"^<([^>]+)>\s*(.*)$", line)
        if match and (key := match[1].split(",")[0]) in needed:
            excluded[key] = bool(re.search(r",|\[|\?|\{|@\d{3};|<~>", match[2]))
    assert set(excluded) == needed
    return {key for key in excluded if excluded[key]}


def requirements(cases, step4a):
    query = defaultdict(set)
    for line in step4a.splitlines():
        row = json.loads(line)
        if row["locus_type"] in ("P0", "P1"):
            key = f"{row['page_id']}#{row['paragraph_index']}"
            query[key].add(row["locus_id"].split(",")[0])
    required = {}
    for case in cases:
        q = query[case["query_id"]]
        assert q
        xy = set()
        for side in ("X", "Y"):
            ids = case[f"candidate_{side}_occurrence_ids"]
            assert len(ids) == 48
            xy.update(oid.rsplit("@", 1)[0].split(",")[0] for oid in ids)
        required[case["case_id"]] = (q, xy)
    return required


def main(bundle, roster, lines, pack):
    assert __debug__
    assert hashlib.sha256(Path(bundle).read_bytes()).hexdigest() == (
        "33885ae8b6147264ea428be03766343c4ff94bb5e0a77a256027066e51d3f0b2")
    with ZipFile(bundle) as z:
        result = json.loads(z.read("voynich_phaseB_core_robustness_results_v0.4.1.json"))
        ids = json.loads(z.read("voynich_phaseB_stable_target_sets_v0.4.1.json"))["sets"]["N1"]
        metrics = list(csv.DictReader(z.read("voynich_phaseB_view_metrics_v0.4.1.csv").decode().splitlines()))
    pairs = json.loads(verified(roster, "3f2a3ba43ca92780b7454aef3dbb5621bba6f560aca43f9bc3e18f56732fffbd"))["pairs"]
    step = verified(lines, "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b")
    text = verified(pack, "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52")
    needed = requirements([c for p in pairs for c in p["cases"]], step)
    assert len(needed) == 379
    keys = set().union(*(q | xy for q, xy in needed.values()))
    flags = {src: raw_exclusions(text, name, keys)
             for src, name in (("ZL", "ZL3b-n.txt"), ("RF", "RF1b-er.txt"))}
    records = []
    for m in metrics:
        if m["endpoint"] != "N1":
            continue
        src, policy = m["source"], m["policy"]
        view = result["views"][m["view"]]
        ep = view["endpoints"]["N1"]
        sets = ids[src]
        # Both strict views already map every required occurrence. Exclusion
        # retains strict tokenization where available, so only flags can drop IDs.
        assert sets["strict"] == sets["permissive"] == sorted(needed)
        clean = policy == "AMBIGUOUS_LOCUS_EXCLUSION"
        blocked = flags[src] if clean else set()
        after_q = [k for k, (q, _) in needed.items() if not q & blocked]
        kept = sorted(k for k in after_q if not needed[k][1] & blocked)
        assert kept == sets["uncertainty_excluded" if clean else policy.lower()]
        assert sets["stable_across_boundary_policies"] == sets["uncertainty_excluded"]
        assert len(kept) == ep["attrition"]["retained_cases"] == int(m["retained_units"])
        assert ep["executable"] == (m["executable"] == "True")
        assert not ep["executable"] or ep["metric"] == float(m["metric"])
        row = dict(view=m["view"], **view["coverage"], **ep["attrition"],
                   lost_query_first=len(needed)-len(after_q), after_query=len(after_q),
                   lost_candidates_after_query=len(after_q)-len(kept),
                   source_three_policy_intersection=len(sets["uncertainty_excluded"]),
                   executable=ep["executable"], equal_stratum_macro_accuracy=m["metric"] if ep["executable"] else "",
                   ratio_above_half_vs_strict_ZL=m["effect_retention_ratio"],
                   direction_preserved=m["direction_preserved"], practical_scale=m["practical_scale"])
        for level in ("page", "bifolio", "quire", "section_hand"):
            cluster, leave = ep["clusters"][level], ep["leaveout"][level]
            row[level+"_count"] = cluster["clusters"]
            # Raw cluster diagnostics for a non-executable view are not endpoint estimates.
            avg, low, high = (cluster["mean_cluster_effect"], *cluster["bootstrap_ci95"])
            for suffix, value in zip(("_mean", "_lo95", "_hi95"), (avg, low, high)):
                row[level+suffix] = value if ep["executable"] else ""
            for k in ("groups_evaluated", "minimum", "maximum", "fraction_direction_preserved"):
                row[level+"_leaveout_"+k] = leave[k]
        records.append(row)
    assert len(records) == 6
    writer = csv.DictWriter(sys.stdout, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)


if __name__ == "__main__":
    main(*sys.argv[1:])
