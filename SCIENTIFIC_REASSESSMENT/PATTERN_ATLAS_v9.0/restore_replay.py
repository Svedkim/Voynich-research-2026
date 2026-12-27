"""Rebuild the Atlas ZIP from the two numbered parts. Python 3.8+, standard library."""
from pathlib import Path
from hashlib import sha256
from tempfile import NamedTemporaryFile
from zipfile import ZipFile
import shutil
root = Path(__file__).resolve().parent
dest = root / 'Voynich_Pattern_Atlas_Replay.zip'
expected = '5d64c59b5d8af555e984fa272444a9e6bf57b054d3108dc7fd6881028b3d3511'
def digest(file):
    h = sha256()
    with file.open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()
def verify(file):
    if digest(file) != expected:
        raise SystemExit('Checksum mismatch. Check the numbered parts against SHA256SUMS.')
    with ZipFile(file) as archive:
        bad = archive.testzip()
        if bad or len(archive.infolist()) != 273:
            raise SystemExit('Archive integrity check failed.')
if dest.exists():
    verify(dest)
else:
    with NamedTemporaryFile(dir=root, delete=False) as out:
        tmp = Path(out.name)
    try:
        with tmp.open('wb') as out:
            for n in range(1, 3):
                part = root / 'replay' / (dest.name + '.%03d' % n)
                with part.open('rb') as src:
                    shutil.copyfileobj(src, out)
        verify(tmp)
        with tmp.open('rb') as src, dest.open('xb') as out:
            shutil.copyfileobj(src, out)
    finally:
        tmp.unlink(missing_ok=True)
    verify(dest)
print('Verified 273 files and SHA-256', expected, dest)
