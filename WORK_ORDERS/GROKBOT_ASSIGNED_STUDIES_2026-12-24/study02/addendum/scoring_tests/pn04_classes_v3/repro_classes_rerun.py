import sys, csv, json, time, itertools, hashlib, bisect
sys.dont_write_bytecode = True
from collections import defaultdict
sys.path.insert(0, '/workspace/s2v3_work/snapshot_addendum/scripts')
import s2_target3_network as T3
SRC = __import__('pathlib').Path('/workspace/voynich-study2-prep/scoring_sources/pn04_replay/orig/groups.csv')
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == '3682d68fabb7e2a244cbe87e6e9cd1f72bf57fc574562fe65fc8ff760f78b191'
rows = list(csv.DictReader(SRC.open()))
frags = []
for (loc, run), items in itertools.groupby(rows, key=lambda t: (t['locus'], t['run'])):
    a = list(items)
    if a[0]['nonprose'] != '0':
        continue
    frags.append({'tokens': [x['reading'] for x in a], 'page': loc.split('.')[0], 'bifolio': a[0]['sheet'],
                  'locus': loc, 'grp0': int(a[0]['group']), 'g0': int(a[0]['index'])})
out = {}
t = time.time(); net = T3.Network(frags); E = net.links(); t_links = time.time() - t
V = net.largest_component(E)
bases = []; base = 0
for f in frags:
    bases.append(base); base += len(f['tokens'])
def loc(v):
    st = net.starts[v]; k = bisect.bisect_right(bases, st) - 1
    f = frags[k]; return f"{f['locus'].split(',')[0]}:{f['grp0'] + st - bases[k]}-{f['grp0'] + st - bases[k] + 3}"
for mode in ('single_digraph', 'digraph_classes_up_to_2'):
    T3.MARKER_SEARCH = mode
    t = time.time(); res = T3.analyze(frags); dt = time.time() - t
    sel = res['selected']
    out[mode] = {'largest_component': res['largest_component'], 'links_in_component': res['links_in_component'],
                 'all_links': res['all_links'], 'routes': res['routes'], 'selected': sel,
                 'junction_location': loc(V[sel['junction_local']]) if sel else None,
                 'S': res['S'], 'floor': res['floor'], 'n_candidate_digraphs': res.get('n_candidate_digraphs'),
                 'n_candidate_junctions': res['n_candidate_junctions'], 'n_clean_pairs': res['n_clean_pairs'],
                 'single_digraph_diagnostic': res.get('single_digraph_diagnostic'),
                 'analyze_seconds': round(dt, 1)}
    print(mode, json.dumps(out[mode], default=str), flush=True)
out['link_search_seconds'] = round(t_links, 1)
__import__('pathlib').Path('/workspace/s2v3_work/repro_study04_classes_rerun_results.json').write_text(json.dumps(out, indent=1, default=str) + '\n')
