"""Rebuild the four page contrasts and enumerate intact leaf assignments.
Run with Python 3.10+ and the Step 4A line records JSONL path as argument.
"""
import json
import sys
from collections import defaultdict
from itertools import permutations, product
from math import fsum, sqrt

types = defaultdict(set)
sheets = defaultdict(set)
strata = defaultdict(set)
with open(sys.argv[1], encoding='utf-8') as source:
    for row in map(json.loads, source):
        q, sid = row['quire_code'], row['physical_bifolio']
        if q not in set('ABCDEFGM') or sid == 'M-1':
            continue
        p = row['page_id']
        sheets[sid].add(p)
        strata[sid].add((q, row['lfd_hand'], row['currier_language'], row['illustration_code']))
        types[p].update(row['tokens'])

groups = defaultdict(list)
leaves = {}
for sid, pages in sorted(sheets.items()):
    if len(pages) != 4 or len(strata[sid]) != 1:
        continue
    a, b = sorted({int(p[1:-1]) for p in pages})
    assert pages == {f'f{n}{s}' for n in (a, b) for s in 'rv'}
    leaves[sid] = (a, b)
    groups[next(iter(strata[sid]))].append(sid)
blocks = [g for g in groups.values() if len(g) >= 2]
n = sum(map(len, blocks))
print(len(blocks), 'blocks,', n, 'sheets')
for g in blocks:
    print(' '.join(g))

def similarity(i, j, sides):
    x = types[f'f{leaves[i][0]}{sides[0]}']
    y = types[f'f{leaves[j][1]}{sides[1]}']
    return len(x & y) / sqrt(len(x) * len(y))

def matched(block, perm, sides):
    return fsum(similarity(i, j, sides) for i, j in zip(block, perm))

def contrast(block, perm, sides):
    # Each nonzero rotation of a proposed assignment gives one disjoint
    # alternative. Together they visit every other cell of the block once.
    scores = [matched(block, perm[k:] + perm[:k], sides) for k in range(len(block))]
    return scores[0] - fsum(scores[1:]) / (len(block) - 1)

for sides in ('rr', 'vv', 'vr', 'rv'):
    true = fsum(matched(g, g, sides) for g in blocks)/n
    gain = fsum(contrast(g, g, sides) for g in blocks)/n
    print(sides, f'actual {true:.12f} other {true-gain:.12f} gain {gain:+.12f}')

# Rank two distinct quantities. Permuting the reference set in a block of size k
# multiplies deviations of the matched mean by k/(k-1), so ranks can differ.
for quantity in (matched, contrast):
    choices = [[(quantity(g,p,'rr') + quantity(g,p,'vv'))/(2*n)
                for p in permutations(g)] for g in blocks]
    observed = fsum(c[0] for c in choices)
    greater = tied = 0
    for total, values in enumerate(product(*choices), start=1):
        d = fsum(values) - observed
        greater += d > 1e-10
        tied += abs(d) <= 1e-10
    print('rr/vv', quantity.__name__, f'{observed:.12f}',
          'rank', greater+1, 'ties incl. observed', tied, 'of', total,
          'upper fraction', (greater+tied)/total)
