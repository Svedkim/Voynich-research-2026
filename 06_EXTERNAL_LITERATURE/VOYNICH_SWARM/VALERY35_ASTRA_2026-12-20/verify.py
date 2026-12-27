"""Check ASTRA inventory metadata, optionally matching an upstream directory or the original ZIPs."""
import argparse
import csv
import hashlib
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
TREE = '38056eb8a4c403bdbe89841c7f587253e22d4699'


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def check_bytes(row, data):
    oid = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
    require(len(data) == int(row['bytes']) and oid == row['git_blob']
            and hashlib.sha256(data).hexdigest() == row['sha256'],
            'Content mismatch in ' + row['path'])


def tree(paths):
    entries = []
    for part in {p.split('/')[0] for p in paths}:
        if part in paths:
            mode, oid = paths[part]
        else:
            children = {p[len(part)+1:]: v for p, v in paths.items() if p.startswith(part + '/')}
            mode, oid = '40000', tree(children)
        key = (part + ('/' if mode == '40000' else '')).encode()
        value = (mode + ' ' + part + '\0').encode() + bytes.fromhex(oid)
        entries.append((key, value))
    body = b''.join(value for _, value in sorted(entries))
    return hashlib.sha1(b'tree %d\0' % len(body) + body).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--source', type=Path, help='Directory of the upstream revision')
    source.add_argument('--archives', type=Path, help='Directory of the 14 original study ZIPs')
    args = parser.parse_args()
    inventory = HERE / 'FILES.tsv'
    require(hashlib.sha256(inventory.read_bytes()).hexdigest() ==
            '62b6effa8d06b6c2de8f5d9aa565122d05c7ca8a26758f8acfc438073cdf952a', 'Unexpected inventory')
    with inventory.open(encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    require(len(rows) == len({r['path'] for r in rows}) == 1271, 'File list mismatch')
    require(sum(int(r['bytes']) for r in rows) == 175110918, 'Byte count mismatch')
    require(tree({r['path']: (r['mode'], r['git_blob']) for r in rows}) == TREE, 'Tree mismatch')
    print('Inventory and recorded tree verified.', TREE)
    if args.source:
        for row in rows:
            check_bytes(row, (args.source / row['path']).read_bytes())
        print('All 1,271 listed files match by content. Extra paths and filesystem modes are ignored.')
    elif args.archives:
        for name in sorted({r['archive'] for r in rows}):
            selected = [r for r in rows if r['archive'] == name]
            with zipfile.ZipFile(args.archives / name) as z:
                require(sorted(z.namelist()) == sorted('ASTRA/' + r['path'] for r in selected),
                        'Unexpected contents in ' + name)
                for row in selected:
                    entry = z.getinfo('ASTRA/' + row['path'])
                    require(oct(entry.external_attr >> 16)[2:] == row['mode'], 'Mode mismatch ' + entry.filename)
                    check_bytes(row, z.read(entry))
        print('All 14 original archives match by membership, mode and content.')
    else:
        print('No upstream files supplied. Checked metadata only.')


if __name__ == '__main__':
    main()
