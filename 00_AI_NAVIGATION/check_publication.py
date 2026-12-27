#!/usr/bin/env python3
"""Check the staged Git tree. --write regenerates the reader and coverage lock only."""
import argparse
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote, unquote

NAV = "00_AI_NAVIGATION/"
REG = NAV + "RESEARCH_REGISTER.json"
INDEX = NAV + "RESEARCH_INDEX.md"
LOCK = NAV + "RESEARCH_COVERAGE.json"
START = NAV + "START_HERE.json"
PROTOCOL = NAV + "PUBLICATION.md"
DOORS = ["README.md", NAV + "README_FIRST.md", "01_CANONICAL_CORPUS/CURRENT/README.md",
         "SCIENTIFIC_QUESTION_RECONCILIATION/README.md"]
ADMIN = {INDEX, LOCK, REG, START, PROTOCOL, NAV+"check_publication.py", "AGENTS.md",
         ".github/workflows/research-navigation.yml", *DOORS}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def git(*args):
    return subprocess.check_output(["git", *args])


def staged():
    paths = {}
    for record in git("ls-files", "--stage", "-z").decode().split("\0"):
        if record:
            info, name = record.split("\t", 1)
            mode, oid, stage = info.split()
            require(stage == "0", "Unmerged file " + name)
            paths[name] = mode + " " + oid
    return paths


def links(name, data):
    # Ordinary inline relative links. Fenced examples and remote URLs are outside this check.
    text = re.sub(r"```.*?```", "", data, flags=re.S)
    for href in re.findall(r"\]\(([^()\n]+)\)", text):
        dest = href.strip("<> ").split("#")[0].split("?")[0]
        if dest and not re.match(r"^(?:[A-Za-z]+:|/)", dest):
            yield posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(dest)))


def render(rows):
    out = ["# Voynich research index", "",
           "Start with the [active corpus](../01_CANONICAL_CORPUS/CURRENT/README.md) for approved findings. "
           "Then read the later records below. Registration records availability and preserves each study’s decision. "
           "Several reports share the same evidence.", "",
           "[Machine register](RESEARCH_REGISTER.json) · [Publication procedure](PUBLICATION.md) · "
           "[Coverage audit](NAVIGATION_AUDIT_2026-12-17.md) · [Repository home](../README.md)", ""]
    section = None
    for idx, row in enumerate(rows):
        if row["section"] != section:
            section = row["section"]
            out += ["## " + section, "", "| Record | Scope and status |", "| --- | --- |"]
        name = row["title"]
        if "path" in row:
            name = "[" + name + "](../" + quote(row["path"]) + ")"
        else:
            name = "**" + name + "**"
        state = row["status"]
        if "storage" in row:
            state += " Find in " + row["storage"] + " by exact name. " + " · ".join("`"+f+"`" for f in row["files"])
        aux = ["[" + p.split("/")[-1].replace("_", " ") + "](../" + quote(p) + ")" for p in row.get("related", [])]
        if aux:
            state += " " + " · ".join(aux)
        out.append("| " + name + " | " + state + " |")
        if idx+1 == len(rows) or row["section"] != rows[idx+1]["section"]:
            out.append("")
    return "\n".join(out)


