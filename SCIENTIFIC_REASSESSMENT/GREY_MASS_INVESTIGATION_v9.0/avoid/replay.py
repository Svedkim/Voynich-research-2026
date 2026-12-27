import json,collections,hashlib,sys,subprocess as sp,tempfile,pathlib
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
L=[json.loads(x) for x in src.read_text().splitlines()]
v,p,s={},{},{}
def ix(d,x):return d.setdefault(x,len(d)+1)
def group(x):
 return 1 if x['quire_code']=='T' else {'A':3,'B':2,None:4}[x['currier_language']]
def encode(x):return ' '.join(map(str,[ix(p,x['page_id']),ix(s,x['physical_bifolio']),group(x),len(x['tokens'])]+[ix(v,t) for t in x['tokens']]))
data='\n'.join(map(encode,L))+'\n'
assert len(v)<8192
out=Path(__file__).resolve().parent
D=int(sys.argv[2])
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'chains'
 sp.run(['g++','-std=c++17','-O3',str(out/'chains.cpp'),'-o',str(exe)],check=True)
 for i in map(int,sys.argv[3:] or range(1,9)):
  raw=sp.check_output([exe,str(D),str(i)],input=data,text=True)
  print(i,flush=True)
  (out/f'temp_{i}.csv').write_text(raw)
