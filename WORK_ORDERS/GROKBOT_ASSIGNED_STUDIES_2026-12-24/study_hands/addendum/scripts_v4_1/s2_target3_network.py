"""Study #2 Target 3 - passage network and unsupervised best-digraph split (Study 04 / Passage
Networks 02-04), with the same search inside every null reconstruction.

Sources: PASSAGE_NETWORKS_04 evidence (PairTest/run.cpp, topology.hpp, routes.hpp, scan.hpp,
prepare.py), PASSAGE_NETWORKS_02/03; prereg section 7.3.

Network
-------
* Fragments: Study #2 passages are 'four-group windows inside eligible prose lines', so every
  eligible line is one fragment and windows never cross a line. (Passage Networks additionally split
  lines at groups it removed as unreadable; Step 4A keeps those groups with ?/@nnn; mapped to x.
  Logged deviation D-T3-1.)
* Passages: every four-group window inside a fragment (start positions j with j + 4 <= length).
* Direct link: windows on disjoint positions (|start difference| >= 4 within a fragment; always
  disjoint across fragments), Levenshtein distance <= 2 per aligned group and <= 4 in total.
* Largest connected component: most passages; ties -> component whose earliest passage comes first
  in reading order (run.cpp). Only non-singleton components are considered, as in run.cpp.
* Links = edges inside the largest component. Gradual routes = routes.hpp 'routes': paths of at
  least one intermediate passage between two disjoint, not directly linked windows a < b (reading
  order), where every step has positive cost and dist(a, v) == dist(a, u) + dist(u, v), with
  distance = sum of the four aligned-group Levenshtein distances.

Unsupervised best-digraph search (prereg 7.3, identical for observed data and every null)
  1. tokens as given (corpus's own tokens);
  2. candidate markers: every character digraph occurring in group three of any four-group window;
  3. candidate junctions: every passage whose removal leaves exactly two pieces of the largest
     component (articulation points);
  4. for each candidate junction and digraph: one piece carries the digraph in group three in every
     passage and the other in none;
  5. select the clean split with the largest smaller piece; ties -> junction whose passage comes
     first in reading order, then digraph in lexicographic order;
  6. no manual choice.

Statistic S = smaller piece of the selected split if that split meets the joint size thresholds
(largest component >= ceil(198 N/198) = N, links >= ceil(325 N/198), routes >= ceil(341 N/198)),
else 0. If there is no clean split, S = 0.
Size floor (UNDERPOWERED, 'closed for now'): largest component < 30, or no clean split, or smaller
piece < 10, or smaller piece < ceil(59 N / 198).

Nulls: 1,999 variable-length (arm 1) and 1,999 fixed-length (arm 2) adjacent-pair-preserving
reconstructions within page strata, ported from run.cpp (free_draw, sweep/fixed). Seeds:
  hub (fixed-length intermediate)  : 20261224
  variable draw i (i = 1..1999)    : 20261224 + 1000000 + i
  fixed draw i (i = 1..1999)       : 20261224 + 2000000 + i
p = (1 + #{S_null >= S_obs}) / (1 + 1999) for each null type.
"""
import math, random
from collections import Counter, defaultdict
from functools import lru_cache

N_NULL = 1999
BASE_SEED = 20261224


