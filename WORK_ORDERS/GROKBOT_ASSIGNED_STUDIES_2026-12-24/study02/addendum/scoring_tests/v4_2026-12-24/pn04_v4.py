"""v4 checks on the PUBLISHED PN04 input only (not Study #2 data): recovered rule, serial vs parallel
null identity, timing. Usage: pn04_v4.py MODE [args]. Writes only to /workspace/s2v4_work/."""
import sys, csv, json, time, itertools, hashlib, resource, os
sys.dont_write_bytecode = True
CODE = sys.argv[1]
sys.path.insert(0, CODE)
import s2_target3_network as T3
SRC = __import__('pathlib').Path('/workspace/voynich-study2-prep/scoring_sources/pn04_replay/orig/groups.csv')
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == '3682d68fabb7e2a244cbe87e6e9cd1f72bf57fc574562fe65fc8ff760f78b191'

def load():
    rows = list(csv.DictReader(SRC.open()))
    frags = []
    for (loc, run), items in itertools.groupby(rows, key=lambda t: (t['locus'], t['run'])):
        a = list(items)
        if a[0]['nonprose'] != '0':
            continue
        frags.append({'tokens': [x['reading'] for x in a], 'page': loc.split('.')[0], 'bifolio': a[0]['sheet']})
    return frags

def peak_gb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024 / 1024

def children_peak_gb():
    return resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024 / 1024

mode = sys.argv[2]
frags = load()
if mode == 'observed':
    t = time.time(); res = T3.analyze(frags); dt = time.time() - t
    sel = res['selected']
    tied = sel.get('tied_marker_classes') if sel else None
    rec = any(c in T3.RECOVERED_CLASSES for c in (tied or [])) if hasattr(T3, 'RECOVERED_CLASSES') else None
    out = {'code': CODE, 'largest_component': res['largest_component'], 'links': res['links_in_component'],
           'routes': res['routes'], 'selected': sel and sel['digraph'], 'piece_sizes': sel and sel['piece_sizes'],
           'S': res['S'], 'floor': res['floor'], 'tied_marker_classes': tied, 'recovered_v4': rec,
           'single_digraph_diagnostic': res.get('single_digraph_diagnostic'),
           'analyze_seconds': round(dt, 1), 'peak_rss_gb': round(peak_gb(), 3)}
    print(json.dumps(out, indent=1), flush=True)
    __import__('pathlib').Path(sys.argv[3]).write_text(json.dumps(out, indent=1) + '\n')
elif mode == 'nulls':
    workers = int(sys.argv[3]); nv = int(sys.argv[4]); nf = int(sys.argv[5]); dest = sys.argv[6]
    assert nv == nf, 'null_S_lists uses one n for both kinds'
    t = time.time()
    S = T3.null_S_lists(frags, nv, 'page', workers)
    dt = time.time() - t
    out = {'code': CODE, 'workers': workers, 'n_per_kind': nv, 'S': S, 'seconds': round(dt, 1),
           'parent_peak_rss_gb': round(peak_gb(), 3), 'child_peak_rss_gb': round(children_peak_gb(), 3)}
    print(json.dumps(out), flush=True)
    __import__('pathlib').Path(dest).write_text(json.dumps(out, indent=1) + '\n')
