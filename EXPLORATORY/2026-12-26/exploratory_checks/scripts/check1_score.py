#!/usr/bin/env python3
"""EXPLORATORY check 1: score original and line-reset generator corpora with Study #2 locked T1/T2/T4."""
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
from pathlib import Path

ORIG = Path('/workspace/voynich-study2-prep/corpora_phaseB_2026-12-25')
NEW = Path('/workspace/voynich/exploratory_2026-12-26/corpora')
FAMS = [('markov_char3', ORIG), ('markov_char3__reset', NEW), ('markov_char3__reset_eol', NEW),
        ('naibbe', ORIG), ('naibbe__reset', NEW),
        ('slot_grammar_f3', ORIG),
        ('markov_char2', ORIG), ('markov_char2__reset', NEW), ('markov_char2__reset_eol', NEW),
        ('markov_word2', ORIG), ('markov_word2__reset', NEW), ('markov_word2__reset_noend', NEW)]

def files(base, fam, pool):
    return sorted((base / fam / pool).glob('*.jsonl'), key=lambda p: int(p.stem))

res = {'label': 'EXPLORATORY', 'families': {}}
for pool in STRATA:
    for fam, base in FAMS:
        per_k = [score_corpus(f, pool, 'generator') for f in files(base, fam, pool)]
        res['families'].setdefault(fam, {})[pool] = aggregate_and_band(per_k, pool, 'generator')
        res['families'][fam][pool]['per_k'] = per_k
        a = res['families'][fam][pool]['aggregate']
        print(pool, fam, [round(a[k]['median'], 2) for k in ('T1_whole', 'T1_facing', 'T2_ordinary', 'T2_turn')],
              round(a['T2_ordinary']['median'] - a['T2_turn']['median'], 2),
              [round(a[k]['median'], 3) for k in ('T4_h2', 'T4_sd', 'T4_ttr', 'T4_V')],
              res['families'][fam][pool]['status'], flush=True)
# Voynich line-edge descriptives vs generators (first/last token letters), evaluation arm primary
Path('/workspace/voynich/exploratory_2026-12-26/results/check1_results.json').write_text(json.dumps(res, indent=1, default=str))
