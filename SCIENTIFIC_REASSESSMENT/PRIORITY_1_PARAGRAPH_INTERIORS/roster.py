#!/usr/bin/env python3
"""Priority 1. Metadata audit only, without comparing any spellings.

Run with Python 3.10+ as python roster.py SOURCE_DIR OUT_DIR.
SOURCE_DIR holds Step 4A JSONL and the IVTFF pack, optionally with filename prefixes.
The pack contains the IVTFF 2.0 specification (sections 6.4, 6.7, 6.9).
The output roster has one row per neighboring pair of explicitly marked ZL
paragraphs on one logical page. Pair IDs name the new paragraph's initial locus.

Stage is the last cumulative screen passed. 0 denotes the unfiltered base,
1 both >=6, 2 consecutive, 3 P0, 4 retained without drawing or title and with
downward locators, 5 the original length illustration. L0 to L9 are the primary
loci of the ten rows. A, B, C, D use indices 0, 3, 6, 9. Suffixes n and i
count total period groups and usable interior groups. ambiguous counts masked
interiors, commas counts all row commas and comma_i counts usable interiors
with one or more commas. local requires identical nearest six loci on each
side in IT and GC. same requires identical complete paragraph rosters. RF
has no paragraph marks, so zeroes in RF_end and RF_start mean unmarked.
Empty fields indicate unavailable or unevaluated metadata.

The raw census counts P loci except attached titles. The 36 ZL =P0 loci
(same-line layouts) occur outside all 78 length-screened pairs. Preliminary
lengths elsewhere need not be physical row counts. No image validation.
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

STEP = ('voynich_step4a_line_records_v0.6.jsonl',
        '1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b')
PACK = ('voynich_transliteration_corpus_pack_v1.txt',
        '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
SOURCES = ['ZL3b-n', 'IT2a-n', 'GC2a-n', 'RF1b-er']
ROLES = dict(A=0, B=3, C=6, D=9)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def source(root, spec):
    name, sha = spec
    paths = list(root.glob('*' + name))
    require(len(paths) == 1, name)
    data = paths[0].read_bytes()
    require(hashlib.sha256(data).hexdigest() == sha, name)
    return data


def native(pack, name):
    """Only marker metadata and counts leave the parser. Check exact embedded bytes."""
    _, part = pack.split(b'===== BEGIN SOURCE: ' + name.encode() + b'.txt =====\n')
    header, rest = part.split(b'\n\n', 1)
    digest, size = header.splitlines()
    original = rest[:int(size.split()[1])]
    require(hashlib.sha256(original).hexdigest().encode() == digest.split()[1], name)
    pages = {}
    for line in original.decode().splitlines():
        if not line or line.startswith('#'):
            continue
        require(line.startswith('<') and not line.endswith('/'), 'Unexpected continuation')
        h, body = line[1:].split('>', 1)
        if '.' not in h:
            require(h not in pages, h)
            pg, pages[h] = h, {}
            continue
        require(re.fullmatch(r'[^.]+\.\d+,\S{3}', h) and h.split('.')[0] == pg, h)
        rows = pages[pg]
        require(not rows or number(h) > number(next(reversed(rows))), h)
        text = re.sub(r'<[!@][^>]*>', '', body.strip())
        starts, ends = '<%>' in text, '<$>' in text
        info = dict(starts=starts, ends=ends, drawing=bool(re.search('<[-~]>', text)))
        if name.startswith('ZL'):
            # Fixed physical edges, then mask entire ambiguous period groups.
            # Commas join. Ligature braces have no bearing on membership.
            text = re.sub(r'<[%$]>', '', text)
            groups = re.split(r'\.|<[-~]>', text)
            clean = [not re.search(r'[?\[\]@]', g) for g in groups[1:-1]]
            info.update(n=len(groups), i=sum(clean), commas=text.count(','),
                        ambiguous=len(clean)-sum(clean),
                        comma_i=sum(ok and ',' in g for ok, g in zip(clean, groups[1:-1])))
        rows[h] = info
    return pages


def number(h):
    return int(h.split('.')[1].split(',')[0])


def paragraphs(rows):
    """Pair P start/end markers. A =Pt is part of the preceding row."""
    output, outside, current = [], [], []
    previous = None
    for h, r in rows.items():
        if h[-2] == 'P':
            if r['starts']:
                require(not current, h)
            elif not current:
                require(not r['ends'], h)
                outside.append(h)
                previous = h
                continue
            if h.endswith('Pt'):
                require(h.endswith('=Pt') and current and current[-1][-1] == previous, h)
                current[-1].append(h)
            else:
                current.append([h])
            if r['ends']:
                output.append(current)
                current = []
        previous = h
    require(not current, 'Unclosed paragraph')
    return output, outside


def follows(rows, addresses):
    """Native file order AND uninterrupted numerical locus IDs."""
    if not all(h in rows for h in addresses):
        return False
    start = list(rows).index(addresses[0])
    return (list(rows)[start:start+len(addresses)] == addresses and
            all(number(b) == number(a)+1 for a, b in zip(addresses, addresses[1:])))


def metadata(path):
    step, by_page = {}, {}
    for line in source(path, STEP).splitlines():
        row = json.loads(line)
        h = row['locus_id']
        require(h not in step and row['token_count'] == len(row['tokens']), h)
        step[h] = (row['token_count'], bool(row['drawing_boundaries']), row['right_title_follows'])
        labels = dict(bifolio=row['physical_bifolio'], currier=row['currier_language'],
                      hand=row['lfd_hand'], illustration=row['illustration_code'])
        require(by_page.setdefault(row['page_id'], labels) == labels, h)
    pack = source(path, PACK)
    readings = {name[:2]: native(pack, name) for name in SOURCES}
    return step, by_page, readings


def audit(path):
    step, by_page, files = metadata(path)
    result = []
    n_pars = n_pt = n_outside = 0
    for pg, rows in files['ZL'].items():
        pars, outside = paragraphs(rows)
        n_pars += len(pars)
        n_pt += sum(len(row)-1 for p in pars for row in p)
        n_outside += len(outside)
        for pos, (left, right) in enumerate(zip(pars, pars[1:]), 1):
            item = dict(id=right[0][0].split(',')[0], page=pg, **by_page.get(pg, {}),
                        old=len(left), new=len(right), stage=0, old_index=pos)
            result.append(item)
            if min(len(left), len(right)) < 6:
                continue
            require(all(h[0][-3] != '=' for h in left+right), 'Same-line P in long pair')
            item['stage'] = 1
            span = left[-5:] + right[:5]
            loci = [group[0] for group in span]
            all_ids = [h for group in span for h in group]
            item.update({'L'+str(j): h for j, h in enumerate(loci)})
            item.update(titles=len(all_ids)-10, absent=sum(h not in step for h in loci),
                        drawings=sum(rows[h]['drawing'] for h in loci),
                        non_P0=sum(h[-2:] != 'P0' for h in loci),
                        bad_locator=sum(h[-3] not in '+*' for h in loci[1:]))
            if not follows(rows, all_ids):
                continue
            item['stage'] = 2
            if item['non_P0']:
                continue
            item['stage'] = 3
            if (item['absent'] or item['drawings'] or item['titles'] or item['bad_locator']
                    or any(step[h][1] or step[h][2] for h in loci)):
                continue
            item['stage'] = 4
            counts = []
            for role, idx in ROLES.items():
                h = loci[idx]
                info = rows[h]
                require(info['n'] == step[h][0], h)
                counts.append(info['n'])
                for key in ['n', 'i', 'ambiguous', 'commas', 'comma_i']:
                    item[role+'_'+key] = info[key]
            if min(counts) >= 5 and max(counts)-min(counts) <= 2:
                item['stage'] = 5    # Historical illustration only.
            full_ids = [group[0] for group in left+right]
            require(follows(rows, full_ids) and all(h[-3] in '+*' for h in full_ids[1:]), pg)
            for k, file in files.items():
                table = file[pg]
                item[k+'_span'] = int(follows(table, loci))
                require(item[k+'_span'], k + ' ' + pg)
                item[k+'_end'] = int(table[loci[4]]['ends'])
                item[k+'_start'] = int(table[loci[5]]['starts'])
                item[k+'_drawings'] = sum(table[h]['drawing'] for h in loci)
                if k == 'RF':
                    continue
                alt = paragraphs(table)[0]
                (x, y), = [(a, b) for a, b in zip(alt, alt[1:])
                           if a[-1] == [loci[4]] and b[0] == [loci[5]]]
                item[k+'_old'], item[k+'_new'] = len(x), len(y)
                item[k+'_same'] = int(left == x and right == y)
                item[k+'_local'] = int(min(len(x), len(y)) >= 6 and
                                       x[-6:] == left[-6:] and y[:6] == right[:6])
            item['local'] = int(all(item[k+'_local'] for k in ('IT', 'GC')))
            item['same'] = int(all(item[k+'_same'] for k in ('IT', 'GC')))
    require((n_pars, n_pt, n_outside) == (740, 10, 13), 'P inventory')
    require(len(result) == len({r['id'] for r in result}), 'Duplicate ID')
    require([sum(r['stage'] >= j for r in result) for j in range(6)] ==
            [533, 78, 74, 63, 44, 21], 'Cumulative stages')
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source_dir', type=Path)
    cli.add_argument('output_dir', type=Path)
    args = cli.parse_args()
    results = audit(args.source_dir)
    for stage in range(6):
        ss = [r for r in results if r['stage'] >= stage]
        print('stage', stage, len(ss), len({r['page'] for r in ss}),
              len({r.get('bifolio') for r in ss} - {None}))
    sample = [r for r in results if r['stage'] >= 4]
    print('local', sum(r['local'] for r in sample), 'full', sum(r['same'] for r in sample))
    print('Currier', dict(Counter(r['currier'] for r in sample)))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir/'roster.csv').open('w', newline='', encoding='utf8') as out:
        keys = list(dict.fromkeys(k for r in results for k in r))
        writer = csv.DictWriter(out, keys, lineterminator='\n')
        writer.writeheader()
        writer.writerows(results)


if __name__ == '__main__':
    main()