@lru_cache(maxsize=None)
def lev(a, b):
    if a == b:
        return 0
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(cur[-1] + 1, prev[j] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def fragments_from_records(records):
    """One fragment per line. Returns list of dict(tokens, page, bifolio)."""
    out = []
    for r in sorted(records, key=lambda r: r['order']):
        out.append({'tokens': list(r['tokens']), 'page': r['page'], 'bifolio': r['bifolio']})
    return out


class Network:
    def __init__(self, fragments):
        self.frags = fragments
        W, F = [], []
        starts = []
        for fi, f in enumerate(fragments):
            base = len(W)
            W.extend(f['tokens']); F.extend([fi] * len(f['tokens']))
            for j in range(0, len(f['tokens']) - 3):
                starts.append(base + j)
        self.W, self.F, self.starts = W, F, starts
        self.start_index = {s: i for i, s in enumerate(starts)}

    def cost(self, i, j):
        W = self.W
        tot = 0
        for k in range(4):
            d = lev(W[i + k], W[j + k])
            if d > 2:
                return None
            tot += d
            if tot > 4:
                return None
        return tot

    def links(self):
        S = self.starts
        E = []
        n = len(S)
        for x in range(n):
            i = S[x]
            for y in range(x + 1, n):
                j = S[y]
                if self.F[i] == self.F[j] and j - i < 4:
                    continue
                if self.cost(i, j) is not None:
                    E.append((x, y))
        return E

    def largest_component(self, E):
        parent = list(range(len(self.starts)))
        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]; a = parent[a]
            return a
        deg = Counter()
        for a, b in E:
            deg[a] += 1; deg[b] += 1
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra
        comps = defaultdict(list)
        for v in range(len(self.starts)):
            if deg[v] > 0:
                comps[find(v)].append(v)
        if not comps:
            return []
        groups = sorted(comps.values(), key=lambda g: (-len(g), min(g)))
        return sorted(groups[0])


def articulation_two_pieces(nodes, adj):
    """For each node p, if removing p leaves exactly two connected pieces of the component,
    return (piece_a, piece_b). Iterative DFS."""
    res = {}
    nodeset = set(nodes)
    for p in nodes:
        if len(adj[p]) < 2:
            continue
        seen = {p}
        pieces = []
        for s in adj[p]:
            if s in seen:
                continue
            stack = [s]; seen.add(s); comp = [s]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v); stack.append(v); comp.append(v)
            pieces.append(comp)
        if len(pieces) == 2 and len(seen) == len(nodeset):
            res[p] = pieces
    return res


def dist_matrix(net, V):
    W = net.W
    S = [net.starts[v] for v in V]
    n = len(V)
    D = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            d = sum(lev(W[S[u] + k], W[S[v] + k]) for k in range(4))
            D[u][v] = D[v][u] = d
    return D


def count_routes(net, V, adj):
    """routes.hpp 'routes' count."""
    S = [net.starts[v] for v in V]
    n = len(V)
    D = dist_matrix(net, V)
    idx = {v: i for i, v in enumerate(V)}
    A = [sorted(idx[w] for w in adj[v]) for v in V]
    linked = set()
    for u in range(n):
        for v in A[u]:
            linked.add((min(u, v), max(u, v)))
    routes = 0
    path = []
    for a in range(n):
        found = Counter()
        def visit(u):
            nonlocal routes
            path.append(u)
            if len(path) > 2 and S[u] >= S[a] + 4 and (min(a, u), max(a, u)) not in linked:
                routes += 1; found[u] += 1
            for v in A[u]:
                if D[u][v] > 0 and D[a][v] == D[a][u] + D[u][v]:
                    visit(v)
            path.pop()
        visit(a)
    return routes


def digraphs_in(tok):
    return {tok[i:i + 2] for i in range(len(tok) - 1)}


RECOVERED_CLASSES = ('ch', 'sh', 'ch+sh')
MARKER_SEARCH = 'digraph_classes_up_to_2'   # Kim-approved amendment 4 (24 December 2026, 19:16 Oslo, message t3546u)
# 'single_digraph' = prereg 7.3 as written (kept only as a labelled diagnostic).


def _classes(cand, max_size=2):
    out = [(d,) for d in cand]
    if max_size >= 2:
        out += [(a, b) for i, a in enumerate(cand) for b in cand[i + 1:]]
    return out


