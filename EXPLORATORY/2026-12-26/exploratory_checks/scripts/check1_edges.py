#!/usr/bin/env python3
"""EXPLORATORY follow-up: line-edge letter profiles and facing matrices for the check-1 generators,
to see whether the line-reset character Markov reproduces the Voynich line-edge preferences."""
import sys, json, statistics
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
from check3 import facing_matrix, compare, top_pairs
from collections import Counter
from pathlib import Path

ORIG = Path('/workspace/voynich-study2-prep/corpora_phaseB_2026-12-25')
NEW = Path('/workspace/voynich/exploratory_2026-12-26/corpora')

def profile(recs_list):
    first, last, start_first, end_last, within_first = Counter(), Counter(), Counter(), Counter(), Counter()
    for recs in recs_list:
        for r in recs:
            t = r['tokens']
            if not t:
                continue
            start_first[t[0][0]] += 1
            end_last[t[-1][-1]] += 1
            for w in t:
                first[w[0]] += 1; last[w[-1]] += 1
            for w in t[1:]:
                within_first[w[0]] += 1
    def top(c, n=6):
        tot = sum(c.values())
        return [(k, round(100 * v / tot, 1)) for k, v in c.most_common(n)]
    return {'line_initial_letter': top(start_first), 'line_final_letter': top(end_last),
            'all_word_initial': top(first), 'non_line_initial_word_initial': top(within_first), 'all_word_final': top(last)}

out = {}
pool = 'currierB_primary'
v = SC.voynich_records(SC.pool_bifolios(pool, 'full'), 'exploratory_voynich')
out['voynich'] = profile([v])
Mv = facing_matrix([dict(r, order=i) for i, r in enumerate(v)])
for fam, base in [('markov_char3', ORIG), ('markov_char3__reset', NEW), ('naibbe', ORIG), ('naibbe__reset', NEW), ('slot_grammar_f3', ORIG)]:
    files = sorted((base / fam / pool).glob('*.jsonl'), key=lambda p: int(p.stem))
    rl = [SC.comparator_records(f, 'exploratory_comparator') for f in files]
    out[fam] = profile(rl)
    M = Counter()
    for recs in rl:
        M.update(facing_matrix(recs))
    out[fam]['facing_matrix_vs_voynich'] = compare(Mv, M)
    out[fam]['top_facing_pairs'] = top_pairs(M, 8)
for k, d in out.items():
    print('==', k)
    for kk, vv in d.items():
        print('  ', kk, vv if not isinstance(vv, dict) or 'pearson' not in vv else {a: round(b, 3) if isinstance(b, float) else b for a, b in vv.items()})
Path('/workspace/voynich/exploratory_2026-12-26/results/check1_edge_profiles.json').write_text(json.dumps(out, indent=1, default=str))