def check(paths, read):
    pointer = json.loads(read(START))
    routing = pointer["RESEARCH_NAVIGATION"]
    for key, target in [("register", REG), ("reader", INDEX), ("publication", PROTOCOL)]:
        require(routing[key] == target, "Invalid START_HERE route " + key)
    for p in [routing["audit"], pointer["CURRENT_NAVIGATION_AUTHORITY_RECORD"],
              pointer["CURRENT_RELEASE"]["authoritative_corpus"], PROTOCOL, "AGENTS.md"]:
        require(p in paths, "Missing " + p)
    for door in DOORS:
        require({INDEX, REG, PROTOCOL} <= set(links(door, read(door))), "Broken starting route in " + door)
    rows = json.loads(read(REG))["entries"]
    scopes = {}
    ids = set()
    for row in rows:
        name = row["id"]
        require(name and name not in ids, "Missing or duplicate id " + name)
        ids.add(name)
        for key in ("section", "title", "status"):
            require(row[key].strip() and not re.search(r"[\n|]", row[key]), "Invalid " + key + " in " + name)
        if "path" not in row:
            require(row.get("storage") and row.get("files") and not row.get("scope"), "Missing external location " + name)
            continue
        for p in [row["path"], *row.get("related", [])]:
            require(p in paths, "Missing registered file " + p)
        scope = row.get("scope")
        if scope:
            require(scope.endswith("/") and any(p.startswith(scope) for p in [row["path"], *row.get("related", [])]) and scope not in scopes,
                    "Invalid or duplicate scope " + scope)
            scopes[scope] = name
    # Each evidence path belongs to the most specific study, or to support files.
    evidence = {}
    for p, obj in sorted(paths.items()):
        if p in ADMIN:
            continue
        scope = max((s for s in scopes if p.startswith(s)), key=len, default="")
        if p.startswith("SCIENTIFIC_REASSESSMENT/"):
            base = "/".join(p.split("/")[:2]) + "/"
            require(base in scopes, "Unregistered study " + p)
        for base in ("SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/",
                     "SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/"):
            if p.startswith(base) and "/" in p[len(base):]:
                require(base + p[len(base):].split("/")[0] + "/" in scopes, "Unregistered package " + p)
        evidence.setdefault(scopes.get(scope, "_support"), []).append([p, obj])
    lock = {k: {"files": len(v), "sha256": hashlib.sha256(json.dumps(v, ensure_ascii=False).encode()).hexdigest()}
            for k, v in sorted(evidence.items())}
    page = render(rows)
    for p in links(INDEX, page):
        require(p in paths, "Missing index target " + p)
    return {INDEX: page, LOCK: json.dumps(lock, indent=2, sort_keys=True) + "\n"}


def audit_routes(paths, read, page):
    # Follow only ordinary relative Markdown links. Do not count remote browsing.
    edges = {}
    for p in paths:
        if not p.endswith(".md"):
            continue
        edges[p] = set()
        for dest in links(p, page if p == INDEX else read(p)):
            if dest in paths:
                edges[p].add(dest)
            elif dest + "/README.md" in paths:
                edges[p].add(dest + "/README.md")
            elif any(x.startswith(dest+"/") for x in paths):
                continue
            elif not p.startswith("06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/SOURCE_SNAPSHOT/"):
                raise ValueError("Missing relative destination in " + p + " -> " + dest)
    docs = {p for p in paths if p.lower().endswith((".md", ".pdf", ".html"))}
    for start in DOORS[:2]:
        seen = {start}
        queue = [start]
        for p in queue:
            for dest in edges.get(p, ()):
                if dest not in seen:
                    queue.append(dest)
                    seen.add(dest)
        missing = sorted(docs - seen)
        require(not missing, "Unreachable from " + start + " -- " + ", ".join(missing[:8]))
    print("Both entry points reach", len(docs), "Markdown, PDF and HTML files.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    os.chdir(Path(__file__).resolve().parents[1])
    tree = staged()
    def read(p):
        return git("show", ":"+p).decode("utf-8")
    products = check(tree, read)
    audit_routes(tree, read, products[INDEX])
    for p, text in products.items():
        if args.write:
            if Path(p).exists():
                require(not subprocess.run(["git","diff","--quiet","--",p]).returncode and p in tree,
                        "Protect unstaged work in " + p)
            Path(p).write_text(text, encoding="utf-8")
        else:
            require(p in tree and read(p) == text, "Missing or stale " + p + ". Review changes and follow PUBLICATION.md.")
    if args.write:
        print("Generated index and coverage. Review, stage both and run again without --write.")
    else:
        print("Publication check passed for", len(tree), "tracked paths. Human review of status and scope is still required.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, FileNotFoundError, subprocess.CalledProcessError) as exc:
        sys.exit("Publication check failed: " + str(exc))