def best_digraph_split(net, V, adj, mode=None):
    """Unsupervised marker search. mode 'digraph_classes_up_to_2' (Kim-approved amendment 4): candidate markers are
    every single digraph and every unordered pair of distinct digraphs occurring in group three of any
    four-group window; a passage carries a class if its group three contains at least one digraph of
    the class (as Study 04 scan.hpp treats the class {ch, sh}). mode 'single_digraph': prereg 7.3 as
    written. Selection: clean split with the largest smaller piece; ties -> junction earliest in
    reading order, then class in lexicographic order (single digraphs sort before pairs starting with
    the same digraph)."""
    mode = mode or MARKER_SEARCH
    W = net.W
    g3 = {i: W[net.starts[v] + 2] for i, v in enumerate(V)}
    cand = set()
    for s in net.starts:
        cand |= digraphs_in(W[s + 2])
    cand = sorted(cand)
    sub_nodes = list(range(len(V)))
    sub_adj = {i: [j for j in range(len(V)) if V[j] in adj[V[i]]] for i in sub_nodes}
    arts = articulation_two_pieces(sub_nodes, sub_adj)
    n = len(V)
    full = (1 << n) - 1
    best = None
    n_clean = 0
    clean_all = []   # v4: every clean (junction_local, '+'-joined class, smaller piece), for the tied set
    splits = []
    for p in sorted(arts):
        A, B = arts[p]
        splits.append((p, A, B))
    if splits:
        masks = {d: sum(1 << x for x in sub_nodes if d in g3[x]) for d in cand}
        classes = _classes(cand, 2 if mode == 'digraph_classes_up_to_2' else 1)
        cmask = {c: (masks[c[0]] if len(c) == 1 else masks[c[0]] | masks[c[1]]) for c in classes}
        for p, A, B in splits:
            am = sum(1 << x for x in A); bm = sum(1 << x for x in B)
            m = min(len(A), len(B))
            for c in classes:
                mk = cmask[c]
                a_all = (am & mk) == am; a_none = (am & mk) == 0
                b_all = (bm & mk) == bm; b_none = (bm & mk) == 0
                if (a_all and b_none) or (b_all and a_none):
                    n_clean += 1
                    clean_all.append((p, '+'.join(c), m))
                    key = (-m, p, c)
                    if best is None or key < best[0]:
                        best = (key, {'junction_local': p, 'junction_start': net.starts[V[p]],
                                      'digraph': '+'.join(c), 'marker_class': list(c),
                                      'piece_sizes': sorted([len(A), len(B)]),
                                      'smaller_piece': m,
                                      'marked_side_size': len(A) if a_all else len(B)})
    sel = best[1] if best else None
    if sel is not None:
        # v4 (Kim-approved 22:42): classes tied at the selected split = clean classes at the SAME
        # junction with the SAME smaller piece. Reported only; selection and S are unchanged.
        sel['tied_marker_classes'] = sorted({c for (pp, c, mm) in clean_all
                                             if pp == sel['junction_local'] and mm == sel['smaller_piece']})
    return {'n_candidate_junctions': len(arts), 'n_clean_pairs': n_clean, 'marker_search': mode,
            'n_candidate_digraphs': len(cand),
            'selected': sel}


def scaled_up(x, N):
    return math.ceil(x * N / 198 - 1e-12)


