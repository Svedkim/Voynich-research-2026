"""Reconstruct the original Study 16 evidence ZIP, guarding existing files."""
from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
target = root / 'Voynich_M1_Evidence_16.zip'
def checked(p, expected):
    data = p.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch for {p.name}')
    return data
data = b''.join(checked(root / name, expected) for expected,name in
                (line.split() for line in (root/'PARTS.sha256').read_text().splitlines()))
expected = '42c1f32d1de43cf69e11e6ab8fe129e1366b863ed11920d69ec7f327588d6cd0'
if sha256(data).hexdigest() != expected:
    raise SystemExit('Combined checksum mismatch')
if not target.exists():
    with target.open('xb') as f:
        f.write(data)
checked(target, expected)
print(f'Verified {target.name} ({len(data):,} bytes)')
