"""Recalculate all study tables. Input can be a project pack or a directory with two IVTFF files."""
from pathlib import Path
import hashlib,sys,tempfile,subprocess,os
base=Path(__file__).resolve().parent
source=Path(sys.argv[1]).resolve()
def measure():return {str(p.relative_to(base)):hashlib.sha256(p.read_bytes()).hexdigest() for d in ['model','early','mirrors','late','coord'] for p in (base/d).glob('*.tsv')}
if __name__=='__main__':
 assert __debug__
 os.environ['PYTHONUTF8']='1'
 before=measure()
 with tempfile.TemporaryDirectory() as td:
  if source.is_dir():
   buf=b''
   for name in ['ZL3b-n.txt','IT2a-n.txt']:
    b=(source/name).read_bytes()
    buf+=f'===== BEGIN SOURCE: {name} =====\nSHA256: {hashlib.sha256(b).hexdigest()}\nBYTES: {len(b)}\n\n'.encode()+b+f'\n===== END SOURCE: {name} =====\n'.encode()
   source=Path(td)/'input.txt';source.write_bytes(buf)
  for name in ['model/check.py','early/structural.py','mirrors/mirror.py','late/compare.py','coord/crosswalk.py','coord/bridge.py','coord/change.py','coord/skip.py']:
   print('Running',name,flush=True)
   subprocess.run([sys.executable,'-B',str(base/name),str(source)],check=True)
 after=measure()
 changed=[p for p in sorted(set(before)|set(after)) if before.get(p)!=after.get(p)]
 print(len(after),'tables. Changed files',changed)
 if changed:raise SystemExit(1)
