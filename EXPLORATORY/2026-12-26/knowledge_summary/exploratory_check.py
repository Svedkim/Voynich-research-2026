import re
import math
from collections import Counter, defaultdict

path = "/workspace/voynich-study4-prep/sources/runbook_src/ZL3b-n.txt"

# Parse ZL3b-n.txt prose lines (P0 / Pt / P*)
folio_meta = {}
lines = []  # list of dicts: folio, quire, section, lang, hand, locus, is_para_start, is_para_end, tokens, seps

cur_folio = None
cur_meta = {}

with open(path, "r", encoding="utf-8", errors="ignore") as f:
    for raw in f:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m_fol = re.match(r"^<(f\d+[rv]\d*)>\s*<!(.*)>", line)
        if m_fol:
            cur_folio = m_fol.group(1)
            meta_str = m_fol.group(2)
            cur_meta = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9]+)", meta_str))
            folio_meta[cur_folio] = cur_meta
            continue
        m_line = re.match(r"^<([^,>]+),([^>]+)>\s*(.*)$", line)
        if not m_line:
            continue
        locus, tag, text = m_line.group(1), m_line.group(2), m_line.group(3)
        # Keep only paragraph prose lines (P0, Pt, etc. - tag has 'P' in second position)
        if "P" not in tag:
            continue
        is_para_start = "<%>" in text or tag.startswith("@") or tag.startswith("*")
        is_para_end = "<$>" in text or tag.startswith("=")
        # Clean inline comments <! ... >, uncertain readings [a:b] -> a, {..} -> strip braces, <...> tags
        clean = re.sub(r"<!.*?>", "", text)
        clean = re.sub(r"<.*?>", "", clean)
        clean = re.sub(r"\[([^:\]]+):[^\]]+\]", r"\1", clean)
        clean = clean.replace("{", "").replace("}", "")
        clean = re.sub(r"@\d+;", "", clean)
        # Split keeping separators '.' and ','
        parts = re.split(r"([.,])", clean)
        tokens = []
        seps = []
        for i in range(0, len(parts), 2):
            tok = re.sub(r"[^a-z]", "", parts[i])
            if tok:
                if tokens and i - 1 >= 0:
                    seps.append(parts[i - 1])
                tokens.append(tok)
        if len(tokens) >= 2:
            lines.append({
                "folio": cur_folio,
                "quire": cur_meta.get("Q", "?"),
                "section": cur_meta.get("I", "?"),
                "lang": cur_meta.get("L", "?"),
                "hand": cur_meta.get("H", "?"),
                "locus": locus,
                "is_para_start": is_para_start,
                "is_para_end": is_para_end,
                "tokens": tokens,
                "seps": seps,  # len == len(tokens) - 1
            })

print(f"Parsed {len(lines)} prose lines across {len(set(l['folio'] for l in lines))} folios.")

# Helper: build facing-char bigram counts from a set of lines (ordinary spaces only)
def build_facing_counts(train_lines):
    c = Counter()
    c_left = Counter()
    c_right = Counter()
    total = 0
    for l in train_lines:
        toks = l["tokens"]
        for a, b in zip(toks, toks[1:]):
            pair = (a[-1], b[0])
            c[pair] += 1
            c_left[a[-1]] += 1
            c_right[b[0]] += 1
            total += 1
    return c, c_left, c_right, total

def pmi_score(pair, c, c_left, c_right, total):
    # log P(x,y) / (P(x)P(y)) with +0.5 smoothing
    x, y = pair
    pxy = (c[(x, y)] + 0.5) / (total + 0.5 * 400)
    px = (c_left[x] + 0.5) / (total + 0.5 * 20)
    py = (c_right[y] + 0.5) / (total + 0.5 * 20)
    return math.log(pxy / (px * py))

# Two-join ordering test (like Boundary & Interior):
# Given a pair of adjacent tokens (a, b) with join (a[-1], b[0]),
# compare P(a[-1]->b[0]) vs reversed pair P(b[-1]->a[0]) using leave-one-quire-out counts.
by_quire = defaultdict(list)
for l in lines:
    by_quire[l["quire"]].append(l)

quires = sorted(by_quire.keys())
quire_counts = {q: build_facing_counts(by_quire[q]) for q in quires}
all_c, all_cl, all_cr, all_tot = build_facing_counts(lines)

def loo_counts(excl_q):
    ec, ecl, ecr, etot = quire_counts[excl_q]
    return (all_c - ec, all_cl - ecl, all_cr - ecr, all_tot - etot)

def score_pair(a, b, counts):
    c, cl, cr, tot = counts
    s_fwd = pmi_score((a[-1], b[0]), c, cl, cr, tot)
    s_rev = pmi_score((b[-1], a[0]), c, cl, cr, tot)
    if abs(s_fwd - s_rev) < 1e-12:
        return 0.5
    return 1.0 if s_fwd > s_rev else 0.0

