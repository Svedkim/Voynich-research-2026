# Counting back from the ends of the rows

[Continuation 06](../../CONTINUATION_06/sheets/README.md) established these pair identities. Here we compare their distances from the row end, test alternatives and extend the search to other leaves. [See also the photographic measurements](../junction/README.md).

The opening on **f21v.2** had already drawn attention because it resembles the opening on f18v.2. Keep reading that same row. It shares an exact pair with **another** row on f18v. The next row on f21v shares a different pair with f23r. Both counterparts are numbered 9. Both preserve the number of groups left to read.

| Passage | Exact pair | Partner | What follows on the two rows |
|---|---|---|---|
| f21v.2 | `qotchy.qokchy` | f18v.9 | `choty.tchol.daiin` and `ytol.doky.dy` |
| f21v.3 | `daiin.dal` | f23r.9 | Neither row continues |

The first pair begins at group 4 versus group 2. Its position agrees only when counted from the end. The second pair sits alone after an interruption on f23r.9. Three groups can occupy different widths. The count says nothing directly about the physical distances, or whether two rows numbered 9 are at the same height.

In [all five readings](adjacent.csv) and all three treatments of uncertain spaces, both links and their counts survive. GC reads the pairs as `4ok19.4oh19` and `8am.8ae`. The settings reuse the same manuscript. They show reading stability, not independent confirmations.

## What else shares that position?

| Row | Selected group and what follows in ZL |
|---|---|
| f18v.2 | **qokchy**.qokchy.s.g |
| f18v.4 | qotchy.qokay.**qokchy**.ykcho.ydl.dar |
| f18v.9 | qotchy.**qokchy**.ytol.doky.dy |
| f21v.2 | qotchy.**qokchy**.choty.tchol.daiin |

Strict ZL has [14 occurrences](qokchy.csv) of `qokchy` in quire 3. Ten have countable tails under the rule below. These four have three groups left. On f18v.4 the extra `qokay` falls **before** the selected group. The two rows with similar openings, f18v.2 and f21v.2, are also the only rows here containing the group twice. The copies touch on f18v.2 and have two intervening groups on f21v.2. Setting both second rows aside still leaves the f18v.4 and f18v.9 comparison, both on one page.

A fragile point is that `s.g` counts as two. GC leaves the end of f18v.2 uncertain. It also supplies another instance with three groups left on f22v.10 where ZL marks an interruption. That makes the f18v.4, f18v.9 and f21v.2 comparison safer than an exclusive claim about f18.

## How much competition is there?

The four sheets in quire 3 pair f17 with f24, f18 with f23, f19 with f22 and f20 with f21. Strict ZL gives [24 cross-sheet comparisons](edges.csv) of identical pairs. Ten have countable tails on both sides and four agree. Two agreements are the contacts above. One is `shol.daiin` at the ends of f20v.4 and f22v.14. **The fourth overlaps the very passage we started from.** The last three groups on f21v.3 are `qotol.daiin.dal`. Its first two recur on f19v.4 with one group left, there `daiin` instead of `dal`. This row reaches another sheet just as precisely.

Three combinations let consecutive rows on one page share two different pairs with the two leaves of a single other sheet. Two use the same f19v.4–5 rows and neither preserves both counts. The f21v combination does. Splitting uncertain spaces in ZL adds rivals with both counts preserved on f19v.3–4 and f22v.14–15. IT also has rivals. The focal combination survives if pairs touching the first group of the whole numbered row are ignored. Ignore row-final pairs or pairs containing `daiin` and the f21v.2 link remains alone.

## A second connection to both f18 and f23

Search a different configuration. Can three consecutive groups on a page supply **two overlapping pairs**, one recurring on each leaf of another sheet in the same quire? In strict ZL just two of 651 eligible positions qualify here. They occur on opposite sides of f22.

| Passage | Three groups | First two recur on | Last two recur on |
|---|---|---|---|
| f22r.5 opening | `ol.daiin.qokchy` | f23r.7 | f18r.12 |
| f22v.8 ending | `qokol.daiin.dam` | f18v.7 | f23r.2 |

Both [combinations](overlaps.csv) recur in all 15 settings. The f18 side follows recto and verso. The f23 side can use recto twice. There is no requirement to switch leaves on the second line. Its first pair also appears on **f23v.7**, so f23 alone supplies both pairs. And only 38 of the 651 positions have the most frequent group `daiin` in the middle. Exclude that centre and both f22 examples vanish.

What happens if we [ignore sheet membership](rivals.csv) and allow **any two other leaves** in quire 3? Nine combinations occur in strict ZL. Just one works on both faces of the same leaf, f22 reaching f18 and f23. That remains the only two-face result under every reading and spacing treatment. Its agreement with the physical pairing is worth recording with perspective. Of the 105 ways to pair eight leaves into four sheets, 15 would keep f18 with f23. This is a combinatorial reference for one selected observation. It cannot establish that sheet layout caused the resemblance.

Across [the first eight quires](counts.csv), f22 is the only leaf with both sides reaching the same other sheet by this rule in each setting. This configuration occurs repeatedly elsewhere, including in the much longer texts of quire M. Opportunities differ with text volume and repetition. We selected these comparisons after seeing the initial contacts. No probability or direction of borrowing follows.

## Replay

Run `python3 links.py /path/to/voynich_transliteration_corpus_pack_v1.txt` here with Python 3.9 or later. The script checks the pack hash. It uses the first five files separately and the ZL quire and sheet labels for simple folio IDs grouped into four pages on two leaves. Only numeric P0 rows enter. After removing paragraph boundaries, split at marked interruptions and dots. Count literal ASCII alphanumeric groups only. Commas invalidate a group in strict mode, become dots in split mode and disappear in join mode. Compare within readings only.

[Pair inventory](pairs.csv) covers strict quire 3 recurrences on different pages. Starts and segments count from one. A remaining count is available only in the last segment with an entirely readable tail. Empty cells mean unknown. Adjacent rows must have consecutive numbers. Overlap counts deduplicate anchor positions. The two-face count uses distinct leaf and target sheet combinations. Detailed overlaps cover quires A–H, summary counts all eligible quires.
