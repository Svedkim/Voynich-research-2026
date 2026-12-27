"""python -B compare.py PACK PREDICTIONS_CSV [OUTPUT_DIR]  (Python 3.10+)."""
import csv
import hashlib
import itertools
import re
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

pack, published = map(Path, sys.argv[1:3])
out = Path(sys.argv[3]) if len(sys.argv) == 4 else Path('.')
out.mkdir(parents=True, exist_ok=True)
assert hashlib.sha256(pack.read_bytes()).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
source = pack.read_text(encoding='utf-8').split('===== BEGIN SOURCE: ')[1]
assert source.split()[0] == 'ZL3b-n.txt'
sheets = {}
for line in source.splitlines():
    if line.startswith('<f') and '$Q=' in line:
        meta = dict(re.findall(r'\$(\w)=(\w)', line))
        sheets[line[1:line.index('>')]] = meta['Q'] + meta['B']

rows = re.findall(r'^<(f[^,\n]+),.P0>[ \t]+(.+)', source, re.M)
assert len(dict(rows)) == len(rows)
sheet = {r: sheets[r.split('.')[0]] for r, _ in rows}


def windows(n):
    for r, raw in rows:
        raw = raw.replace('<%>', '').replace('<$>', '')
        for part, seg in enumerate(raw.split('<->'), 1):
            groups = seg.split('.')
            for start in range(len(groups) + 1 - n):
                g = groups[start:start+n]
                if all(t.isascii() and t.isalnum() for t in g):
                    yield r, part, start+1, tuple(g)


def index():
    return defaultdict(lambda: defaultdict(list))


triples = list(windows(3))
quads = list(windows(4))
historical_left, historical_right = index(), index()
for r, _, _, (a, b, c) in triples:
    historical_left[a, c][b].append(r)
    historical_right[b, c][a].append(r)


def agree(left, right, excluded):
    result = {}
    for y in sorted(left.keys() & right.keys()):
        valid = [(l, r) for l in left[y] for r in right[y]
                 if len({excluded, sheet[l], sheet[r]}) == 3]
        if valid:
            result[y] = valid
    return result


def refs(pairs, j):
    return ' '.join(sorted({p[j] for p in pairs}))


roster, counts, recovered, multiple = {}, Counter(), [], []
for i, (r, part, start, (a, x, c, d)) in enumerate(quads, 1):
    hit = agree(historical_left[a,c], historical_right[c,d], sheet[r])
    counts[len(hit)] += 1
    if len(hit) > 1:
        multiple.append([i, r, sheet[r], part, start, a, c, d, x, ' '.join(hit)])
    if len(hit) == 1:
        y, = hit
        roster[i] = r, part, start, a, c, d
        recovered.append(['ZL3b-n.txt', r, str(i), '.'.join((a,x,c,d)), y,
                          str(int(x == y)), refs(hit[y],0), refs(hit[y],1)])

with published.open(encoding='utf-8', newline='') as stream:
    old = [row for row in csv.reader(stream) if row[0] == 'ZL3b-n.txt']
assert recovered == old and len(roster) == 64 and len(quads) == 12978
assert sum(int(r[5]) for r in recovered) == 7
print('Identical rows including support lists:', len(old), 'Candidate counts:', counts)

target_rows = {r for r, *_ in roster.values()}
singles, pairs = list(windows(1)), list(windows(2))


def leaders(*parts):
    """Sum the shares in nonempty channels, retaining exact ties."""
    votes = Counter()
    for counts in parts:
        n = sum(counts.values())
        for y, v in counts.items():
            votes[y] += Fraction(v, n)
    best = max(votes.values(), default=None)
    return sorted(y for y in votes if votes[y] == best)


