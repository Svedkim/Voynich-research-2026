#!/usr/bin/env python3
"""EXPLORATORY check 3 (26 Dec 2026): is the facing-letter ordering advantage, and the last-letter x
first-letter matrix across spaces, the same in Currier A and B and across transcriptions?

Readings (all in the repo / pinned Study #2 inputs):
  ZL  : Step 4A v0.6 line records (ZL tokens), Study #2 loader
  IT  : IT2a-n (Takahashi), Study #2 sensitivity loader
  RFr : RF1b-er (reference transcription, reduced), Study #2 sensitivity loader
  RFe : RF1b-e (reference transcription, expanded), Study #2 sensitivity loader
All mapped onto the Step 4A retained-line roster; Currier language from Step 4A metadata.
Scores: Study #2 locked Target 1 (within-line swap test; whole-pair vs facing-letter) and Target 2
(two-join ordinary spaces vs line turns), training = published leave-one-sheet-out within the scored set.
"""
import sys, json, math, hashlib
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
from collections import Counter, defaultdict
from pathlib import Path

PACK = Path('/workspace/voynich-scribe-check/repo/GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt')
OUTD = Path('/workspace/voynich/exploratory_2026-12-26/results')

rows = SC._step4a_rows()
LANG = {r['locus_id']: r.get('currier_language') for r in rows}
QUIRE = {r['locus_id']: r.get('quire_code') for r in rows}
ALL_BIFS = sorted({r['physical_bifolio'] for r in rows})

def load(reading):
    if reading == 'ZL':
        recs = SC.voynich_records(ALL_BIFS, 'exploratory_voynich')
    else:
        recs, log = SC.voynich_reading_records(ALL_BIFS, 'exploratory_voynich', reading)
    for i, r in enumerate(recs):
        r['order'] = i
        r['lang'] = LANG.get(r['locus_id'])
        r['quire'] = QUIRE.get(r['locus_id'])
    return recs

def gc_reading():
    """GC2a-n (v101 alphabet) from the repo corpus pack, tokenized with the Study #2 reading rules."""
    txt = PACK.read_text(encoding='latin-1')
    sec = txt.split('===== BEGIN SOURCE: GC2a-n.txt =====', 1)[1].split('===== END SOURCE: GC2a-n.txt =====', 1)[0]
    rd = {}
    for line in sec.splitlines():
        m = re.match(r'^<([^,>]+),([^>]+)>(.*)$', line)
        if m and m.group(2)[1:].startswith('P'):
            rd[m.group(1) + ',' + m.group(2)] = m.group(3).strip()
    base = SC.voynich_records(ALL_BIFS, 'exploratory_voynich')
    out = []
    for r in base:
        if r['locus_id'] not in rd:
            continue
        toks, marked, ok = SC.reading_line_tokens(rd[r['locus_id']])
        if not ok or len(toks) < 2:
            continue
        out.append(dict(r, tokens=toks, marked=marked, lang=LANG.get(r['locus_id']), quire=QUIRE.get(r['locus_id'])))
    for i, r in enumerate(out):
        r['order'] = i
    return out

import re

def subset(recs, lang=None, exclude_q20=False):
    out = [r for r in recs if (lang is None or r['lang'] == lang) and (not exclude_q20 or r['quire'] != 'Q')]
    return [dict(r, order=i) for i, r in enumerate(out)]

def scores(recs):
    r1 = T1.score_target1(recs, training='published_leave_one_sheet_out')['pooled']
    r2 = T2.score_target2(recs, training='published_leave_one_sheet_out')
    o = r2['kinds']['space']['score_pct']; t = r2['kinds']['turn']['score_pct']
    return {'lines': len(recs), 'T1_swaps': r1['swaps'], 'T1_whole': r1['whole']['pct'], 'T1_facing': r1['facing']['pct'],
            'T1_gap': r1['facing']['pct'] - r1['whole']['pct'],
            'T2_ordinary': o, 'T2_turn': t, 'T2_drop': (o - t) if o is not None and t is not None else None,
            'T2_n_turn': r2['kinds']['turn']['eligible_joins']}

def facing_matrix(recs, kind='space'):
    J = T2._joins(recs)[kind]
    return Counter((j['a'], j['b']) for j in J)

def vec(M, keys):
    n = sum(M.values())
    return [M.get(k, 0) / n if n else 0 for k in keys]

