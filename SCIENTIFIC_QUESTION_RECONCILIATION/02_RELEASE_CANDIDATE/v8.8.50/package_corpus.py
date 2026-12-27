"""Archive or verify the candidate JSON beside this script. No repository writes."""
import hashlib
import json
import pathlib
import sys
import zipfile

base = pathlib.Path(__file__).resolve().parent
meta = json.loads((base/'START_HERE_CANDIDATE.json').read_bytes())
name = meta['filename']
archive = base/(name+'.zip')
if sys.argv[1:] == ['--pack']:
    data = (base/name).read_bytes()
    if hashlib.sha256(data).hexdigest() != meta['sha256']:
        raise SystemExit('Wrong corpus')
    info = zipfile.ZipInfo(name, (2026, 12, 14, 0, 0, 0))
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    with zipfile.ZipFile(archive, 'w') as z:
        z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
elif sys.argv[1:]:
    raise SystemExit('Usage: python package_corpus.py [--pack]')
with zipfile.ZipFile(archive) as z:
    if z.namelist() != [name]:
        raise SystemExit('Unexpected member list')
    data = z.read(name)
    if len(data) != meta['bytes'] or hashlib.sha256(data).hexdigest() != meta['sha256']:
        raise SystemExit('Content mismatch')
    if len(json.loads(data)) != meta['root_count']:
        raise SystemExit('Root count mismatch')
print(name, len(data), hashlib.sha256(data).hexdigest(), 'OK')
