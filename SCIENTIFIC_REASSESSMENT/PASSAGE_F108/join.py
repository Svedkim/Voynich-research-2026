"""Reconstruct the original f108 evidence ZIP, guarding existing files."""
from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
target = root / 'Voynich_f108_Evidence.zip'
def checked(p, expected):
    data = p.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise SystemExit(f'Checksum mismatch for {p.name}')
    return data
data = b''.join(checked(root / name, expected) for expected,name in
                (line.split() for line in (root/'PARTS.sha256').read_text().splitlines()))
expected = '660f1b58d5ac691835dc21722dfe11fead1a95b8ead9577f0c7adc5bf0e0ac95'
if sha256(data).hexdigest() != expected:
    raise SystemExit('Combined checksum mismatch')
if not target.exists():
    with target.open('xb') as f:
        f.write(data)
checked(target, expected)
print(f'Verified {target.name} ({len(data):,} bytes)')
