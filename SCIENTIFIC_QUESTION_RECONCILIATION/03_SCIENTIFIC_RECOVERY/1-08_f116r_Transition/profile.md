# r156 · Where does the resemblance change?

**The page layout changes between lines 30 and 31. Exact phrase associations overlap well beyond that boundary.** The early part of the first unstarred paragraph (L1) is rich in local matches. Several lines farther down match f111v as well. A sharp switch and a smooth decay curve are both stronger claims than the records support.

![Line positions and exact two-token matches against the saved references](profile.svg)

[Line counts](profile.csv) · [Exact strings and locations](occurrences.csv) · [Original five-line windows](windows.csv) · [Reconstruction](profile.py)

## What was fixed, and when?

The first reference is f116r's own ten-entry register (S). Its span follows the visible structure. Investigators chose the external references after inspecting matches on this page. They were held fixed here. None was an independently specified prediction. Even “external” has a physical limit. f103v and f116r share bifolio T-1. f111v belongs to T-6 in the same quire.

The chart counts **occurrences on f116r** of adjacent token pairs present anywhere in each named reference. Each position counts once per reference, even if the reference contains multiple copies. It includes all exact pairs. The original rankings instead often use **distinct pair types**, a global occurrence ceiling of 15 and a rarity weight. Repeating the same pair on two lines adds a second chart hit without increasing the distinct count.

| Target | Reference | Reference tokens / pair positions | Shared types | Rare types | Saved rarity weight | Why this comparison appears |
|---|---|---:|---:|---:|---:|---|
| S, lines 1–30 | f103v.1–32 | 299 / 267 | 11 | 11 | 89.664 | Best external phrase match |
| S | f111v.1–25 | 273 / 248 | 9 | 8 | 67.784 | Second external phrase match |
| L1, lines 31–45 | S | 319 / 289 | 8 | 8 | 67.160 | First overall of 115 candidate registers |
| L1 | f103v.1–32 | 299 / 267 | 2 | 2 | 16.310 | Both recorded f103v matches occur here. The reported best f103v score does not identify a unique window. |
| L1 | f111v.1–25 | 273 / 248 | 5 | — | — | Same fixed upper competitor. Retrospective intersection only. |
| L1 | f111v.13–36 and .11–33 | 254 / 230 and 242 / 219 | 7 each | 7 each | 59.839 each | Strongest external phrase matches, identical target hits |
| L1 | f111v.16–39 | 249 / 225 | 6 | 6 | 50.983 | Strongest external composite match, second overall |
| L2, lines 46–50 | S | 319 / 289 | 0 | 0 | 0 | Exact upper-register continuity only |

For S the target has 289 available pairs, for L1 140 and for L2 40. The external windows also differ in length. Raw counts are opportunity-sensitive. The fixed f103v reference has 12 target hits above and two in L1. The fixed f111v.1–25 reference has ten above and six in L1. The comparison changes even when the two named references stay fixed. These are counts from selected passages, without independent trials. No external L2 series was recovered. Empty cells in the CSV mean outside the available comparison. Dashes above denote unreported results. The zero weight for an empty intersection follows arithmetically.

The 114 external L1 candidates comprised consecutive ten-entry windows. The archived summary preserves the leaders, the local-versus-composite trace and the f103v best score. The chart reconstructs their fixed-window intersections from the original Step 4A lines. It also carries the two upper references through L1 within that same candidate set. The two f103v hits are `shedy qokeey` and `qokeey qokain` at line 35. They also occur in S. Their recorded frequencies 12 and 4 reproduce 16.310 on the [natural-log scale](benchmarks.md). The full external order and the identity of any additional ties remain unavailable.

The [occurrence list](occurrences.csv) includes global counts only for pairs with a saved frequency in the local-versus-composite L1 trace. Other cells are blank. No global recount was performed. The four pairs exclusive to f111v.16–39 relative to S are `cheey lkeey` (2 occurrences globally), `shey okaiin` (3), `qokain chey` (6) and `chey qol` (6). The two common pair types are `shey qokain` (14) and `qo qokain` (3).

## How closely can we locate a change?

1. **Line 32** gives the first exact local match. The first five lines contain four distinct matches, three of them on line 35. The first f111v match is at 34 for the two phrase leaders and at 37 for the composite rival. The difference comes from `okaiin shckhy` at 34.
2. **Lines 39, 40 and 42** have a pair matching both S and the composite rival. Of the eight local types and six rival types, two types are common to both. Six occur only on the local side of this comparison and four only on the rival side. The last local hit absent from the rival is at 41. The last local hit absent from all 114 competing registers is at 35. The last local match of any kind is at 42. These three endpoints answer different questions.
3. **Lines 43–50** contain no exact S pair. At 44, `chey qol` matches the composite rival. It recurs at 49. The earlier paragraph benchmark accordingly reports one shared pair for 16–45 versus 46–50. That reference includes L1. It is consistent with zero for 1–30 versus 46–50. Single-token repertoire also continues into L2.

**Saved sliding windows.** The first five windows, starting at 31 through 35, all include line 35 and favor S. The next three favor f111v.16–39. Windows 39–43 and 40–44 list both f111v and f116r, and 41–45 lists f106v.15–47. The original local rare counts run **4, 5, 4, 4, 5, 2, 2, 3, 3, 3, 2**. Successive windows share four lines. Losing line 35 removes three matches at once. Returning ties and later shared hits argue against reading the first change of leader as a boundary estimate.

**Original exploratory diagnostics.** Against f111v.16–39, weighting the six local-only and four rival-only hits by rarity gives mean line positions 35.618 and 39.415, separated by 3.797 lines. The saved one-sided permutation result was p=0.14333. The signed-score correlation with position was 0.30013 (one-sided p=0.14255). These are post hoc diagnostics. They supply no precise change point or exclusion of change. We checked the two means by arithmetic and copied both permutation results without rerunning them.

The [reciprocal comparison](benchmarks.md) reinforces this limit. Moving the 15-line window from 31–45 to 32–46 leaves every shared pair type intact. A local concentration and an interleaved later association are visible. A specific line at which one repertoire replaced another is unresolved.
