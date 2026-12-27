"""Independent all-four inventory check, using Python 3.10+ only.
Run with python3 check_four.py /path/to/inventories.csv.
"""
import csv
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial, prod

# A type's four-bit mask records its presence on each of the four pages.
# Masks 3 and 12 select whole leaves. Masks 6 and 9 select whole faces.
groups = defaultdict(dict)
with open(sys.argv[1], encoding='utf-8') as source:
    for row in csv.DictReader(source):
        book = groups[row['block']]
        pages = book.setdefault(row['sheet'], {})
        pos = int(row['position'])
        assert pos not in pages
        pages[pos] = {entry.split(':')[0] for entry in row['counts'].split()}
        assert len(pages[pos]) == int(row['types'])
data = {}
for name, book in groups.items():
    assert all(set(p) == {1, 2, 3, 4} for p in book.values())
    masks = defaultdict(lambda: [0]*len(book))
    for sheet, pages in enumerate(book.values()):
        for page, words in pages.items():
            for word in words:
                masks[word][sheet] |= 1 << (page-1)
    data[name] = list(masks.values())
n = sum(map(len, groups.values()))
actual = sum(word.count(15) for block in data.values() for word in block)
print('sheets', n, 'hits', actual, 'mean', actual/n)

# Convolve exact discrete histograms. No simulation or floating-point ties.
def convolve(left, right):
    new = Counter()
    for a, k in left.items():
        for b, j in right.items():
            new[a+b] += k*j
    return new

for rule, keep in [('leaves', 3), ('faces', 6)]:
    move = 15 ^ keep
    gain_dist = raw_dist = Counter({0: 1})
    comparison = Fraction(0)
    for name, block in data.items():
        k = len(groups[name])
        cells = Counter()
        for word in block:
            for i, left in enumerate(word):
                if left & keep == keep:
                    for j, right in enumerate(word):
                        if right & move == move:
                            cells[i, j] += 1
        total = sum(cells.values())
        true = sum(cells[j, j] for j in range(k))
        comparison += Fraction(total-true, k-1)
        raw = Counter()
        gain = Counter()
        for p in permutations(range(k)):
            a = sum(cells[i, j] for i, j in enumerate(p))
            raw[a] += 1
            gain[a - Fraction(total-a, k-1)] += 1
        raw_dist = convolve(raw_dist, raw)
        gain_dist = convolve(gain_dist, gain)
    observed = actual - comparison
    print(rule, 'off-diagonal mean', comparison/n, float(comparison/n),
          'mean difference', observed/n, float(observed/n))
    for label, dist, cutoff in [('difference', gain_dist, observed),
                                ('raw', raw_dist, actual)]:
        more = sum(m for x, m in dist.items() if x > cutoff)
        tied = dist[cutoff]
        count = sum(dist.values())
        assert tied and count == prod(factorial(len(v)) for v in groups.values())
        print(label, 'strictly larger', more, 'tied', tied, 'at least',
              more + tied, 'of', count, 'fraction', (more+tied)/count)

# For each block and type, preserve the four single-page and six joint
# occurrence counts over sheets. Enumerate all possible mask multisets.
bits = (1, 2, 4, 8)
constraints = bits + tuple(a|b for a,b in combinations(bits,2))
def key(word):
    return tuple(sum(m & s == s for m in word) for s in constraints)

@lru_cache(None)
def support(k):
    possible = defaultdict(set)
    for rows in combinations_with_replacement(range(16), k):
        possible[key(rows)].add(rows.count(15))
    return possible

amin = amax = variable = 0
for name, block in data.items():
    available = support(len(groups[name]))
    choices = [available[key(w)] for w in block]
    assert all(w.count(15) in possible for w, possible in zip(block, choices))
    hits = sum(w.count(15) for w in block)
    a, b = sum(map(min, choices)), sum(map(max, choices))
    count = sum(len(z)>1 for z in choices)
    print(name, 'types', len(block), 'hits', hits, 'bounds', a, b,
          'types permitting a different count', count)
    amin += a
    amax += b
    variable += count
print('block-specific types', sum(map(len, data.values())),
      'variable', variable, 'bounds on total hits', amin, amax)
