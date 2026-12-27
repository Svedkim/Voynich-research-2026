"""Cross-check the attribution from Study 180 Hand 1 by direct counting.

Run python3 -B check_pairs.py /path/to/hand1_directory /path/to/corpus_pack.txt
The directory must contain the archived hand1.py parser. The output CSV is
written next to this script. No raw words are stored in the CSV.

The two pages of a leaf are pooled before scoring. For each instance of a
focal pair within a spelling, count occurrences of the pair in all *other*
spellings in the companion and paragraph-matched background. Count occurrences
in identical spellings separately. The focal page multiplicity cancels from
the original harmonic weights. This check shares the normalized inputs with
the main analysis and supplies a computational check, not another sample.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from math import fsum, sqrt, isclose
import csv
import re
import sys


def load_reader(folder, pack):
    import importlib.util
    spec = importlib.util.spec_from_file_location("sheet_reader", folder / "hand1.py")
    module = importlib.util.module_from_spec(spec)
    argv = sys.argv
    try:
        sys.argv = ["hand1.py", str(pack)]
        spec.loader.exec_module(module)
    finally:
        sys.argv = argv
    return module.read


def evaluate(name, reader):
    pages, sheets = reader(name)
    assert len(pages) == 95 and all(q != 'M1' and q[0] != 'T' for q in sheets.values())
    # Keys (pair, word). A word with two identical pairs contributes twice.
    counts = defaultdict(Counter)
    by_sheet = defaultdict(Counter)
    sheet_of = {}
    roles = defaultdict(Counter)
    global_count = Counter()
    for p, lines in pages.items():
        if re.fullmatch(r'f[0-9]+[rv]', p):
            leaf = int(p[1:-1])
            assert sheet_of.setdefault(leaf, sheets[p]) == sheets[p]
        else:
            leaf = None  # Fold-outs enter only the reference and pair weights.
        for k, (opening, words) in enumerate(lines):
            role = 'first' if opening else 'last' if k+1==len(lines) or lines[k+1][0] else 'mid'
            for word in words:
                for pair in zip(('^',)+word, word+('$',)):
                    global_count[pair] += 1
                    by_sheet[sheets[p], role][pair, word] += 1
                    if leaf is not None:
                        counts[leaf][pair, word] += 1
                        roles[leaf][role] += 1

    def marginals(bag):
        out = Counter()
        for (pair, _), n in bag.items():
            out[pair] += n
        return out

    @lru_cache(None)
    def pool(excluded, role):
        bag = Counter()
        for (s, r), values in by_sheet.items():
            if s not in excluded and r == role:
                bag.update(values)
        return bag, marginals(bag), sum(bag.values())

    # Result channels per pair: partner obs/exp, neighbour obs/exp.
    different = [Counter() for _ in range(4)]
    identical = [Counter() for _ in range(4)]
    focal = []
    for x, s in sorted(sheet_of.items()):
        peers = [j for j, t in sheet_of.items() if t == s and j != x]
        adjacent = [j for j, t in sheet_of.items() if abs(j-x)==1 and t[0]==s[0] and t != s]
        if len(peers) != 1 or abs(peers[0]-x)==1 or not adjacent:
            continue
        focal.append(x)
        m, n = [sum(sum(roles[j].values()) for j in group) for group in [peers, adjacent]]
        assert m*n > 0
        for group, weight, channel in [(peers, n/(m+n), 0), (adjacent, m/(m+n), 2)]:
            for y in group:
                observed = marginals(counts[y])
                excluded = frozenset([s, sheet_of[y]])
                for (pair, word), hits in counts[x].items():
                    coefficient = weight * hits / sqrt(global_count[pair])
                    same = counts[y][pair, word]
                    identical[channel][pair] += coefficient * same
                    different[channel][pair] += coefficient * (observed[pair] - same)
                    for role, amount in roles[y].items():
                        ref, marginal, size = pool(excluded, role)
                        expected_weight = coefficient * amount / size
                        same = ref[pair, word]
                        identical[channel+1][pair] += expected_weight * same
                        different[channel+1][pair] += expected_weight * (marginal[pair] - same)
    assert focal == [1,2,3,6,7,8,9,10,11,14,15,16,17,18,19,22,23,24,27,30,35,38,51,54]

    a,b,c,d = [fsum(left.values()) + fsum(right.values())
               for left, right in zip(identical, different)]
    ratio = (a/b)/(c/d)

    def component(channels, pair):
        u,v,w,z = [values[pair] for values in channels]
        return ((u-v)/b - (w-z)/d)/(c/d)

    other = {pair: component(different, pair) for pair in global_count}
    same = {pair: component(identical, pair) for pair in global_count}
    subtotal = fsum(other.values())
    assert isclose(subtotal + fsum(same.values()), ratio - 1, abs_tol=1e-11)
    archived = {'ZL3b-n': (1.0759611930, .0598216966),
                'IT2a-n': (1.0748222681, .0589665978)}
    assert max(abs(x-y) for x,y in zip([ratio, subtotal], archived[name])) < 1e-9
    print(name, 'R', ratio, 'different-spelling contribution', subtotal)
    for pair in sorted(global_count, key=lambda b:(-other[b], b)):
        yield dict(source=name, left=pair[0], right=pair[1], occurrences=global_count[pair],
                   different_R_minus_1=round(other[pair], 14),
                   identical_R_minus_1=round(same[pair], 14),
                   fraction_of_net_different=round(other[pair]/subtotal, 12))


if __name__ == '__main__':
    read = load_reader(*map(Path,sys.argv[1:]))
    rows = [row for source in ['ZL3b-n','IT2a-n'] for row in evaluate(source, read)]
    with Path(__file__).with_name('checked_pairs.csv').open('w', newline='', encoding='utf8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
