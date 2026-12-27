# ASTRA 559–562 and 564–568 · What repeats when the unit changes?

A cross-section match can survive a change of transcription yet disappear from a list of matching entries. Two such cases come from a single four-group span on f84r.22. The effect of the comparison unit is measurable in this set.

## One span connects to both faces of f108

| Line | Four groups or matching part | Bath or star entry starts in ZL / IT |
|---|---|---|
| f84r.22 | `qokedy qokeedy qokeedy chedy` | f84r.22 / f84r.20 |
| f108r.48 | `qokedy qokeedy qokeedy` | f108r.48 / f108r.48 |
| f108v.52 | `qokeedy qokeedy chedy` | f108v.50 / f108v.50 |

All three readings preserve both links. Requiring the same entry starts across readings yields ASTRA 568's 11 matches of 10 triple types. Requiring the same actual line addresses instead yields 13 matches of 12 types. The two additions overlap by two groups and both reach the same leaf. They count as one example of an overlapping structure. See [line matches](triples.tsv) and [overlapping bath triples with distinct star destinations](overlap.tsv).

## What accounts for the triple count?

Each bath paragraph and star entry pair contributes once per distinct shared triple within lines. The 87 bath paragraphs and 318 starred entries yield the reported totals. These new simulations keep bath text fixed. Table cells give averages over 499 trials. The last column includes the upper-tail proportion with plus-one correction.

| Reading | Observed | Shuffle words | Shuffle blocks of two | Preserve both adjacent pairs by page |
|---|---:|---:|---:|---:|
| ZL | 30 | 8.16 | 13.98 | 28.485 (0.420) |
| IT | 23 | 7.78 | 12.26 | 23.07 (0.540) |
| ZL with uncertain spaces removed | 16 | 5.40 | 8.50 | 13.67 (0.258) |

The excess against weaker shuffles largely disappears once local pair frequencies are retained. ASTRA's later [synthesis](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/research/en/astra-1.md) gives 28.38 and 22.85 for ZL and IT. The present simulations implement comparable controls independently. They address the global count only. No probability for the f84r overlap follows from these controls.

The first two controls randomize each star line separately. The block shuffle uses a random initial offset and includes leftover singletons. The third shuffles right neighbours among internal occurrences of a given middle token on a page, keeping each left pair attached to its entry. It preserves the two pair distributions of triple windows and may yield windows that cannot be concatenated into a line. Entries sharing a page and comparisons sharing groups are dependent. [Full controls](controls.tsv).

## Remaining checks

- **559–560** · f111r.28 and f111v.3 end in `qotain alam` and `qotain otaim`. On f111v.20 three successive occurrences of `qotain` have different followers. The sequence `ar ain ar alam` at f104r.20 cautions against treating `ar` and `alam` as mutually exclusive.
- **561–562** · `oteedy okedy chedy` repeats twice on f111v. No common pair of immediate neighbours encloses both `okedy` and `oteedy`. For `otedy` and `oteedy` just one shared pair occurs, `qokedy … shedy`. A second frame, `qokan … qotain`, permits `chedy` or `oteedy`. The analogous `otedy` case is absent.
- **564** · Filter each line to `qokain qokaiin dain daiin` and keep consecutive transitions from qok to d. Matching endings occur in [14/25, 13/26 and 11/22](endings.tsv). Those are observed counts only.
- **565–566** · All three `cheey chey` contexts survive. f103r.50 shares its left neighbour with f79r.14 and its right with f108r.15. The reverse pair is absent. Seven cases of the two selected three-group frames survive all readings. The same middle `shedy` occurs with both changes, on f79r.41 and f80v.8.
- **567–568** · The selected f79r.39–44 and f108v.30–33 share `shedy qotain oteedy`. Its two constituent pairs are the only common adjacent pairs in these segments.

## Replay and scope

Run `python compare.py /path/to/voynich_transliteration_corpus_pack_v1.txt` with Python 3.11 or newer. No external packages are required. [Checks](checks.tsv) cover selected structural claims from Valery35's [study pages](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/studies), files 559–562 and 564–568. This is an independent implementation, with simulation seed 568 per reading.

P loci use literal readings, stripping angle markup and treating drawing breaks as separators in the line-based ASTRA comparison. Dots and commas separate groups, with commas erased in the third reading. No line turns enter the triples. Bath entries use illustration code B and Hand 2, resetting at new faces and marked paragraph starts or ends. Star entries use Quire T Hand 3 and ZL light/dark star comments including “ish” variants mapped by line to IT. Text preceding a page's first eligible star is excluded. All three readings concern the same manuscript. These checks establish local formal recurrence only.
