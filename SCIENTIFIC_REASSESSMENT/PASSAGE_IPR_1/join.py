"""Verify and reassemble the published IPR-1 ZIP. Standard Python 3."""
from pathlib import Path
from hashlib import sha256
from tempfile import NamedTemporaryFile
import os
R=Path(__file__).resolve().parent
z=R/'Voynich_IPR1_Evidence.zip'
target='0d5a9aa7fa029265dfc4740fa24cf380df4ca69ffa77bf726a8f582c23cb5106'
def verify(p):
    h=sha256()
    with p.open('rb') as src:
        for b in iter(lambda:src.read(1048576),b''):h.update(b)
    if h.hexdigest()!=target:raise SystemExit('ZIP checksum mismatch. Existing files preserved.')
if not z.exists():
    parts=(R/'PARTS.sha256').read_text().splitlines()
    if len(parts)!=30:raise SystemExit('Missing checksums')
    with NamedTemporaryFile(dir=R,delete=False) as fh:
        tmp=Path(fh.name)
    try:
        with tmp.open('wb') as out:
            for j,line in enumerate(parts,1):
                digest,name=line.split()
                if name!=z.name+'.%03d'%j:raise SystemExit('Part sequence mismatch')
                b=(R/name).read_bytes()
                if sha256(b).hexdigest()!=digest:raise SystemExit('Checksum mismatch '+name)
                out.write(b)
        verify(tmp)
        os.link(tmp,z)
    finally:tmp.unlink()
verify(z)
print('Verified',z.name,z.stat().st_size,'bytes')
