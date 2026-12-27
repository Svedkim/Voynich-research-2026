# Publishing research and finding it again

**Applies to research releases, later corrections, reviews and closeouts.** Registration records where the evidence is and how the study ended. Activation of a scientific release remains a separate author decision.

Follow the [research instructions](../AGENTS.md) and [current decisions](SENIOR_DECISIONS/README.md). A substantive report opens with the original question, best answer, confidence and reasons, strongest alternative and evidence that would change the judgment. Give the formal result next. Label the level of evidence.

For connected exploration, one report and one register entry per batch suffice. Link the underlying attempts, methods, selection decisions, negative results, limitations and unexpected findings. Parameter variations need no separate registration. Distinct investigations remain separately discoverable. Use the same publication checks below.

## Before giving advice

1. Read [the live orientation](README_FIRST.md), [the research index](RESEARCH_INDEX.md) and the authority referenced by [START_HERE.json](START_HERE.json). Review [recent changes on main](https://github.com/Svedkim/Voynich-research-2026/commits/main) since the last register update. If a newer study is missing, report the gap and inspect the source before relying on an older summary.
2. Read selectively for the question. Reserve the full baseline and supplement sequence for broad reassessments. Read the relevant study records and their limitations alongside the approved claim treatments. Identify shared evidence and superseded interpretations. If two documents disagree, state the source, scope and date of each.
3. Distinguish what was verified in GitHub, what was retrieved from another location, and what remains unavailable. For prior source routes see [source locations](SOURCE_LOCATIONS.md).

## Publish once, register in the same change

1. Confirm the intended branch and starting commit. Identify each new study, supplementary record, correction or closeout. Preserve existing files and pin superseded decisions. Include an entry report that links to the study’s data, controls and replay instructions where applicable. Identify restrictions, missing evidence and split archives. An explicit stop deserves a route too.
2. Edit [RESEARCH_REGISTER.json](RESEARCH_REGISTER.json). Use a stable unique `id`, a `section`, a searchable `title` and a concise `status` describing the result, review state and principal limitation. For repository work give the exact readable `path` and study folder `scope` ending in a slash. Put results ahead of setup. Use `related` for extra paths. A `revision` can cite an already known source commit. Never guess the pending commit ID. For work stored elsewhere, give `storage` and exact `files` with an available checksum. Keep access restrictions. Do not place private transfer links or credentials here.
3. Update the existing index entry for an amendment. For a separate investigation create a distinct record even when the folder is shared. For an additional release, keep the original disposition visible. Record duplicate or reused evidence once with cross-references. Change covered authority documents only on explicit authorization.
4. Stage the intended evidence and machine register. Run these commands from the repository root on Python 3.9 or later.

```sh
python3 00_AI_NAVIGATION/check_publication.py --write
git diff -- 00_AI_NAVIGATION/RESEARCH_INDEX.md 00_AI_NAVIGATION/RESEARCH_COVERAGE.json
git add 00_AI_NAVIGATION/RESEARCH_INDEX.md 00_AI_NAVIGATION/RESEARCH_COVERAGE.json
python3 00_AI_NAVIGATION/check_publication.py
git diff --cached --stat
```

5. Inspect every changed coverage group. If `_support` changes, check for a new publication outside a known folder. Add a route when needed. Never refresh the lock as a substitute for classifying a change. The four human entry pages and the machine bootstrap use stable pointers. Edit those only when a pointer, task instruction or status goes stale.
6. Publish the evidence and navigation together. Read back the resulting main revision. From a clean starting point, follow the repository homepage to the human index and the new result. Independently follow `START_HERE.json → RESEARCH_NAVIGATION.register → entries` to the same file. Check the result and expected assets against Git object IDs or independent hashes. Confirm that protected records did not change. Give the author the link, commit and any unresolved gap. If the upload landed alone, mark registration incomplete and repair it.

## What the check covers

The script reads the staged Git index. It checks registered paths, core routes, duplicate IDs, missing packages and divergence of the human reader from the machine register. It follows ordinary inline local Markdown links from the root and Senior reader to every Markdown, PDF and HTML file. Links into omitted files inside the partial Bystroushaak upstream snapshot are exempt. The coverage file fingerprints sorted Git paths with file modes and object IDs, grouped by the longest matching scope. Every tracked evidence file is included, even a PDF with no README. The script excludes its own control files and entry pages from these fingerprints. New or changed evidence makes the old lock fail. The check cannot infer the meaning of a document, protect against a misleading status, read inside every ZIP or verify access to a private library. A human or reviewing agent must check those matters.

A connector can use the same `check(paths, read)` function with the complete untruncated proposed Git tree. Supply a mapping from each file path to `mode + space + blob SHA` and a UTF-8 reader for the proposed files. Call `audit_routes(paths, read, products[INDEX])` on the result. Compare the returned index and lock texts with the proposed versions. Reject truncated results or fetch subtrees separately. Repeat on the pinned published revision. If a check fails, retain a record of what is missing.

[Initial coverage audit](NAVIGATION_AUDIT_2026-12-17.md) · [Repository instructions](../AGENTS.md) · [Validator](check_publication.py) · [Coverage fingerprints](RESEARCH_COVERAGE.json)