# 1. Certain (.) vs Uncertain (,) spaces vs Mid-paragraph line turns vs Paragraph breaks
stats = defaultdict(lambda: [0.0, 0])  # sum, n
for q in quires:
    counts = loo_counts(q)
    qlines = by_quire[q]
    for idx, l in enumerate(qlines):
        toks = l["tokens"]
        seps = l["seps"]
        for i, sep in enumerate(seps):
            sc = score_pair(toks[i], toks[i+1], counts)
            key = "certain_space" if sep == "." else "uncertain_space"
            stats[key][0] += sc
            stats[key][1] += 1
        # Line turn to next line on same folio
        if idx + 1 < len(qlines) and qlines[idx + 1]["folio"] == l["folio"]:
            nxt = qlines[idx + 1]
            sc = score_pair(toks[-1], nxt["tokens"][0], counts)
            if l["is_para_end"] or nxt["is_para_start"]:
                key = "paragraph_break"
            else:
                key = "mid_para_line_turn"
            stats[key][0] += sc
            stats[key][1] += 1

print("\n=== 1. TWO-JOIN FACING-CHAR ORDERING (LOO-Quire PMI) ===")
for k in ["certain_space", "uncertain_space", "mid_para_line_turn", "paragraph_break"]:
    s, n = stats[k]
    print(f"  {k:20s}: {100*s/n:6.2f}%  (n={n})")

# Also check certain vs uncertain by Currier A and B
stats_ab = defaultdict(lambda: [0.0, 0])
for q in quires:
    counts = loo_counts(q)
    for l in by_quire[q]:
        if l["lang"] not in ("A", "B"):
            continue
        for i, sep in enumerate(l["seps"]):
            sc = score_pair(l["tokens"][i], l["tokens"][i+1], counts)
            key = (l["lang"], "certain" if sep == "." else "uncertain")
            stats_ab[key][0] += sc
            stats_ab[key][1] += 1
print("\n=== 1b. CERTAIN vs UNCERTAIN BY CURRIER A/B ===")
for k in sorted(stats_ab.keys()):
    s, n = stats_ab[k]
    print(f"  Currier {k[0]} {k[1]:10s}: {100*s/n:6.2f}%  (n={n})")

# 2. Hand 2 Herbal vs Biological controlling for line length!
# Measure two-join facing score on ordinary spaces by (hand, section, line_len_bin)
h2_stats = defaultdict(lambda: [0.0, 0])
sec_stats = defaultdict(lambda: [0.0, 0])
for q in quires:
    counts = loo_counts(q)
    for l in by_quire[q]:
        n_tok = len(l["tokens"])
        lbin = "short(2-6)" if n_tok <= 6 else ("med(7-10)" if n_tok <= 10 else "long(11+)")
        for i in range(len(l["tokens"]) - 1):
            sc = score_pair(l["tokens"][i], l["tokens"][i+1], counts)
            sec_stats[(l["lang"], l["section"])][0] += sc
            sec_stats[(l["lang"], l["section"])][1] += 1
            if l["hand"] == "2" and l["section"] in ("H", "B"):
                h2_stats[(l["section"], lbin)][0] += sc
                h2_stats[(l["section"], lbin)][1] += 1
                h2_stats[(l["section"], "ALL")][0] += sc
                h2_stats[(l["section"], "ALL")][1] += 1

print("\n=== 2. HAND 2 HERBAL (H) vs BIOLOGICAL (B) BY LINE LENGTH ===")
for k in sorted(h2_stats.keys()):
    s, n = h2_stats[k]
    print(f"  H2 sec={k[0]} {k[1]:12s}: {100*s/n:6.2f}%  (n={n})")

print("\n=== 2b. ALL SECTIONS (Lang, Section) ===")
for k, (s, n) in sorted(sec_stats.items()):
    if n >= 200:
        print(f"  Lang={k[0]} Sec={k[1]}: {100*s/n:6.2f}%  (n={n})")

# 3. Vocabulary recurrence across adjacent lines: same paragraph vs across paragraph break vs non-adjacent same folio
same_para_jacc = []
diff_para_jacc = []
nonadj_jacc = []
by_fol = defaultdict(list)
for l in lines:
    by_fol[l["folio"]].append(l)

for fol, flines in by_fol.items():
    sets = [set(l["tokens"]) for l in flines]
    for i in range(len(flines) - 1):
        u = len(sets[i] | sets[i+1])
        if u == 0:
            continue
        j = len(sets[i] & sets[i+1]) / u
        if flines[i]["is_para_end"] or flines[i+1]["is_para_start"]:
            diff_para_jacc.append(j)
        else:
            same_para_jacc.append(j)
        if i + 5 < len(flines):
            u5 = len(sets[i] | sets[i+5])
            if u5 > 0:
                nonadj_jacc.append(len(sets[i] & sets[i+5]) / u5)

print("\n=== 3. ADJACENT-LINE VOCABULARY OVERLAP (Jaccard) ===")
print(f"  Same-paragraph adjacent lines : {100*sum(same_para_jacc)/len(same_para_jacc):.2f}%  (n={len(same_para_jacc)})")
print(f"  Across paragraph break        : {100*sum(diff_para_jacc)/len(diff_para_jacc):.2f}%  (n={len(diff_para_jacc)})")
print(f"  Same folio, 5 lines apart     : {100*sum(nonadj_jacc)/len(nonadj_jacc):.2f}%  (n={len(nonadj_jacc)})")
