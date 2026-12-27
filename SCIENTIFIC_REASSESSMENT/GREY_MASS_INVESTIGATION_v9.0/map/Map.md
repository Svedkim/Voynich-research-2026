# Where can we recognize the recorded order?

**The strongest geographical distinction is between broad sections.** The herbal material is harder for this test than either the biological material or Quire 20. Differences between physical sheets look less unusual once their section and Currier composition are taken into account. The much larger apparent spread across short paragraphs and entries is compatible with how few comparisons most provide.

## One precise question about the interior

Take a row in the normalized ZL Step 4A data and split at every drawing. In each uninterrupted stretch keep both end groups fixed. Exchange two different interior groups of the same EVA character length, leaving every other group in place. Which version better fits the transitions **learned on other physical sheets**?

For each ordinary boundary, use one plus the count of its final-to-initial character pair on all other sheets. Multiply these weights across the stretch. Only three or four factors can change. Normalizing by the left character would give the same winner because the inventory of outgoing characters is fixed. A tie earns half a point. This is a choice between two complete candidates. Neither a missing string nor the whole order is reconstructed.

Of 3,986 rows, 2,953 admit at least one comparison. Across **11,979** possible exchanges the original wins 7,024, ties 2,660 and loses 2,295, scoring **69.74%** against 50%. Counting only adjacent exchanges gives 66.78% on 3,390. Excluding exchanges that even touch an end group through a scored boundary gives 69.36% on 6,136. Restricting evaluation to raw ZL bodies exactly equal to the normalized groups joined by periods gives 70.99% on 3,387. The training counts are unchanged for these restrictions. Exchanges sharing a row are dependent.

| Step 4A section | Rows contributing / available | Exchanges | Score | Away from ends | Plain ZL rows |
|---|---:|---:|---:|---:|---:|
| H, herbal | 881 / 1,602 | 2,280 | 63.9% | 62.5% | 65.0% |
| P, pharmaceutical | 191 / 224 | 1,322 | 66.5% | 65.7% | 67.9% |
| B, biological | 588 / 718 | 2,054 | 72.2% | 69.7% | 73.6% |
| Q20, quire T | 975 / 1,084 | 4,901 | 72.3% | 71.7% | 73.5% |
| T, text illustration code | 207 / 222 | 1,017 | 71.0% | 71.7% | 70.5% |
| S outside Q20 | 71 / 80 | 282 | 67.6% | 74.5% | 64.5% |
| A | 17 / 21 | 44 | 58.0% | 61.4% | 61.1% |
| C | 23 / 35 | 79 | 70.3% | 80.6% | 50.0% |

Section means here use illustration codes, separating out quire T. A and C are too small for a useful ranking. Within H, Currier A scores 64.1% and Currier B 63.7%. The latter remains below both other large Currier B populations. One possible reason is that the pooled training set represents some styles better than others. The chance to change an informative character also varies. Counting only decisive comparisons gives H 68.4%, biological 81.2% and Q20 78.1%.

## How unusual is the spread?

Two different rearrangements answer two different questions, each with 1,999 draws.

1. **Can the scorer recognize order?** Shuffle whole interior groups among equal-length positions independently within each stretch, with the scorer frozen. Repeat the entire set of swap comparisons on each shuffled row. The central 95% of pooled scores spans 48.94–51.08%. All 50 sheets score above half and 36 exceed their own upper reference limit. The folds share training data. The ranges describe these rearrangements, without adjusting for searching across locations.
2. **Does place matter beyond opportunity?** Keep the recorded row scores intact. Reassign them only among rows with exactly the same number of comparisons. Calculate the standard deviation of unit percentages weighted by their comparison counts. This preserves the observed overall advantage, unequal unit sizes and dependence inside each row. Narrowing the reassignment pools tests which geographical contrasts remain.

| Units with comparisons | Additional matching | Observed SD in percentage points | Middle 95% after reassignment | Draws at least as dispersed |
|---|---|---:|---:|---:|
| 8 sections | None | 3.47 | 0.82–2.21 | 0 |
| 50 sheets | None | 4.91 | 2.68–3.97 | 0 |
| 50 sheets | Section and Currier | 4.91 | 4.17–5.02 | 149 |
| 691 of 707 paragraphs | Page | 12.35 | 11.98–12.73 | 1,021 |
| 321 of 322 star spans | Page | 12.81 | 12.14–13.56 | 1,146 |

