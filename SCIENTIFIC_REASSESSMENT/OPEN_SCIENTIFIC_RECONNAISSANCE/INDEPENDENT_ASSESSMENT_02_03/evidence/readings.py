"""python readings.py /path/to/voynich_transliteration_corpus_pack_v1.txt"""
import re, sys, hashlib, math, itertools, collections
from pathlib import Path
from collections import defaultdict as D, Counter as C
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources = raw.decode().split('===== BEGIN SOURCE: ')[1:6]
page = lambda l: l.split('.')[0]
sheets = {}
for line in sources[0].splitlines():
    if line.startswith('<f') and '$Q=' in line:
        a = dict(re.findall('\\$(\\w)=(\\w)', line))
        sheets[line[1:line.index('>')]] = a['Q'] + a['B']

def clean(s):
    return re.sub('\\[[^]]*\\]', '?', re.sub('<(?!->)[^>]+>', '', s).strip())

def windows(rows, k, regex='[a-z]+', strict=False):
    for l, s in rows:
        for run in (s.replace('<%>', '').replace('<$>', '') if strict else clean(s)).split('<->'):
            g = run.split('.')
            for j in range(len(g) - k + 1):
                if all((re.fullmatch(regex, t) for t in g[j:j + k])):
                    yield (l, tuple(g[j:j + k]))
for i, b in enumerate(sources):
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', b, re.M)
    print('\n', b.split()[0], len(rows))
    rx = '[a-zA-Z0-9]+' if i == 3 else '[a-z]+'
    triples = list(windows(rows, 3, rx))
    for key in ('A1', 'A2', 'A3', 'A4', 'C1', 'C2', 'C3', 'C4'):
        if i == 3 or (i and key not in ('A2', 'A3')):
            continue
        sub = [(l, t) for l, t in triples if sheets[page(l)] == key]
        m = [(l, t) for l, t in sub if t[0].endswith('m')]
        print(key, 'triples, m-first, rows with m-first, types of first group, pages:', len(sub), len(m), len(set((l for l, t in m))), len(set((t[0] for l, t in m))), sorted(set((page(l) for l, t in m))))
        if i == 0 and m:
            print('  ', [(l, '.'.join(t)) for l, t in m])
    if i == 0:
        four = [(l, t) for l, t in windows(rows, 4) if sheets[page(l)] == 'A3']
        print('A3 four', len(four), [l for l, t in four if t[0].endswith('m')])
        print('Q1 chor.cthoX', [(l, t) for l, t in windows(rows, 2) if sheets[page(l)][0] == 'A' and t[0] == 'chor' and re.fullmatch('ctho[a-z]', t[1])])
        for rgx in ('(?:^|[.,]|<->)daiin\\.dam(?=$|[.,]|<->)', '(?:^|[.,]|<->)dam(?=$|[.,]|<->)'):
            matches = [(l, clean(s)[m.end():]) for l, s in rows for m in re.finditer(rgx, clean(s))]
            print(rgx, len(matches), C(('row' if not r else 'drawing' if r.startswith('<->') else 'other' for l, r in matches)))
            if len(matches) < 10:
                print(matches)
        print('Drawing inside', [(l, s) for l, s in rows if re.search('(?:^|[.,]|<->)daiin<->dam(?=$|[.,]|<->)', clean(s))])
        print('Q3 daiin.daX', [(l, s) for l, s in rows if sheets[page(l)][0] == 'C' and re.search('(?:^|[.,]|<->)daiin\\.da[a-z](?=$|[.,]|<->)', clean(s))])
    for token in ['qokeees', 'qoeees'] if i != 3 else ['4ohds', '4ods']:
        print('outer delimiters dot/comma/drawing/row', token, [l for l, s in rows if re.search('(?:^|[.,]|<->)' + token + '(?=$|[.,]|<->)', clean(s))])
    pairs = D(list)
    for l, s in rows:
        pairs[page(l)]
    target = '4ohoe.8am' if i == 3 else 'qokol.daiin'
    for l, t in windows(rows, 2, rx):
        pairs[page(l)].append((l, '.'.join(t)))
    c2 = [a for p, v in pairs.items() if sheets[p] == 'C2' for a in v]
    common = set((t for l, t in c2))
    mix = {p: set((t for l, t in v)) & common for p, v in pairs.items() if sheets[p] != 'C2'}
    print('C2 eligible / unique', len(c2), len(common), 'f102r2 unique', len(set((t for l, t in pairs['f102r2']))), 'overlap', sorted(mix['f102r2']))
    print('C2 internal:', sorted((t for t in common if len(set((page(l) for l, u in c2 if u == t))) >= 2)))
    print('other page IDs with overlap / all', sum((bool(v) for v in mix.values())), len(mix), {k: sorted(v) for k, v in mix.items() if '102' in k})
    print(target, [l for v in pairs.values() for l, t in v if t == target])
    w = list(windows(rows, 7, '[a-zA-Z0-9]+', True))
    lookup = D(list)
    for j, (l, g) in enumerate(w):
        for p in itertools.combinations(range(7), 5):
            lookup[p, tuple((g[x] for x in p))].append(j)
    hits = sorted({pair for a in lookup.values() if len(a) > 1 for pair in itertools.combinations(a, 2)})
    print('7 group windows / any five equal / pairs:', len(w), len(hits), [(w[a], w[b]) for a, b in hits])
    for l, s in rows:
        if l in 'f3r.6 f2r.12 f4v.8 f6v.9 f19v.4 f21v.3 f21v.4 f22v.8 f23r.2 f23v.7 f36r.3 f42r.14 f75r.35 f75r.36 f75r.38 f75r.39 f76r.42 f83r.3 f84r.15 f84r.22 f84r.23 f84v.16 f102r2.18 f113v.42 f113v.43'.split():
            print(l, s)
