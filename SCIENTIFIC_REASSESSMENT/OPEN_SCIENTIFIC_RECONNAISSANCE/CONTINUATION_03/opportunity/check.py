"""Run python check.py PACK > opportunities.tsv with Python 3.8 or newer."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import groupby
from math import comb
from pathlib import Path
import csv
import re
import sys

pack = Path(sys.argv[1]).read_bytes()
assert sha256(pack).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
source = pack.decode().split('===== BEGIN SOURCE: ')[1]
assert source.split()[0] == 'ZL3b-n.txt'

# Independently enumerate the strict windows by first isolating clean runs.
windows = defaultdict(list)
pool = defaultdict(Counter)
rows = re.findall(r'^<(f[^,\n]+),.P0>[ \t]+(.+)', source, re.M)
for loc, text in rows:
    for clause, piece in enumerate(text.replace('<%>', '').replace('<$>', '').split('<->')):
        groups = piece.split('.')
        valid = lambda i: bool(re.fullmatch('[A-Za-z0-9]+', groups[i]))
        for clean, indices in groupby(range(len(groups)), valid):
            if not clean:
                continue
            span = list(indices)
            for i in span[:-2]:
                for j in range(i + 2, span[-1] + 1):
                    middle = '.'.join(groups[i+1:j])
                    plain = middle.replace('.', '')
                    windows[groups[i], plain, groups[j]].append((middle, loc, clause, i))
                    pool[plain][middle] += 1

repeated = {key: v for key, v in windows.items() if len(v) > 1}
check = Path(__file__).resolve().parents[1] / 'recurrence' / 'zl.tsv'
with check.open(encoding='utf-8') as stream:
    expected = Counter(tuple(row) for row in list(csv.reader(stream, delimiter='\t'))[1:])
actual = Counter((left, mid, right, loc, str(c), str(i))
                 for (left, _, right), values in repeated.items()
                 for mid, loc, c, i in values)
assert actual == expected and len(repeated) == 88 and sum(actual.values()) == 182

writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
writer.writerow(['left', 'middle_no_dots', 'right', 'multiplicity', 'observed_divisions',
                 'pool_by_division', 'mixed_probability'])
total = Fraction()
eligible = set()
count = observed = 0
for (left, plain, right), values in sorted(repeated.items()):
    k = len(values)
    dist = pool[plain]
    if len(dist) > 1:
        count += 1
        eligible.add(plain)
    choices = comb(sum(dist.values()), k)
    same = sum(comb(n, k) for n in dist.values())
    mixed = Fraction(choices - same, choices)
    total += mixed
    forms = sorted({mid for mid, *_ in values})
    observed += len(forms) > 1
    writer.writerow([left, plain, right, k, ' '.join(forms),
                     ' '.join(f'{s}={n}' for s, n in dist.most_common()), f'{float(mixed):.9f}'])
print(f'{count}/{len(repeated)} keys with alternatives in {len(eligible)} distinct middles. '
      f'Mixed keys observed {observed}, expected {float(total):.6f}.', file=sys.stderr)
