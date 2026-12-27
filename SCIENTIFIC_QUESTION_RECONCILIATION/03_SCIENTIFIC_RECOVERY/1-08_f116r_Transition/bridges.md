# f116r · Entry structure and exact phrase register

**The last starred entry ends at line 30. Its register shares eight distinct two-token strings with lines 31–45 and none with 46–50.** At the single-token level the two lower paragraphs share almost identical proportions of their distinct forms with the register. The apparent drop therefore depends on the unit counted.

## Original passages

The saved division follows the ten star locations in the upper register and the two unstarred paragraphs below. The ZL3b-n star comments identify the immediately following locus. The IVTFF paragraph flag `<%>` is read separately. This is the structural distinction in RS0 and [Recovery 1-07](../1-07_Marginal_Marks_and_Stars/dispositions.md). It needs no classification of star centres.

| Block | Lines | Tokens | Distinct forms | First · last | Paragraph starts at block opening |
|---|---|---:|---:|---|---|
| S1 | 1–3 | 32 | 28 | kchdpy · saly | Yes |
| S2 | 4–6 | 34 | 30 | padar · oteey | Yes |
| S3 | 7–9 | 24 | 20 | pcholchdyteody · okeeylkaiin | Yes |
| S4 | 10–12 | 33 | 33 | chdxin · olam | Yes |
| S5 | 13–14 | 16 | 16 | sarain · oleedy | No |
| S6 | 15–17 | 32 | 26 | pchoetal · chedy | Yes |
| S7 | 18–20 | 39 | 37 | pcharalor · sfxm | Yes |
| S8 | 21–23 | 37 | 32 | sairol · lm | No |
| S9 | 24–26 | 30 | 28 | qokedy · qotam | No |
| S10 | 27–30 | 42 | 40 | daiin · okaly | No |
| L1 | 31–45 | 155 | 107 | pchallarar · chy | Yes |
| L2 | 46–50 | 45 | 42 | oqokaiin · qolainary | Yes |

All 50 logical lines on this one page (T-1) contain **519 tokens**. Six openings have both markers (1, 4, 7, 10, 15, 18), four have a star only (13, 21, 24, 27) and two have only a paragraph flag (31, 46). The editorial paragraph starting at 18 spans four visible entries. Neither segmentation identifies a historical function.

## Recurrence opportunities

A phrase is an ordered sequence of consecutive Step 4A tokens within one logical line. A bridge is a distinct phrase occurring in both passages. Repeated occurrences of that phrase contribute one type. For length *n*, a line of *m* tokens supplies max(0, *m* − *n* + 1) positions. Overlapping positions share tokens.

| Passage | Tokens / types | Bigram positions / types | Trigram positions / types | Token types shared with S | Bigram types shared with S | Trigram types shared with S |
|---|---:|---:|---:|---:|---:|---:|
| S1–S10 | 319 / 190 | 289 / 284 | 259 / 259 | — | — | — |
| L1 | 155 / 107 | 140 / 138 | 125 / 125 | 46/107 (42.99%) | 8/138 (5.80%) | 0/125 |
| L2 | 45 / 42 | 40 / 40 | 35 / 35 | 18/42 (42.86%) | 0/40 | 0/35 |
| L1 and L2 together | 200 / 133 | 180 / 177 | 160 / 160 | 52/133 | 8/177 | 0/160 |

Coverage divides the intersection by the later passage's distinct types. The combined row deduplicates types across both paragraphs. Only `olr` among the 52 shared single forms occurs five or fewer times globally (four). L1 has 3.5 times as many two-token positions as L2. A zero there cannot establish an abrupt change or disappearance of local vocabulary. Exactness depends on the original transcription. For example, line 48 token 4 is the single token `dainchey`. It contributes no instance of the pair `dain chey`. No boundaries have been changed.

## The eight bridges

Positions below give **line and first token**, both counted from one, on f116r. The [full register](bridges.csv) preserves the other recorded corpus locations. The final column counts source windows containing the pair among 114 overlapping external ten-entry candidates and the f116r register. The corpus total and the number of candidate windows measure different things.

| Exact pair | Corpus occurrences | Starred entries | Upper positions | L1 positions | Windows / 115 |
|---|---:|---|---|---|---:|
| `qokeey lchey` | 2 | S3 | 9:1 | 35:4 | 1 |
| `ol lchedy` | 3 | S2 | 6:2 | 32:6 | 1 |
| `qo qokain` | 3 | S3 | 7:3 | 42:1 | 10 |
| `qokeey qokain` | 4 | S3 | 8:4 | 35:2 | 2 |
| `r ain` | 6 | S7 | 18:3 | 41:4 | 8 |
| `dain chey` | 7 | S6 | 17:1 | 36:7 | 7 |
| `shedy qokeey` | 12 | S9 | 24:5, 25:3 | 35:1 | 10 |
| `shey qokain` | 14 | S1, S10 | 1:2, 30:2 | 39:5, 40:4 | 11 |

There are ten upper occurrences across **7/10 entries** and nine L1 occurrences on **7/15 lines** (32, 35, 36, 39, 40, 41, 42). One pair alone connects both S1 and S10. The counts cannot identify a unique earlier entry for each occurrence. All eight types meet the original corpus frequency ceiling of 15.

**Which associations are specific?** Only `qokeey lchey` and `ol lchedy` occur in no competing source register. The latter also occurs outside that candidate set at f81r.31:2. Relative to the strongest external composite rival, f111v.16–39, six pairs are local only and two are shared. The saved specificity note needs qualification. Local links extend through 42, but its `qo qokain` also occurs at f111v.21:12. The last local pair absent from that particular rival occurs at 41. The last absent from every competing candidate register occurs at 35. These are descriptive last occurrences under different comparisons.

## What line 35 combines

> shedy qokeey qokain qokeey lchey olkey raiin cthar shckhy qorar

Tokens 1–2 appear in S9. Tokens 2–3 and 4–5 appear in S3, on separate lines. The intervening pair 3–4, `qokain qokeey`, occurs only once in the archived corpus count. The first two bridges share token 2. The combined line supplies three pair types without any intact upper trigram. This is an observed arrangement of fragments. It establishes neither copying direction nor purposeful assembly.

## Verification

[check_bridges.py](check_bridges.py) checks ZL and Step 4A for f116r only. It reproduces passage counts, within-line opportunities, intersections and positions using the archived tokenization. It checks reported corpus counts against the stored location lists without recounting the manuscript. Inputs are the v0.1 concordance (`blocks`, `upper_vs_lower`), diffusion (`f116r_exact_diffusion`), specificity (`bridge_specificity`), Step 4A v0.6 and the original transliteration pack. All arithmetic here is retrospective.

```sh
python3 check_bridges.py concord.json diffusion.json specific.json Step4A.jsonl Pack.txt | cmp - bridges.csv
```
