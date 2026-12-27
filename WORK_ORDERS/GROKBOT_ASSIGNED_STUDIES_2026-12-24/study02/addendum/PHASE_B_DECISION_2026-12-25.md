# Study #2 — Phase B decision record (recorded BEFORE any Phase B null or comparator scoring)

Recorded: 25 December 2026, about 00:16 Oslo (Europe/Oslo, CET), before the comparator corpora were
written and before any Phase B run.

## 1. Kim's decision

Kim Svedberg answered the question "How should we run Study #2 Phase B?" at **00:13 Oslo on
25 December 2026**, after Phase A had finished with the decision "proceed to Phase B":

> Run here, capped at 24 h; hand any leftover to GPT

Phase A output: `run_phaseA_2026-12-25/results_phaseA.json`, SHA-256
`1562a34dd09d1fc4e4c0f9a4c5f1b1e5fc43431e0df17b0db548dfd4be5d7d5a`; `decision.proceed_phase_B = true`.
Governing code: `addendum/scripts_v4_1/`, manifest `addendum/SHA256SUMS_v4_1_2026-12-24`, SHA-256
`b57ec9864df1da49c9f3cf263d3efffe9a27175c00e427fb5b37bc936e745d0d` (302 entries), verified with 0 failures
before this record was written.

## 2. Cap

The cap is **24 hours of wall-clock time from the Phase B start**. The Phase B start is the moment the
first Phase B scoring invocation (`--phase B`) is launched; it is written to
`run_phaseB_2026-12-25/START_TIME.txt` at launch. Writing the comparator corpora is generation, not
scoring, and is not part of the cap.

## 3. Why chunks, and how they are made without code changes

The runner (`s2_run_study02.py`) has no resume option and writes its output file only when the whole
Phase B run has finished. A single full run stopped at the cap would therefore leave no results.
`phase_b` iterates `sorted(p for p in corpora_dir.iterdir() if p.is_dir())` and scores each family
directory independently: a family's per-stratum aggregates, bands, status, verdict and cross-arm label,
and its §5.5 descriptive entry, depend only on that family's own corpus files and the Phase A output.
The runner refuses any top-level directory whose name is not in the locked Target 4 classification.

Therefore Phase B is run as **one chunk per family**, using only existing CLI options and no code
change. Each chunk directory `run_phaseB_2026-12-25/chunks/<NN>_<family>/corpora/` contains exactly one
entry, a symbolic link named `<family>` pointing to that family's directory in the full comparator
corpora folder (the link keeps the family name, which the runner uses as the family label). Each chunk
is run with:

```
STUDY02_AUTHORIZED=1 python3 addendum/scripts_v4_1/s2_run_study02.py --phase B \
  --corpora run_phaseB_2026-12-25/chunks/<NN>_<family>/corpora \
  --phaseA run_phaseA_2026-12-25/results_phaseA.json \
  --out run_phaseB_2026-12-25/chunks/<NN>_<family>/results_phaseB_<family>.json \
  --nulls 1999 --workers 6
```

Because each family is scored independently, the chunk results are identical to what one full run over
the complete corpora folder would produce for that family. After all chunks finish, a combined
`results_phaseB.json` is assembled by copying each family's entries unchanged from its chunk output
(no recomputation).

## 4. Deterministic processing order (fixed in advance, independent of results)

The runner's own canonical order: family directories in sorted (lexicographic) name order. Chunks:

| Chunk | Family |
|---|---|
| 01 | cardan_rugg |
| 02 | cremma_diplomatic |
| 03 | cremma_perturbed |
| 04 | cremma_stripped_az |
| 05 | faust |
| 06 | forme_of_cury |
| 07 | kalevala |
| 08 | markov_char2 |
| 09 | markov_char3 |
| 10 | markov_word2 |
| 11 | naibbe |
| 12 | slot_grammar_f3 |
| 13 | timm |
| 14 | viandier |

Within a chunk the runner uses its own order: strata `currierB_primary`, `currierB_strict_holdout`,
`currierA_secondary`; corpus files in sorted file-name order; then the §5.5 descriptive scoring on the
full primary pool if the family is zero-shot. Chunks run one after another, never concurrently.
One attempt per chunk. If a chunk crashes, it is not patched or rerun; the crash is reported.

## 5. What happens at the cap

- Before starting each chunk, the wall clock is compared with the cap (Phase B start + 24 h). A chunk is
  started only if the cap has not been reached.
- If the cap is reached while a chunk is running, that chunk is allowed to finish, because the runner
  writes results only at the end; stopping it would discard its work. It is then recorded with its
  finish time.
- Every analysis completed is final and is not rerun or changed.
- Every chunk not completed is handed to GPT unchanged: the same code (`scripts_v4_1`, same manifest),
  the same comparator corpora (same hashes), the same Phase A file, the same seeds and the same locked
  settings (`--nulls 1999`, worker count not affecting results), with the exact commands.
- No result is reported as a Phase B verdict until all analyses (all 14 chunks) are done.
- Locked rules, bands, thresholds and seeds are not changed at any point.
