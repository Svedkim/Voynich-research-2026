import sys, csv, itertools, bisect
sys.dont_write_bytecode = True
from collections import defaultdict, Counter
sys.path.insert(0, '/workspace/s2v3_work/snapshot_addendum/scripts')
import s2_target3_network as T3
SRC = '/workspace/voynich-study2-prep/scoring_sources/pn04_replay/orig/groups.csv'
rows = list(csv.DictReader(open(SRC)))
frags = []
for (loc, run), items in itertools.groupby(rows, key=lambda t: (t['locus'], t['run'])):
    a = list(items)
    if a[0]['nonprose'] == '0':
        frags.append({'tokens': [x['reading'] for x in a], 'page': loc.split('.')[0], 'bifolio': a[0]['sheet'], 'locus': loc})
net = T3.Network(frags); E = net.links(); V = net.largest_component(E); Vs = set(V)
adj = defaultdict(set)
for a, b in E:
    if a in Vs and b in Vs:
        adj[a].add(b); adj[b].add(a)
n = len(V)
sub_adj = {i: [j for j in range(n) if V[j] in adj[V[i]]] for i in range(n)}
arts = T3.articulation_two_pieces(list(range(n)), sub_adj)
g3 = {i: net.W[net.starts[V[i]] + 2] for i in range(n)}
A, B = arts[99]
print('pieces', len(A), len(B))
for side, S in (('A', A), ('B', B)):
    c = Counter(g3[x] for x in S)
    print(side, len(S), c.most_common(12))
for cls in (('ch','sh'), ('hd','he')):
    am = sum(any(d in g3[x] for d in cls) for x in A); bm = sum(any(d in g3[x] for d in cls) for x in B)
    print(cls, 'marked in A', am, 'marked in B', bm)
# do hd/he co-occur with ch/sh?
allc = Counter()
for x in range(n):
    w = g3[x]
    allc[(any(d in w for d in ('ch','sh')), any(d in w for d in ('hd','he')))] += 1
print('component (ch|sh present, hd|he present):', dict(allc))
# which side is marked by ch/sh
