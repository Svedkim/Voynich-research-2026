#!/usr/bin/env python3
"""EXPLORATORY check 1 (26 Dec 2026): line-resetting versions of Study #2 generators.

Originals (Study #2): markov_char2/char3 generate one free-running character stream (words split at
spaces) laid onto the stratum layout; markov_word2 generates one flat token stream (</s> restarts from
<s>) laid onto the layout; naibbe concatenates ciphertext tokens and lays them onto the layout.

Line-reset versions: every template line is generated independently, starting from the generator's
start state, with exactly the template line's token count. Lines are then written with the SAME
layout metadata (bifolio, arm, page, paragraph, line_in_paragraph, turn_ok) as the originals.

Variants:
  reset      : state reset at each line start; generation otherwise unchanged.
  reset_eol  : (char models only) additionally, when the line's last token is complete the generator
               keeps drawing until it emits the line-end space, so the end-of-line context is consumed
               exactly as in training ('... token SPACE' at every line end).
  reset_noend: (word2 only) the </s> symbol is never emitted inside a line; each line is a pure
               bigram chain from <s>.
slot_grammar_f3 (dependent_slot) draws each token from (rz_group, position class) only and carries no
state across tokens or lines, so it is already line-independent; it is scored as the original.
"""
import sys, os, json, random, hashlib
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
import s2_markov_baselines as MK
import s2_naibbe_wrapper as NB
import s2_voynich_calibration as V
from pathlib import Path

OUT = Path('/workspace/voynich/exploratory_2026-12-26/corpora')
ORIG = Path('/workspace/voynich-study2-prep/corpora_phaseB_2026-12-25')
POOLS = STRATA
K = 20

def template_lines(pool):
    t = C.layout_template(pool, 'full')
    out = []
    for b in t['bifolios']:
        for p in b['pages']:
            for l in p:
                out.append((b, l))
    return out

def rec(b, l, toks):
    return {'bifolio': b['bifolio'], 'arm': b['arm'], 'page': l['page'], 'paragraph': l['paragraph'],
            'line_in_paragraph': l['line_in_paragraph'], 'turn_ok': l['turn_ok'], 'tokens': list(toks),
            'rz_group': l.get('rz_group')}

def gen_char_line(model, rng, n, eol):
    order = model['order']; alpha = model['alphabet']; counts = model['counts']
    hist = (MK.START,) * (order - 1)
    out = []; cur = ''
    while True:
        c = counts.get(hist)
        w = [((c[a] if c else 0) + 1) for a in alpha]
        ch = rng.choices(alpha, weights=w)[0]
        hist = (hist + (ch,))[-(order - 1):]
        if ch == MK.SPACE:
            if cur:
                out.append(cur); cur = ''
                if len(out) == n:
                    return out
        else:
            if len(out) < n:
                cur += ch
            elif eol:
                pass  # drawing the tail of the last token until the line-end space

def gen_word_line(model, rng, n, allow_end):
    vocab = model['vocab']; counts = model['counts']
    choices = vocab + [MK.END] if allow_end else vocab
    out = []; prev = MK.START
    while len(out) < n:
        c = counts.get(prev)
        w = [((c[a] if c else 0) + 1) for a in choices]
        t = rng.choices(choices, weights=w)[0]
        if t == MK.END:
            prev = MK.START; continue
        out.append(t); prev = t
    return out

class NaibbeLines:
    def __init__(self, seed):
        self.m = NB.load_module()
        random.seed(seed)
        self.m.ambiguity_retries = 0
        self.plain = []
        with open(NB.PINS['plaintext'][0], 'r', encoding='utf-8') as fin:
            for line in fin:
                cl = self.m.clean_line(line)
                if cl:
                    self.plain.append(cl)
        self.i = 0
    def line(self, n):
        out = []
        while len(out) < n:
            cl = self.plain[self.i % len(self.plain)]; self.i += 1
            out += self.m.encrypt_naibbe(cl, self.m.naibbe_tables, self.m.placeholder_to_glyph,
                                         use_78=self.m.USE_78_CARD_DECK, pre_plaintext_file=None)
        return out[:n]

def build(fam, variant, pool, k):
    seed = C.BASE_SEED + k
    tl = template_lines(pool)
    recs = []
    if fam.startswith('markov_char'):
        order = int(fam[-1])
        model = MK.fit_char(V.calibration_tokens(pool), order)
        rng = random.Random(seed)
        for b, l in tl:
            recs.append(rec(b, l, gen_char_line(model, rng, l['n_tokens'], eol=(variant == 'reset_eol'))))
    elif fam == 'markov_word2':
        model = MK.fit_word(V.calibration_tokens(pool))
        rng = random.Random(seed)
        for b, l in tl:
            recs.append(rec(b, l, gen_word_line(model, rng, l['n_tokens'], allow_end=(variant != 'reset_noend'))))
    elif fam == 'naibbe':
        nb = NaibbeLines(seed)
        for b, l in tl:
            recs.append(rec(b, l, nb.line(l['n_tokens'])))
    else:
        raise ValueError(fam)
    return recs

def layout_check(recs, orig_path):
    o = C.read_corpus(orig_path)
    keys = ('bifolio', 'arm', 'page', 'paragraph', 'line_in_paragraph', 'turn_ok')
    assert len(o) == len(recs)
    return all(all(a[k] == b[k] for k in keys) and len(a['tokens']) == len(b['tokens']) for a, b in zip(o, recs))

if __name__ == '__main__':
    jobs = [('markov_char3', 'reset'), ('markov_char3', 'reset_eol'),
            ('markov_char2', 'reset'), ('markov_char2', 'reset_eol'),
            ('markov_word2', 'reset'), ('markov_word2', 'reset_noend'),
            ('naibbe', 'reset')]
    manifest = {}
    for fam, variant in jobs:
        label = f'{fam}__{variant}'
        for pool in POOLS:
            d = OUT / label / pool
            d.mkdir(parents=True, exist_ok=True)
            for k in range(K):
                recs = build(fam, variant, pool, k)
                ok = layout_check(recs, ORIG / fam / pool / f'{k}.jsonl')
                assert ok, (label, pool, k)
                C.write_corpus(d / f'{k}.jsonl', recs)
            print(label, pool, 'written; layout identical to original: True', flush=True)
        manifest[label] = {'family': fam, 'variant': variant, 'K': K}
    (OUT / 'manifest_check1.json').write_text(json.dumps(manifest, indent=1))