def predict(held, removed, blocked=None):
    # The held sheet is excluded before computing any totals or support sets.
    def train(seq):
        for r, part, start, g in seq:
            if sheet[r] == held or r in removed:
                continue
            if blocked and (r, part) in blocked:
                if any(start <= j < start+len(g) for j in blocked[r,part]):
                    continue
            yield r, g
    freq = Counter(y for r, (y,) in train(singles))
    common = leaders(freq)
    before, after, further = (defaultdict(Counter) for _ in range(3))
    left, right = index(), index()
    for r, (a, b) in train(pairs):
        before[a][b] += 1
        after[b][a] += 1
    for r, (a, b, c) in train(triples):
        further[c][a] += 1
        left[a,c][b].append(r)
        right[b,c][a].append(r)
    for i, (r, part, start, a, c, d) in roster.items():
        if sheet[r] != held:
            continue
        l, h = left[a,c], right[c,d]
        support = agree(l, h, held)
        assert len(support) <= 1
        ac = Counter({y: len(v) for y, v in l.items()})
        cd = Counter({y: len(v) for y, v in h.items()})
        channels = [before[a], after[c], further[d], ac, cd]
        if not removed and not blocked:
            assert all(channels)
        models = dict(overlap=list(support), neighbours=leaders(*channels[:3]),
                      adjacent=leaders(*channels[:2]), triples=leaders(ac, cd),
                      frequency=common)
        yield i, models, freq, channels


def save(name, fields, data):
    with (out / (name + '.csv')).open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(data)


def rank(freq, y):
    return 1 + sum(v > freq[y] for v in freq.values()) if freq[y] else 0


def score(top, x):
    return Fraction(int(x in top), len(top)) if top else Fraction()


held_sheets = sorted({sheet[r] for r in target_rows})
results, summary, details, bysheet = [], [], [], []
# Added after observing that two solutions support one another.
positions = defaultdict(set)
for r, part, start, *_ in roster.values():
    positions[r,part].add(start + 1)
assert sum(map(len, positions.values())) == len(roster)
for run, removed, blocked in [('standard', set(), None), ('purged', target_rows, None),
                              ('positions', set(), positions)]:
    forecasts = {i:(models, freq, ch) for s in held_sheets
                 for i, models, freq, ch in predict(s, removed, blocked)}
    assert forecasts.keys() == roster.keys()
    scores = []
    for i, orig in zip(roster, recovered):
        r, part, start, a, c, d = roster[i]
        models, freq, ch = forecasts[i]
        x = quads[i-1][-1][1]
        if run == 'standard':
            assert models['overlap'] == [orig[4]]
        pos = rank(freq, x)
        rating = {m: score(top, x) for m, top in models.items()}
        scores.append((sheet[r], pos, models, rating))
        results.append([run, i, r, sheet[r], part, start, a, c, d, x, freq[x], pos,
                        *(' '.join(t) for t in models.values()), *rating.values()])
        for y in sorted({x, *itertools.chain.from_iterable(models.values())}):
            details.append([run, i, y, freq[y], rank(freq,y), *[v[y] for v in ch],
                            *(sum(v.values()) for v in ch)])
    for group, subset in [('all', scores),
                          ('top10', [v for v in scores if 1 <= v[1] <= 10]),
                          ('outside10', [v for v in scores if not 1 <= v[1] <= 10]),
                          ('top50', [v for v in scores if 1 <= v[1] <= 50]),
                          ('outside50', [v for v in scores if not 1 <= v[1] <= 50])]:
        for m in models:
            n = len(subset)
            abstain = sum(not v[m] for s, p, v, w in subset)
            ties = sum(len(v[m]) > 1 for s, p, v, w in subset)
            sole = sum(w[m] == 1 for s, p, v, w in subset)
            fraction = sum(w[m] for s, p, v, w in subset)
            upper = sum(w[m] > 0 for s, p, v, w in subset)
            both = sum(w[m] == w['overlap'] == 1 for s, p, v, w in subset)
            only = sum(w['overlap'] == 1 for s, p, v, w in subset) - both
            same = sum(v[m] == v['overlap'] and len(v[m]) == 1 for s, p, v, w in subset)
            summary.append([run, group, m, n, abstain, ties, sole, fraction, upper,
                            same, both, only, sole-both, n-sole-only])
    for held in held_sheets:
        within = [w for s, p, v, w in scores if s == held]
        outside = [w for s, p, v, w in scores if s != held]
        bysheet.append([run, held, len(within),
                        *(sum(w[m] == 1 for w in within) for m in models),
                        *(sum((w['overlap']==1)-(w[m]==1) for w in outside)
                          for m in models if m != 'overlap')])


