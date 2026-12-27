#!/usr/bin/env python3
"""Study #2 bifolio split. METADATA ONLY: no Target 1-4 score is computed."""
import json, hashlib, random
from collections import defaultdict, Counter

SRC = "/workspace/car_verify/h/INPUTS/voynich_step4a_line_records_v0.6.jsonl"
OUT = "/workspace/voynich-study2-prep/STUDY_02_BIFOLIO_SPLIT_2026-12-24.json"
SEED = 20261224

raw = open(SRC, "rb").read()
src_sha = hashlib.sha256(raw).hexdigest()
assert src_sha == "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b", src_sha
R = [json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()]

def bkey(b):
    q, n = b.split("-")
    return (q, int(n))

sheets = defaultdict(list)
for r in R:
    sheets[r["physical_bifolio"]].append(r)

def pages_of(rows):
    out = []
    for r in rows:
        if r["page_id"] not in out:
            out.append(r["page_id"])
    return out

meta = {}
for b, rows in sheets.items():
    kept = [r for r in rows if r["locus_type"].startswith("P") and r["token_count"] >= 2]
    cur_lines = Counter(str(r["currier_language"]) for r in kept)
    hand_lines = Counter(r["lfd_hand"] for r in kept)
    ill_tok = Counter()
    for r in kept:
        ill_tok[r["illustration_code"]] += r["token_count"]
    labelled = {k: v for k, v in cur_lines.items() if k != "None"}
    cur = max(sorted(labelled), key=lambda k: labelled[k]) if labelled else None
    meta[b] = {
        "bifolio": b,
        "quire_code": sorted({r["quire_code"] for r in rows})[0],
        "pages": pages_of(rows),
        "currier_language": cur,
        "currier_lines": dict(sorted(cur_lines.items())),
        "lfd_hand": max(sorted(hand_lines), key=lambda k: hand_lines[k]),
        "hand_lines": dict(sorted(hand_lines.items())),
        "illustration_code_majority_tokens": max(sorted(ill_tok), key=lambda k: ill_tok[k]),
        "illustration_tokens": dict(sorted(ill_tok.items())),
        "locus_types": dict(sorted(Counter(r["locus_type"] for r in rows).items())),
        "lines_all": len(rows),
        "lines_kept": len(kept),
        "single_token_lines_dropped": [r["locus_id"] for r in rows if r["token_count"] < 2],
        "tokens_kept": sum(r["token_count"] for r in kept),
        "paragraphs_kept": len({(r["page_id"], r["paragraph_index"]) for r in kept}),
    }

f8v_sheet = [b for b, m in meta.items() if "f8v" in m["pages"]]
assert len(f8v_sheet) == 1
f8v_sheet = f8v_sheet[0]

assign = {}
for b, m in meta.items():
    if m["quire_code"] == "T":
        assign[b] = "excluded_quire20"
    elif b == "M-1":
        assign[b] = "excluded_M1"
    elif b == f8v_sheet:
        assign[b] = "excluded_f8v_bifolio"
    elif m["quire_code"] == "M":
        assign[b] = "pool_currierB_primary_nonfocal_quireM"
    elif m["currier_language"] is None:
        assign[b] = "unlabelled_currier_documented"
    elif m["currier_language"] == "B":
        assign[b] = "pool_currierB_strict_holdout_sensitivity_nonM"
    elif m["currier_language"] == "A":
        assign[b] = "pool_currierA_secondary"
    else:
        assign[b] = "unassigned"

def counts(bs):
    return {
        "bifolio_count": len(bs),
        "bifolios": sorted(bs, key=bkey),
        "lines": sum(meta[b]["lines_kept"] for b in bs),
        "tokens": sum(meta[b]["tokens_kept"] for b in bs),
        "paragraphs": sum(meta[b]["paragraphs_kept"] for b in bs),
    }

def split_pool(pool, label):
    """Stratified 50/50 by (lfd_hand, majority illustration code)."""
    strata = defaultdict(list)
    for b in pool:
        strata[(meta[b]["lfd_hand"], meta[b]["illustration_code_majority_tokens"])].append(b)
    cal, ev = [], []
    odd_strata = []
    log = []
    rng = random.Random(SEED)
    for key in sorted(strata):
        members = sorted(strata[key], key=bkey)
        rng.shuffle(members)
        first = "calibration" if len(cal) <= len(ev) else "evaluation"
        for i, b in enumerate(members):
            arm = first if i % 2 == 0 else ("evaluation" if first == "calibration" else "calibration")
            (cal if arm == "calibration" else ev).append(b)
            log.append({"bifolio": b, "stratum": f"hand{key[0]}|{key[1]}", "arm": arm})
        if len(members) % 2 == 1:
            odd_strata.append(f"hand{key[0]}|{key[1]}")
    return {
        "pool": label,
        "pool_counts": counts(pool),
        "stratification": "lfd_hand x majority-token illustration_code; strata sorted; members sorted by bifolio code then shuffled with random.Random(SEED); alternating arms; odd-stratum extra goes to the arm with fewer bifolios so far (tie -> calibration)",
        "odd_strata": odd_strata,
        "calibration": counts(cal),
        "evaluation": counts(ev),
        "assignment_log": sorted(log, key=lambda d: bkey(d["bifolio"])),
    }

