#!/usr/bin/env python3
"""EXPLORATORY check 2 (26 Dec 2026): medieval prose reformatted so every line is one short independent
entry/sentence.

Layout: the Study #2 full-pool templates have 540-1482 lines, more than the recipe books have sentences,
so a purpose-built layout is used for ALL check-2 corpora (sentence-line and flowed alike):
  * 12 pages x 24 lines = 288 lines per corpus; pages 0-5 = calibration arm, pages 6-11 = evaluation arm;
  * paragraphs of 6 lines (the Voynich median), 4 paragraphs per page; turn_ok = same paragraph, not its first line;
  * each bifolio = one page.
Units: sentences split at . ; : ! ? (recipe variants: one recipe paragraph per line). Units < 2 tokens dropped.
Sentence-line corpora: line i = unit i (reading order).
Flowed control corpora: the same units joined into one token stream and cut into lines of the Voynich
line lengths (the Study #2 currierB_primary template line lengths, in order, repeated), so line breaks
ignore sentence boundaries, as in Study #2's original layout.
Corpora are disjoint consecutive chunks; K_eff = floor(available / needed).
"""
import sys, re, json, html, zipfile, statistics, unicodedata
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/voynich/exploratory_2026-12-26/scripts')
from s2lib import *
import s2_comparators_f1 as F1
from pathlib import Path

OUT = Path('/workspace/voynich/exploratory_2026-12-26/corpora_check2')
SENT = re.compile(r'(?<=[.;:!?])\s+')
PAGES, LINES_PER_PAGE, PAR_LEN = 12, 24, 6
N_LINES = PAGES * LINES_PER_PAGE

def dip_tokens_of_words(words):
    toks = []
    for w in words:
        pieces, cur = [], ''
        for ch in w:
            if unicodedata.category(ch) == 'Mn' or ch == '_' or ch.isalnum():
                cur += ch
            else:
                if cur:
                    pieces.append(cur)
                cur = ''
        if cur:
            pieces.append(cur)
        for piece in pieces:
            if not any(c != '_' for c in piece):
                continue
            t = F1.diplomatic_token(piece)
            if t:
                toks.append(t)
    return toks

def split_keep(text):
    return [s for s in SENT.split(text) if s.strip()]

def cury_units(recipe=False):
    t = F1._pin('forme_of_cury').read_text(encoding='utf-8')
    body = F1._between(t, 'FOR TO MAKE GRONDEN BENES [1]. I.', '[1]XPLICIT.')
    paras = [re.sub(r'\[[^\]]*\]', ' ', q) for q in re.split(r'\n\s*\n', body.strip())
             if not re.match(r'^\s*\[\d+\]', q) and not q.isupper()]
    units = []
    for q in paras:
        q = q.replace('\n', ' ')
        parts = [q] if recipe else split_keep(q)
        units += [C.tokenize_normalized(s) for s in parts]
    return units

def viandier_units(recipe=False):
    v = F1._pin('viandier').read_text(encoding='utf-8')
    body = re.sub(r'\(Page \d+\)', ' ', F1._between(v, 'commence le traictie de ce liure', 'Cy finist le liure de cuysine'))
    if recipe:
        paras = [q.replace('\n', ' ') for q in re.split(r'\n\s*\n', body.strip()) if q.strip()]
        return [C.tokenize_normalized(q) for q in paras]
    return [C.tokenize_normalized(s) for s in split_keep(body.replace('\n', ' '))]

