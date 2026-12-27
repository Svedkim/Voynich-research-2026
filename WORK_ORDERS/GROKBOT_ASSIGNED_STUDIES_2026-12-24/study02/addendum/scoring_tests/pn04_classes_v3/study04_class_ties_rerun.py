import sys, csv, json, itertools, hashlib
sys.dont_write_bytecode = True
from collections import defaultdict
sys.path.insert(0, '/workspace/s2v3_work/snapshot_addendum/scripts')
import s2_target3_network as T3
SRC = __import__('pathlib').Path('/workspace/voynich-study2-prep/scoring_sources/pn04_replay/orig/groups.csv')
rows = list(csv.DictReader(SRC.open()))
frags = []
for (loc, run), items in itertools.groupby(rows, key=lambda t: (t['locus'], t['run'])):
    a = list(items)
    if a[0]['nonprose'] == '0':
        frags.append({'tokens': [x['reading'] for x in a], 'page': loc.split('.')[0], 'bifolio': a[0]['sheet']})
net = T3.Network(frags); E = net.links(); V = net.largest_component(E); Vs = set(V)
adj = defaultdict(set)
for a, b in E:
    if a in Vs and b in Vs:
        adj[a].add(b); adj[b].add(a)
n = len(V)
sub_adj = {i: [j for j in range(n) if V[j] in adj[V[i]]] for i in range(n)}
arts = T3.articulation_two_pieces(list(range(n)), sub_adj)
g3 = {i: net.W[net.starts[V[i]] + 2] for i in range(n)}
cand = sorted(set().union(*[T3.digraphs_in(net.W[s + 2]) for s in net.starts]))
res = []
for p in sorted(arts):
    A, B = arts[p]
    for c in T3._classes(cand, 2):
        am = [any(d in g3[x] for d in c) for x in A]; bm = [any(d in g3[x] for d in c) for x in B]
        if (all(am) and not any(bm)) or (all(bm) and not any(am)):
            res.append((min(len(A), len(B)), p, c))
res.sort(key=lambda r: (-r[0], r[1], r[2]))
print('clean class splits', len(res))
for r in res[:12]: print(r)
print('best smaller-piece value', res[0][0], 'classes attaining it:', [r[2] for r in res if r[0] == res[0][0]])