def analyze(fragments, with_routes=True):
    net = Network(fragments)
    E = net.links()
    V = net.largest_component(E)
    Vs = set(V)
    adj = defaultdict(set)
    m = 0
    for a, b in E:
        if a in Vs and b in Vs:
            adj[a].add(b); adj[b].add(a); m += 1
    N = len(V)
    res = {'eligible_windows': len(net.starts), 'all_links': len(E), 'largest_component': N,
           'links_in_component': m}
    routes = count_routes(net, V, adj) if (with_routes and N > 0) else 0
    res['routes'] = routes
    split = best_digraph_split(net, V, adj) if N > 0 else {'selected': None,
                                                          'n_candidate_junctions': 0, 'n_clean_pairs': 0}
    res.update(split)
    if N > 0 and MARKER_SEARCH == 'digraph_classes_up_to_2':
        d = best_digraph_split(net, V, adj, mode='single_digraph')['selected']
        res['single_digraph_diagnostic'] = {'digraph': d['digraph'], 'smaller_piece': d['smaller_piece']} if d else None
    else:
        res['single_digraph_diagnostic'] = None
    sel = split['selected']
    joint_ok = (N > 0 and m >= scaled_up(325, N) and routes >= scaled_up(341, N))
    res['joint_size_thresholds'] = {'component_min': N, 'links_min': scaled_up(325, N) if N else None,
                                    'routes_min': scaled_up(341, N) if N else None,
                                    'met': joint_ok}
    res['S'] = sel['smaller_piece'] if (sel and joint_ok) else 0
    smaller = sel['smaller_piece'] if sel else 0
    floor_scaled = scaled_up(59, N) if N else None
    reasons = []
    if N < 30:
        reasons.append('largest component < 30')
    if sel is None:
        reasons.append('no clean split')
    else:
        if smaller < 10:
            reasons.append('smaller piece < 10')
        if smaller < floor_scaled:
            reasons.append(f'smaller piece < ceil(59/198*N) = {floor_scaled}')
    res['floor'] = {'smaller_piece': smaller, 'scaled_min_smaller': floor_scaled,
                    'underpowered': bool(reasons), 'reasons': reasons}
    return res


# ------------------------------------------------------------------ null reconstructions (run.cpp)
def _strata(fragments, key='page'):
    pools = defaultdict(list)
    for i, f in enumerate(fragments):
        pools[f[key]].append(i)
    return [pools[k] for k in sorted(pools)]


def free_draw(fragments, rng, key='page'):
    """Arm 1 (variable length): uniform successor reassignment at each form within page stratum;
    keeps each fragment start, directed internal pairs, terminal multiset, fragment count."""
    doc = [list(f['tokens']) for f in fragments]
    redraws = 0
    for ids in _strata(fragments, key):
        seq, starts, after = [], [], []
        bins = defaultdict(list)
        for a, i in enumerate(ids):
            starts.append(len(seq))
            for w in fragments[i]['tokens']:
                n = len(seq); bins[w].append(n); seq.append(w); after.append(n + 1)
            after[-1] = -1
        binlist = [v for w, v in bins.items() if len(v) > 1]
        while True:
            succ = list(after)
            for v in binlist:
                for k in range(len(v) - 1, 0, -1):
                    b = rng.randrange(k + 1)
                    succ[v[k]], succ[v[b]] = succ[v[b]], succ[v[k]]
            used = 0
            rows = []
            for a, i in enumerate(ids):
                row = []; u = starts[a]
                while u >= 0:
                    row.append(seq[u]); used += 1; u = succ[u]
                rows.append(row)
            if used == len(succ):
                break
            redraws += 1
        for i, row in zip(ids, rows):
            doc[i] = row
    return doc, redraws


def _sweep(doc, ids, rev, rng):
    positions = defaultdict(list)
    for i in ids:
        for k in range(1, len(doc[i])):
            positions[k].append(i)
    for k in sorted(positions):
        v = positions[k]
        word = (lambda i: doc[i][len(doc[i]) - 1 - k]) if rev else (lambda i: doc[i][k])
        v = sorted(v, key=word)
        l = 0
        while l < len(v):
            j = l + 1
            while j < len(v) and word(v[j]) == word(v[l]):
                j += 1
            for t in range(j - 1, l, -1):
                i = v[t]; b = v[rng.randrange(l, t + 1)]
                if i != b:
                    for q in range(k):
                        x = len(doc[i]) - 1 - q if rev else q
                        y = len(doc[b]) - 1 - q if rev else q
                        doc[i][x], doc[b][y] = doc[b][y], doc[i][x]
            l = j


def fixed_pass(doc, fragments, back, rng, key='page'):
    for ids in _strata(fragments, key):
        for i in range(6):
            _sweep(doc, ids, ((i % 2) == 1) ^ back, rng)


