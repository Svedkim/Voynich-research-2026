"""Fetch the pinned public-domain reference editions. Run from the package directory.
For offline use stage the six raw Git blobs as ref<ID> and the archive as refnltk.
"""
from pathlib import Path
import urllib.request,hashlib,json,zipfile,runpy
D=Path(__file__).resolve().parent
for id,d in json.loads((D/'public_inputs.json').read_text()).items():
 p=D/('ref'+id)
 url="https://raw.githubusercontent.com/{repo}/{commit}/{path}".format(**d)
 raw=p.read_bytes() if p.exists() else urllib.request.urlopen(url,timeout=120).read()
 assert hashlib.sha1(b'blob %d\0'%len(raw)+raw).hexdigest()==d['blob'],id
 if not p.exists():p.write_bytes(raw)
with zipfile.ZipFile(D/'refnltk') as z:
 (D/'gutenberg').mkdir(exist_ok=True)
 for m in z.namelist():
  if m.startswith('gutenberg/') and m.endswith('.txt') and len(Path(m).parts)==2:
   (D/'gutenberg'/Path(m).name).write_bytes(z.read(m))
runpy.run_path(str(D/'extract.py'))
for line in (D/'References.sha256').read_text().splitlines():
 expected,name=line.split()
 assert hashlib.sha256((D/name).read_bytes()).hexdigest()==expected,name
print('Reference inputs verified.')