names = ' '.join(models)
save('multiple', 'ordinal row sheet segment start A C D answer proposals', multiple)
save('masks', 'run ordinal row sheet segment start A C D answer answer_count answer_rank '
     + names + ' ' + ' '.join(m+'_credit' for m in models), results)
save('votes', 'run ordinal group count rank AY YC Y_any_D AYC YCD A_total C_total D_total AC_total CD_total', details)
save('summary', 'run subset model n abstain ties sole_correct fractional upper shared_choice both_correct overlap_only model_only neither', summary)
save('sheets', 'run sheet n ' + names + ' ' +
     ' '.join('delta_without_'+m for m in models if m != 'overlap'), bysheet)

# Locate all original support triples and mark precise reuse of target groups.
support_locations = []
for i, orig in zip(roster, recovered):
    r, part, start, a, c, d = roster[i]
    y = orig[4]
    for side, target, loci in [('left',(a,y,c),orig[6]), ('right',(y,c,d),orig[7])]:
        for s, p, j, g in triples:
            if s in loci.split() and g == target:
                others = [str(k) for k, (q, t, u, *_) in roster.items()
                          if (q,t) == (s,p) and j <= u+1 < j+3]
                support_locations.append([i, side, '.'.join(g), s, sheet[s], p, j,
                                          int(s in target_rows), ' '.join(others)])
save('supports', 'ordinal side triple row sheet segment start tested_row masked_ordinals',
     support_locations)

# Additional sensitivity. Remove one sheet from training AND scoring. Compute
# only needed contexts with a separate, query-first count implementation.
prev, nxt, dist = index(), index(), index()
for r, _, _, (a, b) in pairs:
    prev[a][b].append(r)
    nxt[b][a].append(r)
for r, _, _, (a, b, c) in triples:
    dist[c][a].append(r)


def omit(source, excluded):
    return {y: v for y, rows_for_y in source.items()
            if (v := [r for r in rows_for_y if sheet[r] not in excluded])}


def shares(*contexts):
    return leaders(*(Counter({y:len(v) for y, v in ctx.items()}) for ctx in contexts))


def refit(drop):
    guesses = []
    for j, (i, (r, part, start, a, c, d)) in enumerate(roster.items()):
        if sheet[r] == drop:
            continue
        skip = {sheet[r], drop}
        l, h = omit(historical_left[a,c], skip), omit(historical_right[c,d], skip)
        overlap = list(agree(l, h, sheet[r]))
        near = shares(omit(prev[a], skip), omit(nxt[c], skip), omit(dist[d], skip))
        pooled = shares(l, h)
        if drop is None:
            assert [' '.join(t) for t in (overlap, near, pooled)] == [
                results[j][k] for k in (12,13,15)]
        guesses.append((quads[i-1][-1][1], overlap, near, pooled))
    return [drop or 'none', len(guesses),
            *(sum(len(v[k]) == 0 for v in guesses) for k in (1,2,3)),
            *(sum(len(v[k]) > 1 for v in guesses) for k in (1,2,3)),
            *(sum(v[k] == [v[0]] for v in guesses) for k in (1,2,3))]


save('refit', 'removed n abstain_overlap abstain_neighbours abstain_triples '
     'ties_overlap ties_neighbours ties_triples overlap neighbours triples',
     [refit(None)] + [refit(s) for s in sorted(set(sheet.values()))])
