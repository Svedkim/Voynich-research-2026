"""Reconstruct the original M-1 to f108 evidence ZIP, guarding existing files."""
from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
target = root / 'Voynich_M1_f108_Evidence.zip'
def checked(p, expected):
    data = p.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch for {p.name}')
    return data
data = b''.join(checked(root / name, expected) for expected,name in
                (line.split() for line in (root/'PARTS.sha256').read_text().splitlines()))
expected = '422c82c65de6d93cee5d984eb05d968de8ed27566a73e9633ba987542c459f47'
if sha256(data).hexdigest() != expected:
    raise SystemExit('Combined checksum mismatch')
if not target.exists():
    with target.open('xb') as f:
        f.write(data)
checked(target, expected)
print(f'Verified {target.name} ({len(data):,} bytes)')