def make_hub(fragments, key='page'):
    hub = [list(f['tokens']) for f in fragments]
    fixed_pass(hub, fragments, False, random.Random(BASE_SEED), key)
    return hub


def null_documents(fragments, kind, n=N_NULL, key='page'):
    """Yield n reconstructed fragment lists (kind 'variable' or 'fixed')."""
    if kind == 'variable':
        for i in range(1, n + 1):
            rng = random.Random(BASE_SEED + 1000000 + i)
            doc, _ = free_draw(fragments, rng, key)
            yield [dict(f, tokens=doc[j]) for j, f in enumerate(fragments)]
    elif kind == 'fixed':
        hub = make_hub(fragments, key)
        for i in range(1, n + 1):
            rng = random.Random(BASE_SEED + 2000000 + i)
            doc = [list(r) for r in hub]
            fixed_pass(doc, fragments, True, rng, key)
            yield [dict(f, tokens=doc[j]) for j, f in enumerate(fragments)]
    else:
        raise ValueError(kind)


def margins(fragments, kind, key='page'):
    """Invariants each null must preserve (for checks)."""
    out = {}
    for ids in _strata(fragments, key):
        pairs, starts, ends, lens = Counter(), Counter(), Counter(), []
        for i in ids:
            t = fragments[i]['tokens']
            if not t:
                continue
            starts[t[0]] += 1; ends[t[-1]] += 1; lens.append(len(t))
            for a, b in zip(t, t[1:]):
                pairs[(a, b)] += 1
        out[str(ids[0])] = {'pairs': pairs, 'starts': starts, 'ends': ends,
                            'lengths': sorted(lens), 'n_frag': len(ids)}
    return out


def p_value(S_obs, null_S):
    return (1 + sum(1 for s in null_S if s >= S_obs)) / (1 + len(null_S))


# ---- v4 parallel null evaluation (Kim-approved 22:42, runtime amendment) ----
# Each null reconstruction i of each kind is generated from its own fixed seed
# (variable: BASE_SEED + 1000000 + i; fixed: hub from BASE_SEED, then BASE_SEED + 2000000 + i),
# exactly as null_documents() does serially. Workers are forked, receive the fragment list once,
# and return S for one (kind, i). Results are placed by (kind, i), so the S lists are in the same
# order as the serial loop whatever the scheduling. workers <= 1 runs the original serial loop.
import os
PEAK_RSS_PER_T3_GB = 1.6          # measured PN04 analysis peak RSS (addendum v3)
MEMORY_BUDGET_GB = 10.0          # keep well under the box's 15 GB


