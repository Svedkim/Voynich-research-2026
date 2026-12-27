"""Replay the two manuscript comparisons. See marks.md for scope and sources."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile

# Yale child identifier, left, top, right, bottom. Coordinates start at zero.
# Positions at right and bottom are excluded. TIFFs from the project's Yale set.
BOXES = {
    'f22v_1': (1006117, 2150,410,2575,650),
    'f50v_8': (1006173, 2500,750,2820,992),
    'f50v_9': (1006173, 1190,815,1510,992),
    'f24r_14': (1006120, 690,1360,1000,1530),
    'f25r_2': (1006122, 1230,408,1570,572),
    'f34r_9': (1006140, 372,729,852,930),
    'f51v_3': (1006175, 1410,576,1740,773),
    'f17r_3': (1006106, 630,600,945,792),
    'f5v_3': (1006085, 1650,755,2110,930),
    'f19v_8': (1006111, 1135,943,1480,1130),
    'f49r_2': (1006170, 1210,351,1865,564),
    'f49r_14_16': (1006170, 460,2280,829,2640),
    'f2r_10': (1006078, 407,2496,850,2747),
    'f19r_7': (1006110, 334,750,711,1012),
    'f81v_13': (1006221, 935,1120,1820,1330),
    'f84r_32': (1006226, 250,2280,2220,2445),
    'f48r_4': (1006168, 940,480,1580,615),
}


def sources(path):
    if path.is_dir():
        for src in ('ZL3b-n', 'RF1b-e', 'RF1b-er', 'GC2a-n', 'IT2a-n'):
            yield src, (path / (src + '.txt')).read_text(encoding='utf8')
    else:
        print('Source pack sha256', sha256(path.read_bytes()).hexdigest())
        for data in path.read_text(encoding='utf8').split('===== BEGIN SOURCE: ')[1:6]:
            yield data.split('.')[0], data


def loci(data):
    """Only handwritten text loci with P in the IVTFF type. Skip labels and notes."""
    fol = None
    for line in data.splitlines():
        head = re.match(r'^<(f(\d+)[rv]\d?)>\s+<!(.+)>', line)
        if head:
            fol, n, meta = head.groups()
            continue
        loc = re.match(r'^<((f\d+[rv]\d?)\.\d+),.P[^>]*>\s+(.+)$', line)
        if loc and (re.search(r'\$I=H\b', meta) or 75 <= int(n) <= 84):
            assert loc[2] == fol
            yield loc[1], ('herbal' if '$I=H' in meta else 'Q13'), loc[3]


def runs(raw, split_comma):
    """First alternative, no braces, protect interruption boundaries."""
    line = re.sub(r'<[-~]>', '|', raw)
    line = re.sub(r'<[^>]*>|[{}]', '', line)
    line = re.sub(r'\[([^:\]]*):[^\]]*\]', r'\1', line)
    line = line.replace(',', '.' if split_comma else '')
    for part in line.split('|'):
        yield [x for x in part.split('.') if x]


def inspect_text(path):
    for src, data in sources(path):
        h, q = {}, {}
        for key, section, raw in loci(data):
            (h if section == 'herbal' else q)[key] = raw
        print('\n', src, 'Herbal P loci', len(h), 'Q13 P loci', len(q))
        for key in ('f22v.1', 'f50v.8', 'f81v.13', 'f84r.32'):
            print(key, (h if key in h else q)[key])
        if src == 'GC2a-n':
            continue
        for split in (True, False):
            print('Comma split' if split else 'Comma joined')
            hits, context = [], []
            for key, raw in h.items():
                ts = [x for group in runs(raw, split) for x in group]
                for i, token in enumerate(ts):
                    if token.replace("'", '') == 'qod':
                        hits.append((key, token, i+1, len(ts)))
                if src == 'ZL3b-n':
                    for group in runs(raw, split):
                        for a,b in zip(group,group[1:]):
                            if a.replace("'", '') == 'qo' and b.startswith('d'):
                                context.append((key, a, b))
            print('qod, position, length', hits)
            if context:
                print('qo followed by d...', context)
            if src == 'RF1b-e':
                continue
            ends, triples = [], defaultdict(list)
            for key, raw in q.items():
                for ts in runs(raw, split):
                    for a,b in zip(ts,ts[1:]):
                        if a.endswith('tedy') and b == 'dar':
                            ends.append((key,a,b))
                    for a,b,c in zip(ts,ts[1:],ts[2:]):
                        triples[a,b,c].append(key)
            print('...tedy dar', ends)
            for (a,b,c), locs in triples.items():
                if len(a)>1 and a==b and (a,a[1:],c) in triples:
                    print('Full and shorter repeat', a,b,c,locs, a,a[1:],c,triples[a,a[1:],c])


def source_bytes(base, oid):
    for filename in base.glob(f'*{oid}.tif'):
        return filename.read_bytes()
    for archive in sorted(base.glob('*.zip')):
        with ZipFile(archive) as z:
            for filename in z.namelist():
                if filename.endswith(f'_{oid}.tif'):
                    return z.read(filename)
    raise FileNotFoundError(oid)


def extract(base, target):
    from PIL import Image
    target.mkdir(parents=True, exist_ok=True)
    print('\nYale ID, source SHA256, crop name and bounds')
    for name, (oid, *box) in BOXES.items():
        raw = source_bytes(base, oid)
        with Image.open(BytesIO(raw)) as im:
            im.crop(box).save(target / (name + '.png'))
        print(oid, sha256(raw).hexdigest(), name, box)


def inspect_images(target):
    from PIL import Image

    def green(name):
        _, x0, y0, _, _ = BOXES[name]
        im = Image.open(target / (name + '.png')).getchannel('G')
        return lambda x,y: im.getpixel((x-x0, y-y0))

    for name, start, roi in (
        ('f22v_1', (2440,492), (2370,462,2510,580)),
        ('f50v_8', (2692,871), (2610,807,2775,942)),
    ):
        g = green(name)
        left, top, right, bottom = roi
        for threshold in (130,145,160,175):
            seen = set()
            stack = [start]
            while stack:
                x,y = stack.pop()
                if (x,y) in seen or not (left<=x<right and top<=y<bottom) or g(x,y)>=threshold:
                    continue
                seen.add((x,y))
                stack.extend((x+i,y+j) for i in (-1,0,1) for j in (-1,0,1))
            xs, ys = zip(*seen)
            print(name, 'green <', threshold, 'component of', start, 'pixels', len(seen),
                  'bounds', (min(xs), min(ys), max(xs)+1, max(ys)+1))
    g = green('f81v_13')
    for threshold in (115,130,145):
        active = [x for x in range(1290,1560)
                  if sum(g(x,y)<threshold for y in range(1233,1259))>=2]
        gaps = []
        for x in (1320,1359,1490,1538):
            lo = max(a for a in active if a<x)+1
            hi = min(a for a in active if a>=x)
            gaps.append((lo,hi,hi-lo))
        print('f81v_13 green <', threshold, 'gap start, stop, width', gaps)


if __name__ == '__main__':
    p = ArgumentParser()
    p.add_argument('pack', type=Path, help='Project pack or directory with its five raw .txt files')
    p.add_argument('--tiffs', type=Path, help='Optional folder of Yale TIFFs or their ZIPs. Rebuild crops.')
    p.add_argument('--details', type=Path, default=Path(__file__).parent/'details')
    args = p.parse_args()
    inspect_text(args.pack)
    if args.tiffs:
        extract(args.tiffs, args.details)
    if args.details.is_dir():
        inspect_images(args.details)
