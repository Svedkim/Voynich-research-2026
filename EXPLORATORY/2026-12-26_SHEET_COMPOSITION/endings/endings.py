"""Exploratory sheet-end contrast. Python 3.10+ standard library.

python3 endings.py --out replay
python3 endings.py --source /path/to/01-step4a.jsonl --out rebuilt
"""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
SOURCE = '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
QUIRES = 'ABCDEFG'


def extract(src):
    raw = src.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCE
    for r in map(json.loads, raw.decode('utf-8-sig').splitlines()):
        if r['quire_code'] == 'T' or r['physical_bifolio'] == 'M-1':
            continue
        if r['quire_code'] not in tuple(QUIRES):
            continue
        assert r['physical_bifolio'][0] == r['quire_code']
        assert r['token_count'] == len(r['tokens'])
        yield dict(sheet=r['physical_bifolio'], page=r['page_id'],
                   line=r['line_index_on_page'], kind=r['locus_type'],
                   illustration=r['illustration_code'], hand=r['lfd_hand'],
                   currier=r['currier_language'], groups=r['token_count'],
                   eva=sum(map(len, r['tokens'])), cuts=r['drawing_boundary_count'],
                   title=int(r['right_title_follows']), end=int(r['paragraph_end']))


def write(out, name, rows):
    def fmt(x):
        return f'{float(x):.7f}' if isinstance(x, F) else x
    rows = list(rows)
    with (out / (name + '.csv')).open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(rows[0].keys())
        for row in rows:
            w.writerow(map(fmt, row.values()))


def shorter(value, others):
    """Fraction of longer lines, ties at one half."""
    return mean(F((z > value) * 2 + (z == value), 2) for z in others)


def eligible(r, rule):
    if rule == 'all_loci':
        return True
    if r['kind'] != 'P0' or r['title']:
        return False
    return rule != 'no_cuts' or not r['cuts']


def pages_in_sheet(sheet):
    q, i = sheet.split('-')
    offset = 8 * QUIRES.index(q)
    leaves = offset + int(i), offset + 9 - int(i)
    return [f'f{a}{side}' for a in leaves for side in 'rv']


def frame(path):
    data = defaultdict(list)
    with path.open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            for k in ('line', 'groups', 'eva', 'cuts', 'title', 'end'):
                r[k] = int(r[k])
            assert r['page'] in pages_in_sheet(r['sheet'])
            data[r['page']].append(r)
    for rows in data.values():
        assert [r['line'] for r in rows] == list(range(1, len(rows) + 1))
    return data


def analyse(lines, out):
    data = frame(lines)
    assert len(data) == 110
    record, calibration, sheets, summary = [], [], [], []
    valid = []
    for q in QUIRES:
        for depth in range(1, 5):
            sh = f'{q}-{depth}'
            pages = pages_in_sheet(sh)
            rows = [r for p in pages for r in data[p]]
            missing = [p for p in pages if not data[p]]
            mixed = [p for p in pages if any(r['illustration'] != 'H' for r in data[p])]
            codes = {(r['hand'], r['currier']) for r in rows}
            why = []
            if missing:
                why.append('absent ' + ' '.join(missing))
            if mixed:
                why.append('non-H ' + ' '.join(mixed))
            if len(codes) != 1 or not all(h in '12345' and h and c in ('A', 'B') for h,c in codes):
                why.append('hand or variety')
            if not why:
                valid.append(sh)
            for j, p in enumerate(pages, 1):
                rr = data[p]
                end = rr[-1] if rr else None
                why_p = []
                if end:
                    if end['kind'] != 'P0':
                        why_p.append(end['kind'])
                    if end['title']:
                        why_p.append('title')
                    if not any(eligible(r, 'primary') for r in rr[:-1]):
                        why_p.append('no reference')
                else:
                    why_p.append('missing')
                record.append(dict(sheet=sh, position=j, page=p,
                                   frame=' | '.join(why) or 'in',
                                   final=' | '.join(why_p) or 'usable',
                                   final_cut=end['cuts'] if end else ''))
    write(out, 'eligibility', record)
    assert len(valid) == 26
    for metric in ('groups', 'eva'):
        for rule in ('primary', 'no_cuts', 'all_loci', 'relative'):
            block = []
            for sh in valid:
                ranks = []
                for p in pages_in_sheet(sh):
                    target = data[p][-1]
                    earlier = [r for r in data[p][:-1] if eligible(r, rule)]
                    ending = [r[metric] for r in earlier if r['end']]
                    other = [r[metric] for r in earlier if not r['end']]
                    if rule == 'primary' and ending and other:
                        calibration.append(dict(sheet=sh, page=p, metric=metric,
                            internal_ends=len(ending), nonends=len(other),
                            short_rank=mean(shorter(x, other) for x in ending)))
                    ok = eligible(target, rule) and earlier
                    ref = [r[metric] for r in earlier]
                    if rule == 'relative' and ok:
                        # Added after seeing the rank ceiling. No clipping.
                        typical = median([F(x) for x in ref])
                        assert typical > 0
                        ranks.append(1 - target[metric] / typical)
                    else:
                        ranks.append(shorter(target[metric], ref) if ok else None)
                a,b,c,d = ranks
                v = d-b if None not in (b,d) else None
                r = c-a if None not in (a,c) else None
                interaction = v-r if None not in (v,r) else None
                row = dict(metric=metric, rule=rule, sheet=sh, p1=a, p2=b, p3=c, p4=d,
                           verso=v, recto=r, interaction=interaction)
                block.append(row)
                sheets.append(row)
            for name in ['pooled', 'nonouter', 'outer'] + list(QUIRES):
                use = [r for r in block if name == 'pooled' or
                       (name == 'nonouter' and r['sheet'][-1] != '1') or
                       (name == 'outer' and r['sheet'][-1] == '1') or
                       r['sheet'][0] == name]
                for sample in ('versos', 'all_four'):
                    selected = [r for r in use if r['verso' if sample == 'versos' else 'interaction'] is not None]
                    def avg(k):
                        if selected and (sample == 'all_four' or k in ('p2', 'p4', 'verso')):
                            return mean(r[k] for r in selected)
                    summary.append(dict(metric=metric, rule=rule, subset=name, sample=sample,
                        n=len(selected), p1=avg('p1'), p2=avg('p2'), p3=avg('p3'), p4=avg('p4'),
                        verso=avg('verso'), recto=avg('recto'), interaction=avg('interaction'),
                        verso_positive=sum(r['verso'] > 0 for r in selected),
                        verso_tied=sum(r['verso'] == 0 for r in selected),
                        p2_at_one=sum(r['p2'] == 1 for r in selected),
                        p4_at_one=sum(r['p4'] == 1 for r in selected)))
    write(out, 'sheets', sheets)
    write(out, 'results', summary)
    write(out, 'internal', calibration)
    for metric in ('groups', 'eva'):
        rows = [x for x in calibration if x['metric'] == metric]
        print(metric, 'internal control pages', len(rows), 'mean rank', float(mean(x['short_rank'] for x in rows)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path)
    parser.add_argument('--out', type=Path, default=ROOT/'replay')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.source:
        write(args.out, 'lines', extract(args.source))
    analyse((args.out if args.source else ROOT) / 'lines.csv', args.out)
