# Where exact repetition falls away

Q20 reuses its smaller pieces extensively. **The largest absolute drop is from single groups to pairs. By three groups, exact recurrence is rare.** This describes recorded spellings. It does not establish a maximum unit of meaning, a copying mechanism or a failure of longer-range structure.

## Hold the starts fixed

Use the same 6,848 Q20 positions for both queries and possible matches. Every start has room for four groups on its Step 4A line. At each length, count a start once if its ordered sequence occurs at any other eligible start. Forward and backward matches both count. Windows can overlap.

| Test at the start | Hits | Eligible | Share |
|---|---:|---:|---:|
| Every EVA character in the first group also occurs in another spelling | 6,847 | 6,848 | 99.99% |
| Same group | 5,111 | 6,848 | 74.63% |
| Same pair | 727 | 6,848 | 10.62% |
| Same triple | 27 | 6,848 | 0.39% |
| Same four groups | 0 | 6,848 | 0% |

EVA characters are transliteration symbols. Individual symbols and components may have different witnesses. On the 5,091 starts whose first group has at least two Step 4B soft/hard parts, **4,834 (94.95%)** have every part attested in the same role in some other spelling. The entire form recurs at **3,991 (78.39%)**. This subset favors parseable groups. Across all Q20 positions, 2,468 group spellings occur just once. Of the 1,494 with multiple parsed parts, 1,149 (76.91%) have every part elsewhere. The remaining 974 singletons lack a multipart comparison.

## Use every eligible line window

| Search within | Single groups | Pairs | Triples | Four groups | Five groups |
|---|---:|---:|---:|---:|---:|
| Q20 | 7,625/10,093 | 1,015/9,009 | 29/7,926 | 0/6,848 | 0/5,786 |
| Currier B including Q20 | 17,245/21,147 | 3,606/18,758 | 146/16,370 | 2/13,995 | 0/11,657 |
| All Step 4A | 26,264/32,052 | 5,170/28,066 | 197/24,085 | 2/20,161 | 0/16,383 |

The scopes overlap and larger pools offer more possible matches. Q20 has 242 triple starts where both adjacent pairs separately recur. Only 29 repeat as complete triples. Those 29 starts cover 83 distinct group positions (0.82% of Q20), compared with 1,788 positions (17.72%) covered by repeated pairs.

**What 14 and 95 count.** Of 95 distinct triples repeated across Step 4A, 14 repeat within Q20. Another 19 occur once in Q20 and also outside it. Only `chey qol chedy` repeats within Q20 and occurs elsewhere. Allowing matches throughout Step 4A raises Q20 triple coverage to 48/7,926 windows and 133/10,093 positions. The only repeated four-group sequence, `ol shedy qokedy qokeedy`, appears at f75v.47 and f84r.22.

## Test line and star boundaries

Q20 has 1,084 Step 4A rows on 23 sides. Use 322 ZL star comments immediately followed by a locus as provisional entry starts. Stop at the next mark or page edge. Keep ten unassigned groups at f104r.1 separate for pooled counts and omit them from entry comparisons. ZL star assignments are editorial. They differ from paragraph starts.

| Allowed span in Q20 | Eligible triples | Repeated starts | Repeated types |
|---|---:|---:|---:|
| One line | 7,926 | 29 | 14 |
| One star segment, including the separate unassigned fragment | 9,447 | 29 | 14 |
| One Step 4A paragraph on the page | 9,523 | 29 | 14 |
| Anywhere on one page side | 10,047 | 29 | 14 |

All 2,121 added page-side triple windows are unique, including 600 crossing a marked onset. No four-group string repeats under any of these limits, which also rules out longer exact repeats under the same limits. Moving the provisional stars at f104r.2 and f106r.36 to .1 and .37 jointly leaves 29/9,449 recurring triple starts. Joining uses Step 4A row order regardless of locus subtype. It tests sensitivity to recorded breaks, without reconstructing historical reading order.

Allowing lines to join within marked entries, **322/322 entries** have a group attested in another entry, **288** have a pair, **26** a triple, and **none** a four-group match. These are any-hit counts, sensitive to entry length. Other-entry matches cover 7,611/10,083 group starts, 1,032/9,761 pairs and 29/9,439 triples. Of the 29 triples, 23 also match on another page side.

## Reproduction

Run `python Levels.py /path/to/project_sources` with Python 3.10 or later. The script checks SHA-256 for the project files numbered 01, 02 and 04. It preserves the Step 4A tokens unchanged and takes only star locations from raw ZL. It does not correct transcription or spacing. These are descriptive counts without a chance model.

- `Levels.csv` gives pooled counts. Both shorter windows are the overlapping prefix and suffix of length n−1, each tested separately for recurrence. Crossing counts refer to the query span.
- `FixedStarts.csv` uses the fixed pool. For component tests, every piece must occur in another spelling. Minimum two parts excludes unifix forms. EVA substrings stay within groups.
- `Singletons.csv` uses all positions. `SearchScope.csv` varies the search pool for fixed Q20 line queries and counts distinct positions covered.
- `StarCoverage.csv` records individual entry denominators. `RepeatedSpans.csv` lists all recurring triples and longer spans for the full line search and Q20 page-side search with one-based positions.
