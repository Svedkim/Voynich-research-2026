"""Recreate the study input from a locally supplied copy of Project Gutenberg #2229."""
from hashlib import sha256
from pathlib import Path
import argparse
import re

RAW = "fed2a58edd6910ee96d27ada614d34bcc41f03750d86541c41246bb74c564ff7"
CUT = "af91be4628552774f97fa707807c6d1b78c5986c4a4daa9a85ff73f66abcece0"

def extract(raw):
    text = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    body = text.split("*** START", 1)[1].split("\n", 1)[1].split("*** END", 1)[0]
    first, second = list(re.finditer(r"(?m)^\s*Zueignung\s*$", body))
    last = "Heinrich! Heinrich!"
    return body[second.start():body.rindex(last) + len(last)].encode("utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path, help="New output file outside the published tree")
    args = parser.parse_args()
    raw = args.source.read_bytes()
    if sha256(raw).hexdigest() != RAW:
        print("Source differs from the original file. Checking the isolated play against its exact hash.")
    try:
        data = extract(raw)
    except (IndexError, ValueError):
        raise SystemExit("Cannot locate the recorded boundaries. Check the edition.")
    if sha256(data).hexdigest() != CUT:
        raise SystemExit("Prepared text differs from the study input. No output written.")
    with args.destination.open("xb") as handle:
        handle.write(data)
    print(CUT, args.destination)