def pearson(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else None

def cosine(x, y):
    d = math.sqrt(sum(a * a for a in x)) * math.sqrt(sum(b * b for b in y))
    return sum(a * b for a, b in zip(x, y)) / d if d else None

def compare(M1, M2):
    keys = sorted(set(M1) | set(M2))
    x, y = vec(M1, keys), vec(M2, keys)
    # also on log frequencies to reduce dominance of the most frequent pairs
    lx, ly = [math.log(a + 1e-4) for a in x], [math.log(b + 1e-4) for b in y]
    return {'cells': len(keys), 'pearson': pearson(x, y), 'pearson_log': pearson(lx, ly), 'cosine': cosine(x, y)}

def top_pairs(M, n=12):
    tot = sum(M.values())
    left = Counter(); right = Counter()
    for (a, b), c in M.items():
        left[a] += c; right[b] += c
    rows = []
    for (a, b), c in M.most_common(n):
        exp = left[a] * right[b] / tot
        rows.append({'pair': a + '|' + b, 'count': c, 'share_pct': round(100 * c / tot, 2),
                     'obs_over_exp': round(c / exp, 2) if exp else None})
    return rows

def assoc_pairs(M, min_count=30, n=10):
    tot = sum(M.values())
    left = Counter(); right = Counter()
    for (a, b), c in M.items():
        left[a] += c; right[b] += c
    rows = []
    for (a, b), c in M.items():
        if c < min_count:
            continue
        exp = left[a] * right[b] / tot
        rows.append((c / exp, a + '|' + b, c))
    rows.sort(reverse=True)
    return {'most_attracted': [{'pair': p, 'count': c, 'obs_over_exp': round(r, 2)} for r, p, c in rows[:n]],
            'most_avoided': [{'pair': p, 'count': c, 'obs_over_exp': round(r, 2)} for r, p, c in rows[-n:][::-1]]}

if __name__ == '__main__':
    res = {'label': 'EXPLORATORY', 'scores': {}, 'matrices': {}, 'comparisons': {}}
    data = {rd: load(rd) for rd in ('ZL', 'IT2a', 'RF1b_reduced', 'RF1b_expanded')}
    data['GC2a_v101'] = gc_reading()
    mats = {}
    for rd, recs in data.items():
        for lang in (None, 'A', 'B'):
            for ex in (False, True):
                key = f"{rd}|{'all' if lang is None else lang}|{'noQ20' if ex else 'allQ'}"
                sub = subset(recs, lang, ex)
                res['scores'][key] = scores(sub)
                mats[key] = facing_matrix(sub, 'space')
                s = res['scores'][key]
                print(f"{key:32s} lines={s['lines']:4d} swaps={s['T1_swaps']:5d} whole={s['T1_whole']:.2f} facing={s['T1_facing']:.2f} "
                      f"gap={s['T1_gap']:.2f} T2ord={s['T2_ordinary']:.2f} T2turn={s['T2_turn'] if s['T2_turn'] is None else round(s['T2_turn'],2)}", flush=True)
    for key, M in mats.items():
        res['matrices'][key] = {'joins': sum(M.values()), 'top_pairs': top_pairs(M), 'associations': assoc_pairs(M)}
    # line-turn matrices for contrast (ZL)
    for lang in (None, 'A', 'B'):
        sub = subset(data['ZL'], lang)
        Mt = facing_matrix(sub, 'turn')
        res['matrices'][f'ZL|{"all" if lang is None else lang}|TURNS'] = {'joins': sum(Mt.values()), 'top_pairs': top_pairs(Mt)}
        res['comparisons'][f'ZL spaces vs ZL turns ({lang})'] = compare(mats[f'ZL|{"all" if lang is None else lang}|allQ'], Mt)
    # A vs B within each reading
    for rd in data:
        for ex in ('allQ', 'noQ20'):
            res['comparisons'][f'{rd}: A vs B ({ex})'] = compare(mats[f'{rd}|A|{ex}'], mats[f'{rd}|B|{ex}'])
    # readings vs ZL, same subset
    for rd in data:
        if rd == 'ZL':
            continue
        for lang in ('all', 'A', 'B'):
            res['comparisons'][f'ZL vs {rd} ({lang})'] = compare(mats[f'ZL|{lang}|allQ'], mats[f'{rd}|{lang}|allQ'])
    for k, v in res['comparisons'].items():
        print(k, {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()})
    (OUTD / 'check3_results.json').write_text(json.dumps(res, indent=1, default=str))
