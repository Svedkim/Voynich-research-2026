"""Retrospective readback only. Run with Python 3 and the original Roles evidence ZIP as argument."""
import hashlib
import json
import re
import sys
import zipfile

# Literal parts of the ten already selected rows, in manuscript order within each pair.
loci = ("f75v.46", "f75v.47", "f80v.31", "f79v.8", "f81r.12",
        "f99v.34", "f81r.5", "f111r.4", "f111r.5", "f113r.43")
with zipfile.ZipFile(sys.argv[1]) as z:
    rows = json.loads(z.read("roleround_nov24/spacing/source_witnesses.json"))
    pack = z.read("project_sources/04-voynich_transliteration_corpus_pack_v1.txt")
if hashlib.sha256(pack).hexdigest() != "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52":
    raise ValueError("Unexpected source pack")

for name in ("ZL3b-n.txt", "IT2a-n.txt", "RF1b-e.txt", "RF1b-er.txt", "GC2a-n.txt"):
    section = pack.split(f"===== BEGIN SOURCE: {name} =====".encode(), 1)[1]
    digest, size = re.match(rb"\s*SHA256: (\w+)\s+BYTES: (\d+)", section).groups()
    start = section.index(b"#=IVTFF")
    source = section[start:start + int(size)]
    if hashlib.sha256(source).hexdigest().encode() != digest:
        raise ValueError(name)
    saved = rows[name]["verbatim_source_rows"]
    for loc in loci:
        line = re.findall(r"^<" + re.escape(loc) + r",[+@*=]P0>\s*(.*)$", source.decode(), re.M)
        if line != [saved[loc]]:
            raise ValueError((name, loc))
    a, b, c, d, e, f, g, h, i, j = (saved[loc].split(".") for loc in loci)
    # Include the preceding group on f99v to retain the ZL comma. Do not split commas.
    print(name, "10/10 source rows match")
    print("1", a[-1], "/", ".".join(b[:3]), "vs", ".".join(c[-5:]))
    print("2", ".".join(d[3:6]), "vs", ".".join(e[1:5]))
    print("3", ".".join(f[:3 if name == "ZL3b-n.txt" else 4]),
          "vs", ".".join(g[3:7 if name in ("IT2a-n.txt", "GC2a-n.txt") else 6]))
    print("4", ".".join(h[-2:]), "/", i[0], "vs", ".".join(j[3:7]))
