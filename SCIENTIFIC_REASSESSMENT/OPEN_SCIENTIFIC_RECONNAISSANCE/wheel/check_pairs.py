"""Find exact token spellings in the project transliteration pack."""
import collections
import re
import sys
from pathlib import Path

def hits(pack):
    found = collections.defaultdict(list)
    for raw in Path(pack).read_text(encoding="utf-8").splitlines():
        if raw.startswith("===== BEGIN SOURCE: "):
            source = raw.split()[3]
            continue
        if raw.startswith("===== END SOURCE: "):
            source = ""
            continue
        m = re.match(r"^<(f[^,>]+),[^>]*>\s*(.*)", raw)
        if not m:
            continue
        locus, body = m.groups()
        body = re.sub(r"<[^>]*>", "", body)
        for token in re.split(r"[.,\s]+", body):
            if token in {"olkeedal", "olkchdal", "olkee@152;al", "dairol", "dairal"}:
                found[source,token].append(locus)
    for key in sorted(found):
        print(*key, len(found[key]), *found[key])

if __name__ == "__main__":
    hits(sys.argv[1])