groups = defaultdict(list)
for b, g in assign.items():
    groups[g].append(b)

B_primary = groups["pool_currierB_strict_holdout_sensitivity_nonM"]
A_secondary = groups["pool_currierA_secondary"]
Msens = groups["pool_currierB_primary_nonfocal_quireM"]

splits = {
    "currierB_strict_holdout_sensitivity_without_quireM": split_pool(B_primary, "non-Q20 Currier B, Quire M excluded (strict-holdout sensitivity stratum, 9 bifolios)"),
    "currierB_primary_with_nonfocal_quireM": split_pool(B_primary + Msens, "non-Q20 Currier B including non-focal Quire M M-2..M-5 (PRIMARY confirmatory pool, 13 bifolios; locked by Kim 24 December 2026)"),
    "currierA_secondary": split_pool(A_secondary, "non-Q20 Currier A (secondary)"),
}

# Quire M sensitivity split recorded separately (sensitivity only)
splits["nonfocal_quireM_only"] = split_pool(Msens, "non-focal Quire M alone (M-2..M-5), recorded for transparency")

doc = {
    "study": "Study #2 - 4-Target Joint Benchmark on Non-Q20 Quires",
    "file": "STUDY_02_BIFOLIO_SPLIT_2026-12-24.json",
    "created": "2026-12-24",
    "status": "FROZEN SPLIT DRAFT - AWAITING KIM'S SIGN-OFF (new_test_authorized: false)",
    "metadata_only": True,
    "revision": "v2",
    "supersedes": {"file": "_superseded/STUDY_02_BIFOLIO_SPLIT_2026-12-24_v1_a124148b.json", "sha256": "a124148b7435b7f8e116a3da6d565cfb76266ffe9df1a3a86b43976120636990"},
    "kim_decision_2026_12_24": "Primary Currier B pool = 13 bifolios including non-focal Quire M (M-2..M-5, f76-f83), still excluding all of M-1, Q20 and A-1. The 9-bifolio pool without Quire M is the strict-holdout sensitivity stratum. Only labels changed; bifolio membership and arm assignments are identical to v1.",
    "disclosure": "M-2..M-5 contribute 4,999 of 9,762 tokens (about half) of the 13-bifolio primary Currier B pool and are adjacent to mined M-1; both pools are reported.",
    "no_target_scores_computed": True,
    "seed": SEED,
    "input": {
        "path": SRC,
        "sha256": src_sha,
        "records": len(R),
        "fields_used": ["quire_code", "physical_bifolio", "page_id", "locus_id", "locus_type", "currier_language", "lfd_hand", "illustration_code", "paragraph_index", "token_count"],
    },
    "eligibility": {
        "running_paragraph_text": "locus_type begins with 'P' (all 3,986 Step 4A retained lines are P0/P1/Pc/Pr; standalone labels and non-paragraph loci are already absent from Step 4A v0.6)",
        "drop_single_token_lines": True,
        "single_token_lines_in_input": [r["locus_id"] for r in R if r["token_count"] < 2],
    },
    "hard_exclusions_whole_bifolios": {
        "quire20": {"rule": "quire_code == 'T'", "bifolios": sorted(groups["excluded_quire20"], key=bkey), "includes": "f103-f108, f111-f116 (f108r/v on T-6)"},
        "M1": {"rule": "physical_bifolio == 'M-1'", "pages": meta["M-1"]["pages"], "reason": "frozen f75v/f84r and Study 04 junction f84v.14"},
        "f8v_bifolio": {"bifolio": f8v_sheet, "pages": meta[f8v_sheet]["pages"], "reason": "Study 15 X08-X10 site f8v.16"},
    },
    "nonfocal_quire_m_in_primary": {"quire_m_sensitivity": sorted(Msens, key=bkey), "pages": sorted({p for b in Msens for p in meta[b]["pages"]})},
    "unlabelled_currier": {"bifolios": sorted(groups["unlabelled_currier_documented"], key=bkey), "note": "I-1 and J-1 have no Currier label; documented, not in primary or secondary pools. H-2 is Currier A on f58r/f58v with 6 unlabelled lines on f65v; kept in Currier A as a whole sheet, f65v lines flagged."},
    "group_counts": {g: counts(bs) for g, bs in sorted(groups.items())},
    "currierB_limitation_check": {
        "nonQ20_currierB_excluding_all_quireM": counts(B_primary),
        "nonQ20_currierB_including_nonfocal_quireM": counts(B_primary + Msens),
        "nonfocal_quireM": counts(Msens),
    },
    "splits": splits,
    "bifolio_metadata": {b: meta[b] for b in sorted(meta, key=bkey)},
    "bifolio_assignment": {b: assign[b] for b in sorted(assign, key=bkey)},
}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(doc, f, indent=1, sort_keys=True, ensure_ascii=False)
    f.write("\n")
print(hashlib.sha256(open(OUT, "rb").read()).hexdigest(), OUT)
