# Can recurring changes recover longer passages?

**One four-group match in Q20 survives a restricted spelling comparison across sheets.** Comparable rearrangements average 1.13. Allowing several changes per group increases the count to eight, against 9.50 expected. This is evidence that the rules can retrieve interesting passages. Their frequency gives little reason to treat the passages as a recurring formula.

## The one Q20 pair

| Sheet and position | Four consecutive groups | Next |
|---|---|---|
| T-1, f103r.53, 5–8 | **qokeey** chedy qokeey qokeey | lchedy |
| T-5, f112v.16, 5–8 | **qokey** chedy qokeey qokeey | chdaly |

The first group differs by one `e`. The ambiguity on f112v.16 in ZL falls earlier on the line. Expanded RF and IT preserve the comparison. GC also distinguishes the third group, `4ohcc9` versus `4ohC9`. These readings share manuscript evidence. [Raw rows](Readings.csv)

A useful counterexample runs to **five** groups. At f75r.38 positions 1–5, `qokeedy qokeedy qokedy qokedy qokeedy` faces `okeedy oteedy qokeedy okeedy okeedy` at f108v.8 positions 2–6. Broad normalization maps all ten groups to `okedy`. No position matches exactly. The apparent length comes entirely from collapsing a single family.

## Test

Use Step 4A lines without drawings, 1,084 in quire T (Q20), 1,128 elsewhere in Currier B and 1,119 in A. Compare contiguous 3–6 group windows from different physical bifolios. Each unordered pair counts once. In the transfer comparison one must be in T and one elsewhere in B. No line crossing, gaps, or reordering.

- **Strict** means all groups match exactly.
- **Anchored** requires an exact group and at least one difference. Each differing group permits a single direct change, either `k/t`, `ch/sh`, one more or fewer letters in a run of `e` or `i` retaining at least one, or initial `qo/o`. These five comparisons link 235, 215, 273, 135 and 200 distinct type pairs respectively in T. No chaining is allowed. They are EVA comparisons with no implied writing direction.
- **Broad** includes strict and anchored, permits combinations of the same changes, and drops the exact anchor. This adds 1,090 potential type pairs in T alone. [Rule counts](Rules.csv)

For each length, shuffle the **first** group among windows sharing page, exact second group, and the same two flags for touching line start and end. This retains the full suffix and every adjacent pair count in the window sample. It asks whether the first group selects a particular longer continuation. Only 2,464 of 6,848 T quartets can change first group. Overlapping windows are dependent, and these rearrangements need not form a coherent manuscript. The ranges are middle 95% counts from 1,999 permutations, descriptive rather than confidence intervals.

| Comparison | Four-group windows | Anchored triples, observed / mean | Anchored quartets, observed / mean (range) | Broad quartets, observed / mean (range) |
|---|---:|---:|---:|---:|
| T | 6,848 | 59 / 56.96 | 1 / 1.13 (0–3) | 8 / 9.50 (5–14) |
| Other B | 6,099 | 201 / 192.08 | 14 / 9.75 (5–16) | 37 / 37.64 (25–54) |
| T against other B | 12,947 combined | 231 / 226.66 | 6 / 6.85 (2–13) | 35 / 41.11 (26–60) |
| A | 3,942 | 13 / 19.61 | 0 / 0.09 (0–1) | 0 / 0.59 (0–2) |

No strict quartet or anchored five- or six-group pair appears in any comparison. Broad matching produces one five-group pair in other B and one across T and other B. No six-group pair appears. Several controls at these lengths cannot vary at all.

**Does the next exact group agree?** Hold the first three groups fixed and shuffle the fourth within page, exact third group and the two line flags. Among anchored triples with a following group, T has 1 agreement in 57 pairs against 0.57 expected (0–2). Other B has 5 in 187 against 3.12 (0–6). Between T and other B the result is 1 in 209 against 2.06 (0–5). In A all eight pairs are misses even under rearrangement. This checks agreement across sheets without fitting a prediction model.

The largest positive difference deserves a dependency check. In other B, the familiar exact `ol shedy qokedy qokeedy` on f75v.47 and f84r.22 is confined to M-1. Both match `ol shedy qokedy qokedy` at f81v.18 on M-4. Those two entries among the 14 anchored pairs share the same witness. Expanded RF further distinguishes its third group. See the earlier question register r89 and reconnaissance T06.

These comparisons are exploratory. The alphabet choices and permissive variant were examined on this corpus. Cross-sheet matching limits direct local reuse but supplies no independent discovery set. The strongest remaining question is whether independently justified alternatives can predict a continuation on new material.

[All controls](Results.csv) · [Every observed pair with 1-based positions](Witnesses.csv) · [Replay script](variants.py). Run `python variants.py /path/to/project_sources` with Python 3.10+ and NumPy (tested with 2.3.5). The script reads inputs 01 and 04. In the results, context rows score exact continuations, with broad contexts excluding exact triples. Plain raw rows have complete ZL bodies identical to period-joined Step 4A strings.