def worker_cap():
    # Safe worker cap: at most nproc - 1, and at most floor(MEMORY_BUDGET_GB / PEAK_RSS_PER_T3_GB).
    cpu_cap = max(1, (os.cpu_count() or 1) - 1)
    mem_cap = max(1, int(MEMORY_BUDGET_GB // PEAK_RSS_PER_T3_GB))
    return min(cpu_cap, mem_cap)


def default_workers():
    env = os.environ.get('STUDY02_WORKERS')
    if env:
        return resolve_workers(int(env))
    return worker_cap()


def resolve_workers(w):
    if w is None:
        return default_workers()
    w = int(w)
    if w < 1:
        raise ValueError('workers must be >= 1')
    if w > worker_cap():
        raise SystemExit(f'REFUSED: workers={w} exceeds the safe cap {worker_cap()} '
                         f'(nproc-1 and memory budget {MEMORY_BUDGET_GB} GB)')
    return w


_W_FRAGS = None
_W_KEY = None
_W_HUB = None


def _w_init(frags, key, hub):
    global _W_FRAGS, _W_KEY, _W_HUB
    _W_FRAGS, _W_KEY, _W_HUB = frags, key, hub


def _w_null_S(task):
    import random
    kind, i = task
    fragments = _W_FRAGS
    if kind == 'variable':
        doc, _ = free_draw(fragments, random.Random(BASE_SEED + 1000000 + i), _W_KEY)
    elif kind == 'fixed':
        doc = [list(r) for r in _W_HUB]
        fixed_pass(doc, fragments, True, random.Random(BASE_SEED + 2000000 + i), _W_KEY)
    else:
        raise ValueError(kind)
    d = [dict(f, tokens=doc[j]) for j, f in enumerate(fragments)]
    return kind, i, analyze(d)['S']


def null_S_lists(frags, n_null, stratum_key='page', workers=1, kinds=('variable', 'fixed')):
    # Return {kind: [S_1, ..., S_n]} identical to the serial
    # [analyze(d)['S'] for d in null_documents(frags, kind, n_null, stratum_key)].
    workers = int(workers)
    if workers <= 1:
        return {kind: [analyze(d)['S'] for d in null_documents(frags, kind, n_null, stratum_key)]
                for kind in kinds}
    import multiprocessing as mp
    hub = make_hub(frags, stratum_key) if 'fixed' in kinds else None
    tasks = [(kind, i) for kind in kinds for i in range(1, n_null + 1)]
    out = {kind: [None] * n_null for kind in kinds}
    ctx = mp.get_context('fork')
    with ctx.Pool(workers, initializer=_w_init, initargs=(frags, stratum_key, hub)) as pool:
        for kind, i, S in pool.imap_unordered(_w_null_S, tasks, chunksize=1):
            out[kind][i - 1] = S
    for kind in kinds:
        assert all(s is not None for s in out[kind]), 'missing null result'
    return out


def score_target3(records, n_null=N_NULL, run_nulls=True, stratum_key='page', workers=1):
    frags = fragments_from_records(records)
    obs = analyze(frags)
    res = {'observed': obs, 'n_null_requested': n_null}
    under = obs['floor']['underpowered']
    if run_nulls and not under:
        nulls = {}
        Slists = null_S_lists(frags, n_null, stratum_key, workers)
        for kind in ('variable', 'fixed'):
            Ss = Slists[kind]
            nulls[kind] = {'p': p_value(obs['S'], Ss), 'S_null_max': max(Ss) if Ss else None,
                           'S_null_nonzero': sum(1 for s in Ss if s > 0), 'n': len(Ss)}
        res['nulls'] = nulls
        res['shows_split'] = bool(obs['S'] > 0 and all(v['p'] <= 0.005 for v in nulls.values()))
    elif under:
        res['nulls'] = None
        res['shows_split'] = False
        res['status'] = 'UNDERPOWERED (closed for now)'
    sel = obs['selected']
    res['selected_digraph'] = sel['digraph'] if sel else None
    res['marker_search'] = MARKER_SEARCH
    cls = set(sel['marker_class']) if sel else set()
    res['marker_rule_selected_label_ch_sh'] = bool(cls) and cls <= {'ch', 'sh'}   # v3 label-based rule, kept for disclosure
    tied = list(sel.get('tied_marker_classes', [])) if sel else []
    res['tied_marker_classes'] = tied
    res['marker_rule_ch_sh'] = any(t in RECOVERED_CLASSES for t in tied)
    res['marker_rule_note'] = ('recovered iff ch+sh, ch or sh is among the classes tied at the selected '
                               'split (same junction and same smaller piece); the lexicographic tie-break '
                               'still selects the reported label and is disclosed; S does not depend on the '
                               'label. Kim-approved 24 December 2026, 22:42 Oslo. Marker search over classes '
                               'of up to two digraphs, Kim-approved amendment 4')
    return res


def band_t3(result):
    """Comparator passes Target 3 iff it shows the split under its own selected digraph."""
    return {'pass': bool(result.get('shows_split')),
            'status': result.get('status', 'powered'),
            'selected_digraph': result.get('selected_digraph')}