Exact matching leaves some scores immovable. Of the last three sets, 49, 597 and 315 units respectively vary across draws. This diagnostic assumes matched rows are interchangeable and breaks correlations between successive rows. Repertoire, hand, transcription, illustration and positional composition can still affect the result. It has limited leverage on short units and supplies no proof of uniformity.

## Locations worth inspecting

Among 22 sheets with at least 100 exchanges, F-3 (f43 and f46) scores **56.1% on 288** and M-3 (f77 and f82) **75.3% on 449**. All four F-3 page scores lie between 52.6% and 62.5%. Requiring comparisons away from the ends leaves F-3 at 53.5% and M-3 at 72.8%. These are selected examples from different sections. F-3 is weak for this predictor, which leaves open a local convention.

| Selected passage | Exchanges | Score | Range after omitting one contributing row |
|---|---:|---:|---:|
| f66r.70–81, paragraph 5 | 45 | 44.4% | 39.7–48.7% |
| f83v.11–20, paragraph 2 | 46 | 83.7% | 81.1–86.6% |
| f111r.20–22, star inside a paragraph | 24 | 41.7% | 37.5–54.5% |
| f111v.21–23, star inside a paragraph | 25 | 92.0% | 80.0–100% |

The two star spans have the same length in rows, similar numbers of exchanges and the same training set. Yet the weaker span owes 13 comparisons to its opening row, including eight ties. Remove that row and the score rises to 54.5%. The weak f66r paragraph also rises to 54.2% on the 12 adjacent exchanges alone. These examples were chosen after inspection. A conspicuous contrast in this table cannot establish a special class of entries.

**T-6 has unusual divisions and an ordinary aggregate score.** Its 208 rows contain 68 star comments and 35 recorded paragraph starts, all 35 aligned to stars. That leaves 33 of Q20’s 54 star-only starts on this one sheet. A single paragraph on f111r.6–35 contains eleven star comments and scores 64.2% on 197 comparisons. The opening paragraph on f111v.1–25 contains ten and scores 72.6% on 159. Across the whole sheet f108r, f108v, f111r and f111v score 73.4%, 72.4%, 68.8% and 75.2%. T-6 gives 72.31% on 1,143 against 72.23% on 3,758 elsewhere in Q20. Its star-only opening rows give 70.3% on 219, its ordinary continuations 71.1% on 750. The score ignores the first group as a swap candidate, so this does not retest a claim specifically about opening forms.

**f116r keeps a recognizable interior after the star register.** Lines 1–30 score 72.2% on 185, lines 31–45 score 77.6% on 87, and lines 46–50 score 80% on just 15, including six ties. The earlier register comparison found no exact pair shared by the last five lines with the register in 40 opportunities (Question Register, f116r-shift, recovery 1-08). Its question concerns the reuse of particular pairs. Familiar boundary transitions can persist after that overlap ends. The small tail gives little support for an upward trend.

## Scope and replay

Paragraphs use the page and Step 4A paragraph index plus one. Star spans start at the locus immediately after a ZL Dark, Darkish, Light or Lightish star comment. They end before the next such locus on the page or at page end, cutting off the unstarred tails beginning at f105r.35, f107v.45 and f116r.31. These are editorial proxies, including awkward placements such as f105r.10,+Pr. They have no automatic claim to the historical unit. All rows stay in the section and sheet analysis. No result measures semantic content, authorial decisions, or individual historical signs.

Run `python map.py /path/to/project_sources /path/to/output` with Python 3.12 and NumPy 2.3.5. [map.py](map.py) checks the hashes of the 01 and 04 input files. [Map.csv](Map.csv) lists all units, including ones with zero comparisons. [MapRows.csv](MapRows.csv) gives each locus separately. The null columns give the 2.5th and 97.5th percentiles and inclusive upper and lower draw counts under the first rearrangement. The omit-row columns remove one contributing row at a time from evaluation only. [Dispersion.csv](Dispersion.csv) gives all versions of the second rearrangement.