for i, b in enumerate(sources):
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', b, re.M)
    target = '8ay.8ay' if i == 3 else 'dar.dar'
    print(b.split()[0], target, 'strict', [l for l, t in windows(rows, 2, '[a-zA-Z0-9]+') if '.'.join(t) == target])
    print('unspaced', [(l, s) for l, s in rows if target.replace('.', '') in clean(s).replace(',', '').replace('.', '')])
for i, b in enumerate(sources):
    if i == 3:
        continue
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', b, re.M)
    print(b.split()[0], [(l, u, v) for l, (u, v) in windows(rows, 2) if u in ('chor', 'daiin') and v.startswith('ctho')])
for i, b in enumerate(sources):
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', b, re.M)
    ends = ('8am', '1oe') if i == 3 else ('daiin', 'chol')
    print(b.split()[0], 'all clean frames')
    for l, (a, b1, c) in windows(rows, 3, '[a-zA-Z0-9]+'):
        if (a, c) == ends:
            print(l, sheets[page(l)], b1, dict(rows)[l])
sets = []
for i, b in enumerate(sources):
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', b, re.M)
    print(b.split()[0], 'two off-sheet triples on separate comparison sheets (excluding any identical quartet)')
    for strict in [True, False]:
        rx = '[a-zA-Z0-9]+' if strict else '[^\\[\\],.<>?\\s]+'
        index = D(list)
        for l, t in windows(rows, 3, rx, True):
            index[t].append(l)
        four = list(windows(rows, 4, rx, True))
        fourcounts = C((t for l, t in four))
        print('strict', strict, 'four', len(four))
        if strict:
            sets.append(set())
        for l, t in four:
            if fourcounts[t] > 1:
                continue
            donors = [(a, b1) for a in index[t[:3]] for b1 in index[t[1:]] if len({sheets[page(x)] for x in (a, b1, l)}) == 3]
            if donors:
                print(l, t, donors)
                if strict:
                    sets[-1].update(((l, u, v) for u, v in donors))
    for l, s in rows:
        if l == 'f9v.2':
            print(l, sheets[page(l)], s)
print('strict line triads present across all five files', sorted(set.intersection(*sets)))
for i, b in enumerate(sources):
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', b, re.M)
    print(b.split()[0], 'central pairs, strict')
    for key in ['cthor.chol', 'chol.daiin', 'qol.chedy'] if i != 3 else ['Koy.1oe', '1oe.8am', '4oe.1c89']:
        v = [l for l, t in windows(rows, 2, '[a-zA-Z0-9]+', True) if '.'.join(t) == key]
        print(key, len(v), v)
