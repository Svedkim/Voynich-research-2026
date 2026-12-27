# r157 · What follows the last star?

**The equal first-three-line comparison survives.** Only f116r has an exact bridge, a single two-token phrase on line 32. The additional three bridges in its first five lines all occur on line 35. The apparent difference therefore depends heavily on one line.

## The original three page sides

The August 2026 comparison required at least one star entry on a side from f103r through f116r and a later unstarred paragraph start after its final star annotation. Three page sides qualified. Each comparison used the immediately preceding ten starred entries and the first three logical lines from that paragraph start, extended to five where available. The last star marks the **start** of the final entry. The unstarred passage begins after that entry ends.

| Page and bifolio | Last star | Ten-entry source | Source tokens / pairs | Unstarred excerpt | Target tokens / pairs | Shared bigram types / rare subset |
|---|---:|---|---:|---|---:|---:|
| f105r · T-3 | 34 | 1–34 | 330 / 296 | 35–37 | 27 / 24 | 0 / 0 |
| f107v · T-5 | 43 | 16–44 | 246 / 217 | 45–47 | 30 / 27 | 0 / 0 |
| f116r · T-1 | 27 | 1–30 | 319 / 289 | 31–33 | 32 / 29 | **1 / 1** |
| f107v · T-5 | 43 | 16–44 | 246 / 217 | 45–49 | 46 / 41 | 0 / 0 |
| f116r · T-1 | 27 | 1–30 | 319 / 289 | 31–35 | 52 / 47 | **4 / 4** |

The last two rows extend the same observations. f105r supplies three lines. The full first unstarred paragraphs have 3, 5 and 15 lines respectively. On f116r a further five-line paragraph follows. The earlier source and later target labels give page order only.

- **First three.** `ol lchedy` occurs at f116r.6 and .32, with three occurrences globally.
- **First five.** Line 35 adds `shedy qokeey` (12 globally), `qokeey qokain` (4) and `qokeey lchey` (2). The first two overlap by one token. All four types meet the saved global frequency ceiling of 15.

Equal line counts still leave different numbers of pair positions and different source inventories. The pair counts above include repeated and overlapping positions. They measure opportunity, without providing independent trials or a rate correction. The two zeroes show that recorded exact carryover does not invariably accompany this layout in the sampled windows. They leave open other forms of resemblance. The three sides share one section, include the discovery page and give no reliable general frequency or functional interpretation.

## Which comparison answers the question?

The separate `starless_paragraph_comparators` in the section benchmark includes internal paragraphs and uses up to 30 preceding lines. Its f105r.11–13 precedes more stars. Its f116r.46–50 row reports one shared bigram with the **preceding 30 lines** (16–45, including L1). The upper register alone (1–30) has zero with L2. Neither row adds a fourth transition. RRT2's 15-line comparators also answer a different question.

The five comparison records are explicit in `mix.json → architectural_transition_comparator.results` and the corpus forensic synthesis under `late_STAR_off_architectural_comparator`. Exact locations come from `diffusion.json → f116r_exact_diffusion`. [check_transitions.py](check_transitions.py) reads only those fixed comparison ranges for retrospective counts, checks the ZL3b-n star annotations and sums Step 4A token counts and within-line pair positions (tokens minus one per nonempty logical line). The saved overlaps are carried through unchanged. No further sample or test was created.

```sh
python3 check_transitions.py mix.json Step4A.jsonl Pack.txt
```
