"""Rebuild the numeric results in a temporary directory. See README.md for inputs."""
from pathlib import Path
import subprocess,sys,tempfile,shutil,csv,math
base=Path(__file__).resolve().parent
repo,src,pack,res,post=[Path(t).resolve() for t in sys.argv[1:]]
def call(script,*args):return subprocess.check_output([sys.executable,'-B',str(script),*map(str,args)],text=True)
def similar(a,b):
    if a==b:return True
    try:return math.isclose(float(a),float(b),rel_tol=1e-9,abs_tol=1e-9)
    except ValueError:return False
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    for f in base.rglob('*.py'):
        dest=t/f.relative_to(base);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy(f,dest)
    for name in ('order/curvature.py','order/check.py','continuous/pagegradient.py'):call(t/name,repo)
    call(t/'compare.py',src,repo)
    call(t/'hand1.py',pack)
    call(t/'shapes.py')
    print(call(t/'verify_parts.py',pack,res))
    assert call(t/'check_180.py',res,post,repo/'eligibility.csv').strip()==(base/'check_180.txt').read_text().strip()
    n=0
    for f in base.rglob('*.csv'):
        A=list(csv.reader(f.open()));B=list(csv.reader((t/f.relative_to(base)).open()))
        assert len(A)==len(B) and all(len(a)==len(b) and all(similar(x,y) for x,y in zip(a,b)) for a,b in zip(A,B)),f.name
        n+=1
    print(n,'tables reproduced from inputs. Source checks passed.')
