# Which Grey Mass counts travel across readings?

**Long exact runs remain scarce. Their precise count depends on the reading.** Every tested reading gave zero repeated four-group strings inside Q20 and zero repeated five-group strings across the selected manuscript lines. Pooled four-group counts ranged from zero to three. Nothing in this count alone establishes active avoidance, deliberate variation or the absence of repeated content.

I used all 3,986 Step 4A lines (P0, P1, Pc and Pr), including the 1,084 with quire code T (Q20). This covers neither every label nor every inscription. Windows slide one group at a time within lines. A repeated type occurs at least twice. For the continuation test, AB needs exactly two occurrences **with a following group in the same line**, in the specified scope. A hit means both next groups C agree. An AB at line end supplies no opportunity.

| Reading | Q20 hits / AB | Q20 repeated triples | Pooled repeated triples | Pooled repeated fours | Original 246 AB retained¹ |
|---|---:|---:|---:|---:|---:|
| Step 4A | 3 / 246 | 14 | 95 | 1 | 246 |
| ZL, split uncertain spaces | 6 / 345 | 23 | 154 | 1 | 216 |
| ZL, choose last alternatives | 3 / 240 | 13 | 93 | 1 | 239 |
| RF1b-e | 7 / 250 | 16 | 85 | 0 | 130 |
| RF1b-er | 7 / 300 | 22 | 140 | 1 | 196 |
| IT2a-n | 6 / 330 | 17 | 129 | 2 | 189 |
| GC2a-n | 4 / 241 | 13 | 77 | 0 | — |

¹ Same literal AB with exactly two opportunities on the same two locus IDs, allowing index shifts. GC uses a different alphabet. RF's two encodings share a source. These are sensitivity checks on the same manuscript. Unless marked, uncertain spaces are joined.

## Three matches under the microscope

| Step 4A triple | First locus and start | Second locus and start | Qualification |
|---|---|---|---|
| cheey chey qokeey | f103r.50 group 4 | f108r.15 group 2 | Different pages, both C internal. GC distinguishes the strings. |
| qokal otal otam | f106v.12 group 8 | f107r.41 group 4 | Both end their lines. Even GC repeats the corresponding triple here. |
| oteedy okedy chedy | f111v.4 group 8 | f111v.41 group 3 | Same page. RF1b-e distinguishes the middle groups. |

RF1b-er and IT preserve all three on the same lines. Among 148 Step 4A pairs of opportunities on different pages with both Cs nonfinal, only one matches. This is a post hoc diagnostic. Restricting the sample changes its composition. A small fraction is uninformative about suppression until compared with a baseline that accounts for available continuations and their frequencies.

Of 95 pooled repeated triple types, **33** have at least one copy in Q20, **14** recur within Q20 and **13** occur exclusively there. The exception is `chey qol chedy` at f82r.21, f104v.4 and f111v.32. The 14/95 figure therefore answers a narrow question. It cannot by itself measure Q20's relative propensity to repeat. Q20 contributes 7,926 of 24,085 windows, and a repeat inside Q20 requires two or more of them. Counts of 14 and 3 also condition on different things. Only three of the 14 have AB with exactly two opportunities.

## Is the sole four-group repeat an artifact?

The Step 4A match is `ol shedy qokedy qokeedy` at f75v.47 groups 5–8 and f84r.22 groups 4–7, both Q13. It is one repeated **type** among 20,161 windows. The raw ZL substrings have clear dots and no uncertainty marks. IT and reduced RF agree. In detailed RF the second occurrence contains `{ch'}edy` and `qoke@152;y` where the first has `shedy` and `qokedy`. GC also distinguishes them. IT adds `shedy qol shedy qokaiin` at f78r.40 and f80r.35, where ZL has `qokain` at the latter site. Exact agreement at one encoding level need not imply identical drawn forms.

Other checks isolate specific effects.

- Splitting ZL commas increases pooled groups from 32,052 to 34,487. All 95 original repeated triples still recur on their original lines, and 59 more qualify. RF detailed and reduced keep 33,491 groups apiece yet differ by 55 repeated triple types.
- Keeping ZL apostrophes and other literal marks removes one match, `s aiin shee`, because f78r.37 has `shee'` while f46r.3 has `shee`. Stopping windows at drawings separately removes `chy daiin chey`, which crosses an interruption at f27r.3. Neither affects the four-group match.
- Step 4A merges 127 question marks and 122 numbered codes with 22 literal x characters. Excluding windows containing either kind of placeholder leaves all 95 repeated triples and the same Q20 hits, now 3/244. IT alone lacks f106r.29 in this panel. Removing that line from Step 4A produces 3/245, with 14 and 95 unchanged.
- The project register's GM1 (r138) tested one-edit renewal at paragraph starts. Its failed renewal criterion does not decide whether exact triples are unexpectedly scarce. Neither test establishes an underlying writing process.

## Reproduction

Run `python3 challenge.py /path/to/project_sources` with the supplied 01, 04 and 05 files. The script checks the packed snapshot digests and reconstructs every Step 4A token from ZL by taking first alternatives, joining commas, removing braces and apostrophes and replacing question marks and numbered codes with x. Drawing markers delimit groups. The five snapshot names with join/split suffixes preserve literal signs after removing annotations and selecting first alternatives. The shorter ZL scenario names modify one feature of Step 4A each.

[Sensitivity.csv](Sensitivity.csv) contains all counts. [Witnesses.csv](Witnesses.csv) lists all repeated fours and Q20 hits with one-based starts. [Two_opportunities.csv](Two_opportunities.csv) traces the 246 baseline ABs. A dash means loss of eligibility or a change in supporting loci. [Repeated_triples.csv](Repeated_triples.csv) scores the 95 baseline triples for recurrence on at least two original occurrences by locus, allowing shifted starts. [Support.csv](Support.csv) summarizes retention. Locus matching checks the transcript and cannot establish exact ink alignment.
