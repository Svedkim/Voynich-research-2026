"""Reconstruct the original Study 15 evidence ZIP, guarding existing files."""
from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
target = root / 'Voynich_Opening_Evidence_15.zip'
def checked(p, expected):
    data = p.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch for {p.name}')
    return data
data = b''.join(checked(root / name, expected) for expected,name in
                (line.split() for line in (root/'PARTS.sha256').read_text().splitlines()))
expected = '420b9bd94fd3947f2d6d477ee2b991a3cca2159ec60e70395732adbb8ab320ce'
if sha256(data).hexdigest() != expected:
    raise SystemExit('Combined checksum mismatch')
if not target.exists():
    with target.open('xb') as f:
        f.write(data)
checked(target, expected)
print(f'Verified {target.name} ({len(data):,} bytes)')
