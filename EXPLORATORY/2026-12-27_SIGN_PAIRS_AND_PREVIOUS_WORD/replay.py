"""Regenerate all CSV tables away from the published copy. Pass corpus pack and sheet study dir."""
from pathlib import Path
import csv,math,shutil,sys,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
base=Path(__file__).resolve().parent
pack,d=[Path(x).resolve() for x in sys.argv[1:]]
assert (d/'hand1.py').is_file()
with tempfile.TemporaryDirectory() as td:
    t=Path(td)
    for p in base.rglob('*.py'):
        target=t/p.relative_to(base);target.parent.mkdir(exist_ok=True);shutil.copy(p,target)
    def run(task):
        for name in task:
            args=[d,pack] if name=='check_pairs' else [pack,d] if name in ['pairs','priorword/check'] else [pack]
            subprocess.run([sys.executable,'-B',str(t/(name+'.py')),*args],check=True)
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(run,[['check_pairs','pairs','tails'],['epi_review/rebuild','link'],['priorword/previous','priorword/controls','priorword/repeats','priorword/check']]))
    def eq(a,b):
        if a==b:return True
        try:return math.isclose(float(a),float(b),abs_tol=1e-9,rel_tol=1e-9)
        except ValueError:return False
    files=list(base.rglob('*.csv'))
    for p in files:
        aa,bb=(list(csv.reader(f.open(encoding='utf8'))) for f in [p,t/p.relative_to(base)])
        assert len(aa)==len(bb) and all(len(a)==len(b) and all(eq(x,y) for x,y in zip(a,b)) for a,b in zip(aa,bb)),p.name
    print('Recomputed',len(files),'tables with agreement to 1e-9.')
    for reading in ['ZL3b-n','IT2a-n']:
        r=[z for z in csv.DictReader((base/'attribution.csv').open()) if z['source']==reading]
        v=next(z for z in csv.DictReader((d/'decomposition.csv').open()) if z['source']==reading and z['sample']=='published' and not z['omit'])
        for k,m in [('diff','other_component'),('identical','exact_component')]:assert abs(sum(float(z[k]) for z in r)-float(v[m]))<1e-9
        print(reading,'matches the previous study.')
