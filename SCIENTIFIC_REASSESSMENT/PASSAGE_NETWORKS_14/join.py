"""Reconstruct the original Study 14 evidence ZIP, guarding existing files."""
from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
target = root / 'Voynich_Spacing_Evidence_14.zip'
def checked(p, expected):
    data = p.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch for {p.name}')
    return data
data = b''.join(checked(root / name, expected) for expected,name in
                (line.split() for line in (root/'PARTS.sha256').read_text().splitlines()))
expected = '3bba115889688dd0306cfebf168f00d119836e6cd1bd42094c5f0c3fb1affec4'
if sha256(data).hexdigest() != expected:
    raise SystemExit('Combined checksum mismatch')
if not target.exists():
    with target.open('xb') as f:
        f.write(data)
checked(target, expected)
print(f'Verified {target.name} ({len(data):,} bytes)')
