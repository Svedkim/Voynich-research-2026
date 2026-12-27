"""Read the project IVTFF pack, then print the bounded checks in Zodiac.md.
Only the listed Cc rings, f70v2 label sample and f107r P0 are selected.
The coordinates are manual observations. No image library is needed.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import atan2, degrees
from pathlib import Path
import re
import sys

PACK = "voynich_transliteration_corpus_pack_v1.txt"
path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE", PACK)
data = path.read_bytes()
if sha256(data).hexdigest() != "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52":
    raise ValueError("Need the native v1 project pack")
outer = "f70v2.1 f70v1.1 f71r.1 f71v.1 f72r1.1 f72r2.6 f72r3.1 f72v3.1 f72v2.1 f72v1.1 f73r.5 f73v.5".split()
panels = {address.split('.')[0] for address in outer}
pisces = {f'f70v2.{i}' for i in (2, 22, 23, 24, 25)}
sources = {}
for chunk in data.decode('utf-8').split('===== BEGIN SOURCE: ')[1:]:
    name = chunk.split()[0]
    if name not in ('ZL3b-n.txt', 'RF1b-er.txt', 'IT2a-n.txt', 'GC2a-n.txt'):
        continue
    readings = {}
    circles = {}
    for line in chunk.splitlines():
        m = re.match(r'^<(f[^.]+)\.(\d+),.(\w\w)>\s+(.*)$', line)
        if not m:
            continue
        panel, loc, kind, raw = m.groups()
        address = f'{panel}.{loc}'
        if not ((panel in panels and kind == 'Cc') or
                (address in pisces and kind == 'Lz') or
                (panel == 'f107r' and kind == 'P0')):
            continue
        # A mask blocks a match through an interruption. Keep uncertain signs.
        value = re.sub(r'<![^>]*>|<[%$]>', '', raw).replace('<->', '?')
        value = re.sub(r'\[([^:\]]+):[^\]]+\]', r'\1', value)
        value = value.replace('{', '').replace('}', '').strip()
        readings[address] = value
        if kind == 'Cc':
            circles[address] = value
    sources[name] = readings
    if name == 'GC2a-n.txt':
        print(name, readings['f72v1.1'][:22], readings['f73r.5'][-22:])
        continue
    print('\n', name)
    print('alar in Cc', [(a, v.split('.')[max(0, v.split('.').index('alar')-1)])
                         for a, v in circles.items() if 'alar' in v.split('.')])
    for split, wrap in product((True, False), (False, True)):
        hits = defaultdict(list)
        for a in outer:
            v = readings[a] if split else readings[a].replace(',', '')
            words = re.split('[.,]', v)
            for i in range(len(words) - 1 + int(wrap)):
                x, y = words[i], words[(i+1) % len(words)]
                if re.fullmatch('[a-z]+', x) and re.fullmatch('[a-z]+', y):
                    hits[x + '.' + y].append(f'{a}/{i+1}')
        shared = {p: locs for p, locs in hits.items()
                  if len({loc.split('/')[0] for loc in locs}) >= 2}
        print('comma split', split, 'wrap', wrap, 'pairs', sum(map(len, hits.values())),
              'shared', shared)
    # Negative control on the chosen unit. Allow arbitrary 9-character strings
    # at any position, including the seam. Unknowns never match.
    raw = {}
    for a in outer:
        v = re.sub(r'[.,]', '', readings[a])
        raw[a] = {t for j in range(len(v)) if
                  re.fullmatch('[a-z]{9}', t := (v+v[:8])[j:j+9])}
    print('panel pairs sharing any 9-letter run',
          sum(bool(raw[a] & raw[b]) for a, b in combinations(outer, 2)), '/ 66')
    print('Pisces outer', readings['f70v2.1'].split('.')[-2], readings['f70v2.2'])
    print('Pisces middle', readings['f70v2.21'].split('.')[1:3],
          [readings[f'f70v2.{i}'] for i in range(22,26)])
    targets = ('otaram', 'otaral', 'otalar', 'otalam')
    passage = [(i, w) for i in range(11, 17)
               for w in re.split('[.,]', readings[f'f107r.{i}'])]
    found = [(i, w, j) for j, (i, w) in enumerate(passage, 1) if w in targets]
    print('f107r lines 11–16, (line, form, group index)', found)
    print('one-based inclusive span', found[-1][2] - found[0][2] + 1)
    print('f107r P0 fourth term', [(a, w) for a, v in readings.items()
                                  if a.startswith('f107r.') for w in re.split('[.,]', v)
                                  if w == targets[3]])

print('\nBearings clockwise from the photo top in degrees')
for panel, (cx, cy), anchors in [
    ('f72v1', (1645,1695), [(551,1277),(622,1118)]),
    ('f73r', (1264,1716), [(362,1358),(442,1208)]),
    ('f73v inner', (1679,1716), [(1438,1660),(1530,1507)]),
    ('f71v', (1425,1420), [(1795,590)]),
    ('f72r1', (3230,1380), [(3450,515)])]:
    for x, y in anchors:
        def bearing(dx,dy):
            return degrees(atan2(x - (cx + dx), (cy + dy) - y)) % 360
        change = [bearing(dx,dy) for dx,dy in product((-40,40), repeat=2)]
        print(panel, x, y, 'center estimate', round(bearing(0,0),1),
              'center shifted by 40 pixels per axis', round(min(change),1), round(max(change),1))
