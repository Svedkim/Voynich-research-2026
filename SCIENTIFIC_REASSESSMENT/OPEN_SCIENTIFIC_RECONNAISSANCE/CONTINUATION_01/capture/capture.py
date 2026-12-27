"""Rebuild MS 408 comparison plates. See CAPTURE.md. Requires Pillow and DejaVu Sans."""
import argparse
import hashlib
from math import cos, radians, sin
from pathlib import Path
from random import Random
from urllib.request import urlopen

from PIL import Image, ImageDraw, ImageFont

# Voyager rectangles in tile units. Half-open ranges, column before row.
MOSAICS = {
    'edge': ('f72v3_f72v2', 6, 26, 29, 6, 11),
    'virgo3': ('f72v3_f72v2', 6, 14, 17, 6, 8),
    'virgo13': ('f72v3_f72v2', 6, 23, 25, 4, 7),
    'libra': ('f72v1', 5, 2, 5, 5, 9),
    'libra12': ('f72v1', 5, 11, 14, 3, 5),
}
# Approximate first oval x,y in the full image, orientation in degrees.
# Last two columns locate the right stem and next oval on the rotated 688 px tile.
READINGS = [
    ('edge', 7089, 2005, 289.5, 240, 403), ('libra12', 3133, 935, 27, 198, 354),
    ('virgo3', 3847, 1866, 301.6, 222, 359), ('virgo13', 6116, 1335, 38.1, 227, 446),
    ('1006205', 551, 1277, 290.9, 224, 385), ('1006205', 2198, 641, 27.7, 188, 343),
    ('1006204', 3661, 1189, 301.6, 226, 354), ('1006204', 5316, 892, 38.1, 217, 437),
    ('f72v1', 102, 497, 285, 276, 448), ('f72v1', 796, 209, 27, 204, 381),
    ('f72v2', 99, 430, 301.6, 229, 380), ('f72v2', 795, 315, 38.1, 237, 482),
]
MAG = (2.4, 3.4, 9.0)
PAPER, INK, TEAL = '#f8f6ef', '#172f35', '#116365'
ROOT = Path(__file__).resolve().parent


def sources(tiffs, cache, fetch):
    entries = {}
    for page, level, i, j, k, l in MOSAICS.values():
        for row in range(k, l):
            for col in range(i, j):
                name = f'{page}_{level}_{row}_{col}.webp'
                url = f'https://voynich.jasondavies.com/{page}/{level}/{row}/{col}.webp'
                entries[name] = cache / 'tiles' / name, url
    for page in ['f72v1', 'f72v2']:
        name = f'old_{page}.jpg'
        entries[name] = cache / name, f'https://www.voynich.com/folios/{page}.jpg'
    for oid in ['1006203', '1006204', '1006205']:
        name = oid + '.tif'
        path, = tiffs.glob('*' + name)
        entries[name] = path, f'https://collections.library.yale.edu/catalog/2002046?child_oid={oid}'
    manifest = ['sha256\tfilename\tsource_or_tiff_catalogue']
    for name, (path, url) in sorted(entries.items()):
        if fetch and not path.exists() and not name.endswith('.tif'):
            path.parent.mkdir(parents=True, exist_ok=True)
            with urlopen(url, timeout=60) as response:
                path.write_bytes(response.read())
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest.append(f'{digest}\t{name}\t{url}')
    table = '\n'.join(manifest) + '\n'
    if table != (ROOT / 'sources.tsv').read_text():
        raise ValueError('Inputs differ from sources.tsv. Check the local TIFFs and public files.')
    return entries


def frame(name, paths):
    if name not in MOSAICS:
        key = name + '.tif' if name.isnumeric() else f'old_{name}.jpg'
        with Image.open(paths[key][0]) as img:
            return img.convert('RGB'), 0, 0
    page, z, i, j, k, l = MOSAICS[name]
    image = Image.new('RGB', ((j-i)*256, (l-k)*256))
    for row in range(k, l):
        for col in range(i, j):
            with Image.open(paths[f'{page}_{z}_{row}_{col}.webp'][0]) as tile:
                image.paste(tile, ((col-i)*256, (row-k)*256))
    return image, i*256, k*256


def crop(item, scale, size, paths):
    name, x, y, angle = item[:4]
    image, x0, y0 = frame(name, paths)
    a, b = cos(radians(angle))/scale, sin(radians(angle))/scale
    params = (a, -b, x-x0-87*a+184*b, b, a, y-y0-87*b-184*a)
    return image.transform(size, Image.Transform.AFFINE, params, resample=Image.Resampling.BICUBIC)


