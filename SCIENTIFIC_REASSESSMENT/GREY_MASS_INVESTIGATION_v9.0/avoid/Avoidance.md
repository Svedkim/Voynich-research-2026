# Q5 · Do longer exact repeats run out unusually fast?

**No detectable shortage of fours or fives under the tested constraints.** Even retaining the excess of repeated triples, 1,993 of 1,999 rearrangements have no repeated five. The more sensitive question is how often two repeated adjacent pairs join to form a repeated triple. That answer depends on which positional information stays in place.

## Why Quire T is informative

There are 14 repeated three-group types in T. For any four-group string to recur, its first and last triples must both recur and share the same two middle groups. Only two spellings qualify, each seen once.

| Candidate | What happens in T |
|---|---|
| `chedy qokeey qokeey lchedy` | Present on f103r.53. The only other `qokeey qokeey lchedy` starts f111r.20. Keeping opening triples there leaves no place for a preceding `chedy`. |
| `cheey chey qokeey okeey` | Present on f103r.50. The left triple also occurs on f108r.15, the right on f116r.17. Six interior occurrences of `chey qokeey` can take a predecessor and successor. Two have the required predecessor, two the required successor. Both matches need to align. |

When T's opening and closing triples and all triple counts stay fixed, only the second candidate passes this check. Simulations produce a repeated four in T **149 times in 1,999 draws**. No T five can even be spelled by chaining three repeated triples. This is a conditional impossibility, not evidence that T’s writer avoided repetition. The inventory of triples could itself be structured.

Across all pages, 95 repeated triples yield 48 candidate fours and 19 candidate fives by spelling alone. Respect the available copies of each triple, its eligibility to take a predecessor and successor, and the four strata below. At most 32 fours and **three fives** survive. These are upper bounds on distinct possible spellings, allowing two copies to overlap and allowing copies in different strata. The check does not guarantee that all remaining edges can be arranged or that the candidates could occur simultaneously. [Candidate paths](TriplePaths.csv) · [Actual occurrences, positions counted from one](Occurrences.csv)

## How much of the triple excess survives?

Strict Step 4A normalized groups, 3,986 rows and 32,052 groups. Windows stay on a row and may span drawing markers, as in the full-row count. The same spelling in at least two windows counts once, including overlaps. T is quire T, all Currier B with illustration code S. Other B excludes T. The 49 unclassified rows enter the full count and form their own exchange stratum. The full count includes matches between strata, so subtotals need not sum to it.

| Population | Triple windows | Repeated types | Page, fixed row lengths | Page, fixed positions from start | Page, free lengths | Stratum, free lengths |
|---|---:|---:|---:|---:|---:|---:|
| All | 24,085 | 95 | 84.60 | 92.08 | 78.55 | 64.38 |
| T | 7,926 | 14 | 11.77 | 13.33 | 10.86 | 7.89 |
| Other B | 8,444 | 40 | 33.85 | 34.53 | 33.47 | 26.66 |
| A | 7,419 | 18 | 17.97 | 17.88 | 14.08 | 11.57 |

Each mean preserves directed adjacent group counts in the indicated pool. Holding each transition's distance to the end fixes every row length. Holding distance from the start preserves the pool's row length distribution while lengths can transfer between rows. The page comparisons change respectively 1,810, 1,877 and 6,808 of 24,085 next-group assignments on average. The corresponding full upper tails are .023, .310 and .0115. Restricting exchanges to a single row at a time, with both ends fixed, changes just 107 assignments and gives 94.62 repeated types, retaining 91.87 of the observed 95 on average. This last control has little leverage.

**A different way to count weakens the excess.** A triple occurring three times supplies three pairs of occurrences. At fixed row lengths within pages, 109 observed pairs compare with 101.30 expected, upper tail .148. Of these, 13 share a page, 17 share a sheet across different pages and 79 cross sheets, against 10.83, 13.98 and 76.50. Keeping positions from the start instead gives 88.48 cross-sheet pairs, lower tail .0645. This possible deficit changes sign under the other two page comparisons. There is no consistent localization of missing repeats.

## What happens beyond three groups?

The only repeated four, `ol shedy qokedy qokeedy`, occurs on f75v.47 and f84r.22, both M-1. No five repeats. The table gives null means and counts of zero outcomes in 1,999 simulations. Observed windows total 20,161 for fours and 16,383 for fives. Flexible-length controls can change window totals at short rows.

| Preserved inventory and position | Fours | Fives | Draws with zero fives |
|---|---:|---:|---:|
| Page pairs, distance to end | 0.784 | 0.0005 | 1,998 |
| Page pairs, distance from start | 1.352 | 0 | 1,999 |
| Page pairs, free lengths | 1.216 | 0.0100 | 1,979 |
| Stratum triples, free lengths | 1.504 | 0.0030 | 1,993 |
| Stratum triples, distance to end | 0.129 | 0 | 1,999 |

The free-length triple control produces one or fewer fours with lower tail .547. Its stratum means are 0.075 for T, 0.980 for other B and 0.428 for A. Fixing distance to the end also sharply limits capacity for fours. In these comparisons, zero fives is uninformative about a deliberate stopping rule. The results extend the earlier low-discrimination finding in register r37 and r347 to exact local constraints.

## How to replay

Run both commands here with the archived Step 4A JSONL as input. Python 3.12 and GNU g++ 14.2 were used. [replay.py](replay.py) checks the source hash, compiles [chains.cpp](chains.cpp) and generates temporary draw tables. [summarize.py](summarize.py) verifies observed window, type and occurrence-pair counts separately in Python and generates the three CSVs.

```sh
python3 replay.py /path/to/voynich_step4a_line_records_v0.6.jsonl 1999
python3 summarize.py /path/to/voynich_step4a_line_records_v0.6.jsonl
```

Each directed edge is a labeled occurrence of a pair, or a triple in the two `trip` controls. Retain the starting edges and the multiset of finishing edges in each pool. Lines with a single edge stay intact and shorter lines contribute no tested windows. At each shared interior group, or shared pair in the triple controls, uniformly permute outgoing edge labels among incoming edges. Distance controls subdivide those bins. For unrestricted bins reject the whole affected pool and redraw if any detached cycle remains. Equal positional indices preclude cycles. This samples independent compatible labeled linkings, with no chain mixing assumption. It preserves more endpoint information than a generic first-order transition model. Ending edges can move between starts when multiple rows share a pool.

[Avoidance.csv](Avoidance.csv) reports the full comparisons. `row`, `page` and `class` identify line, page and stratum pools. `end` and `start` denote the positional restrictions. `changed_continuations` counts original labeled edges followed by a different next spelling, using pairs or triples as appropriate. Sheet comparisons use the supplied physical bifolio code and require page-preserving draws. Inclusive tails use the count plus one divided by 2,000. Interpret tails only for outcomes, not diagnostics such as changed lengths or retained observed identities. These exploratory comparisons overlap, with no multiplicity correction or independent reading. Ranges describe simulated rearrangements. Rearrangement changes line vocabularies and paragraph contexts outside the row-only control and does not preserve drawing geometry.
