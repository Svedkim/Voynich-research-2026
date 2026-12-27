"""Reassemble the v0.3 evidence only. Exclusive output creation. Standard library."""
from hashlib import sha256
from pathlib import Path
import zipfile

here = Path(__file__).resolve().parent
name = 'Voynich_Option_B_Full_Evidence_v0.3.zip'
out = here / name
expected = {path: value for value, path in
            (line.split('  ',1) for line in (here/'SHA256SUMS').read_text().splitlines())}
pieces = []
for i in range(1,13):
    path = f'parts/{name}.part{i:02}'
    b = (here/path).read_bytes()
    if sha256(b).hexdigest() != expected[path]:
        raise SystemExit('Wrong part contents in ' + path)
    pieces.append(b)
b = b''.join(pieces)
if sha256(b).hexdigest() != expected[name]:
    raise SystemExit('Archive checksum mismatch')
if out.exists():
    if sha256(out.read_bytes()).hexdigest() != expected[name]:
        raise SystemExit('Existing file differs. Preserving the file at ' + str(out))
else:
    with out.open('xb') as f:
        f.write(b)
with zipfile.ZipFile(out) as z:
    if z.testzip() is not None:
        raise SystemExit('Archive member failed its CRC check')
print('Verified', out.name, len(b), 'bytes', expected[name])
