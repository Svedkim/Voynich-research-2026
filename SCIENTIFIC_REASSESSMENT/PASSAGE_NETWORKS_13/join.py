"""Join the two archive parts and verify the exact original SHA-256."""
from pathlib import Path
from hashlib import sha256
root = Path(__file__).resolve().parent
target = root / 'Voynich_Photographic_Evidence_13.zip'
def digest(data):
    return sha256(data).hexdigest()
def checked(path, expected):
    data = path.read_bytes()
    if digest(data) != expected:
        raise SystemExit(f'Checksum mismatch for {path.name}')
    return data
data = b''.join(checked(root / name, expected) for expected,name in
                (line.split() for line in (root/'PARTS.sha256').read_text().splitlines()))
expected = '47f5f9dc4aff2bc93316bbdcea2fbbbcc187c3897f7125e8574ff8518f85526c'
if digest(data) != expected:
    raise SystemExit('Combined checksum mismatch')
if target.exists():
    checked(target, expected)
else:
    with target.open('xb') as f:
        f.write(data)
    checked(target, expected)
print(f'Verified {target.name} ({len(data):,} bytes)')