def cremma_units(diplomatic=True):
    z = zipfile.ZipFile(F1._pin('cremma'))
    names = sorted(n for n in z.namelist() if '/data/' in n and n.endswith('.xml')
                   and not n.endswith('.chocomufin.xml'))
    by_ms, order = {}, []
    for n in names:
        ms = n.split('/')[-2]
        if ms not in by_ms:
            by_ms[ms] = ''; order.append(ms)
        x = z.read(n).decode('utf-8', 'replace')
        lines = [' '.join(html.unescape(c) for c in re.findall(r'CONTENT="([^"]*)"', m.group(0)))
                 for m in re.finditer(r'<TextLine\b.*?</TextLine>', x, re.S)]
        for ln in lines:
            ln = ln.rstrip()
            if ln.endswith('-') or ln.endswith('\u00ac'):
                by_ms[ms] += ln[:-1].rstrip()
            else:
                by_ms[ms] += ln + ' '
    units = []
    for ms in order:
        for s in split_keep(by_ms[ms]):
            units.append(dip_tokens_of_words(s.split()) if diplomatic else C.tokenize_normalized(s))
    return units

def faust_units():
    body = F1.faust_play_text(F1._pin('faust'))
    return [C.tokenize_normalized(s) for s in split_keep(body.replace('\n', ' '))]

def slots():
    out = []
    for p in range(PAGES):
        for i in range(LINES_PER_PAGE):
            par = i // PAR_LEN
            out.append({'bifolio': f'P{p}', 'arm': 'calibration' if p < PAGES // 2 else 'evaluation',
                        'page': f'P{p}', 'paragraph': par, 'line_in_paragraph': i % PAR_LEN,
                        'turn_ok': (i % PAR_LEN) != 0 and i != 0})
    return out

SLOTS = slots()

def voynich_lengths():
    t = C.layout_template('currierB_primary', 'full')
    return [l['n_tokens'] for b in t['bifolios'] for p in b['pages'] for l in p]

VL = voynich_lengths()

def make_sentence_corpora(units):
    units = [u for u in units if len(u) >= 2]
    keff = len(units) // N_LINES
    out = []
    for k in range(keff):
        chunk = units[k * N_LINES:(k + 1) * N_LINES]
        out.append([dict(s, tokens=list(u), rz_group=None) for s, u in zip(SLOTS, chunk)])
    return out, len(units)

def make_flowed_corpora(units):
    stream = [t for u in units for t in u]
    lens = [VL[i % len(VL)] for i in range(N_LINES)]
    need = sum(lens)
    keff = len(stream) // need
    out = []
    for k in range(keff):
        chunk = stream[k * need:(k + 1) * need]
        recs, i = [], 0
        for s, n in zip(SLOTS, lens):
            recs.append(dict(s, tokens=chunk[i:i + n], rz_group=None)); i += n
        out.append(recs)
    return out, len(stream)

if __name__ == '__main__':
    base = {'forme_of_cury': cury_units(), 'viandier': viandier_units(),
            'cremma_diplomatic': cremma_units(True), 'cremma_stripped_az': cremma_units(False),
            'faust': faust_units(),
            'forme_of_cury_recipe': cury_units(recipe=True), 'viandier_recipe': viandier_units(recipe=True)}
    info = {}
    OUT.mkdir(parents=True, exist_ok=True)
    for name, units in base.items():
        kept = [u for u in units if len(u) >= 2]
        for mode in ('sentence', 'flowed'):
            if mode == 'sentence':
                corpora, n = make_sentence_corpora(units)
            else:
                corpora, n = make_flowed_corpora(units)
            fam = f'{name}__{mode}'
            for k, recs in enumerate(corpora):
                C.write_corpus(OUT / fam / f'{k}.jsonl', recs)
            info[fam] = {'K_eff': len(corpora), 'units_total': len(units), 'units_ge2': len(kept),
                         'median_unit_tokens': statistics.median(len(u) for u in kept),
                         'mean_unit_tokens': round(statistics.mean(len(u) for u in kept), 2),
                         'median_line_tokens': statistics.median(len(r['tokens']) for c in corpora for r in c) if corpora else None,
                         'sample_units': [' '.join(u) for u in kept[:4]]}
            print(fam, {k: v for k, v in info[fam].items() if k != 'sample_units'}, flush=True)
    (OUT / 'manifest_check2.json').write_text(json.dumps(info, indent=1, ensure_ascii=False))