def label(d, x, y, text, size, color=INK, bold=False):
    font = ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)
    d.text((x, y), text, font=font, fill=color)


def blind(paths):
    selected = [(READINGS[i], MAG[i//4]) for i in (0, 4, 8, 5, 7)]
    selected.append((('1006204', 1221, 2406, 239), MAG[1]))
    Random(23954).shuffle(selected)
    canvas = Image.new('RGB', (1520, 912), '#f4f4ee')
    d = ImageDraw.Draw(canvas)
    key = ['id\tframe\tx\ty\torientation\tmagnification']
    for i, (item, scale) in enumerate(selected):
        x, y = (i % 2)*760, (i // 2)*304
        canvas.paste(crop(item, scale, (700, 288), paths), (x+50, y+8))
        label(d, x+9, y+135, chr(65+i), 28, '#194146', True)
        key.append('\t'.join(map(str, [chr(65+i), *item[:4], scale])))
    canvas.save(ROOT / 'blind.jpg', quality=97)
    (ROOT / 'blind.tsv').write_text('\n'.join(key)+'\n')


def comparison(paths):
    canvas = Image.new('RGB', (2850, 1390), PAPER)
    d = ImageDraw.Draw(canvas)
    label(d, 22, 12, 'Four outer groups in three image sets', 50, bold=True)
    for i, name in enumerate(['Libra · 1', 'Libra · 12', 'Virgo · 3', 'Virgo · 13']):
        label(d, 22+704*i, 88, name, 38, TEAL, True)
    for i, item in enumerate(READINGS):
        row, col = divmod(i, 4)
        x, y, scale = 22+704*col, 202+398*row, MAG[row]
        if col == 0:
            label(d, x, y-52, ('Voyager · 2004', 'Yale · 2014', 'Microfilm · undated')[row], 34, INK, True)
        canvas.paste(crop(item, scale, (688, 282), paths), (x, y))
        u, v = item[-2:]
        d.line((x+u,y+285, x+u,y+300, x+v,y+300, x+v,y+285), width=4, fill=TEAL)
        label(d, x+v+16, y+284, f'≈{round((v-u)/scale)} px', 29, TEAL, True)
    canvas.save(ROOT / 'comparison.jpg', quality=96)


def fold(paths):
    canvas = Image.new('RGB', (1970, 1110), PAPER)
    d = ImageDraw.Draw(canvas)
    label(d, 18, 10, 'Following Libra across the fold', 46, bold=True)
    label(d, 18, 82, 'A    The fragment from light Taurus', 32, TEAL, True)
    label(d, 1016, 82, 'B    The first Libra group', 32, TEAL, True)
    columns = [
        (18, '1006203', '2014   •   f71v', (428, 774, 728, 1314), (546, 1169)),
        (496, 'libra', '2004   •   f72v1', (566, 1284, 1126, 2292), (779, 2013)),
        (1016, 'edge', '2004   •   f72v3_f72v2', (6830, 1600, 7390, 2608), (7089, 2005)),
        (1494, '1006205', '2014   •   f72v1', (378, 1010, 770, 1716), (551, 1277)),
    ]
    for x, name, title, box, mark in columns:
        label(d, x, 136, title, 29, INK, True)
        img, x0, y0 = frame(name, paths)
        left, top, right, bottom = box
        tile = img.crop((left-x0, top-y0, right-x0, bottom-y0))
        canvas.paste(tile.resize((460, 828), Image.Resampling.LANCZOS), (x, 190))
        mx = x+round(460*(mark[0]-left)/(right-left))-22
        my = 190+round(828*(mark[1]-top)/(bottom-top))
        d.polygon([(mx,my), (mx-24,my-12), (mx-24,my+12)], fill=TEAL)
    label(d, 18, 1040, 'Pointers locate the leading oval in each pair. Each view retains the original orientation.', 30)
    canvas.save(ROOT / 'fold.jpg', quality=96)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tiffs', type=Path)
    parser.add_argument('cache', type=Path)
    parser.add_argument('--fetch', action='store_true', help='Download missing Voyager tiles and microfilm JPEGs.')
    args = parser.parse_args()
    paths = sources(args.tiffs, args.cache, args.fetch)
    blind(paths)
    comparison(paths)
    fold(paths)
