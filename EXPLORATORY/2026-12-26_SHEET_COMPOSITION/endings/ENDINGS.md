# Does the fourth page have a distinctive ending?

**Page four shows no consistent extra shortening.** The last line on both versos is usually short. On 21 comparable herbal sheets the fourth page has the higher shortening rank on seven, the lower rank on eight and the same rank on six. Confidence is high in the observed pattern and low in its power to distinguish writing processes.

**Strongest alternative.** A maker could plan four related pages together and still finish each page as a separate entry. A consistent extra reduction on page four, especially away from present gathering ends and after allowing for the rectos, would support a distinctive close. The direction varies with the measurement and sample.

**Disposition · Closed — unanswered** for a distinctive sheet close. This exploratory check found no stable advantage for page four. Many last lines are already the shortest on the page, and only seven gatherings contribute. No inference of equal effects, original sequence or continuity across turns follows.

## Reading the result

On an upright folded sheet, pages 1 and 2 are the recto and verso of the earlier numbered leaf. Pages 3 and 4 are the corresponding sides of the later leaf. For each eligible page, score its actual final Step 4A line by the fraction of earlier eligible lines on that page that are longer, giving half for ties. A rank of 1 means the last line is strictly shorter than every reference line. Average the paired differences equally over sheets. Positive differences favour a more abbreviated fourth page.

| Comparison | Sheets | Page 2 | Page 4 | Difference |
| --- | ---: | ---: | ---: | ---: |
| Groups per line | 21 | .9501 | .9013 | −.0488 |
| Excluding outermost sheets | 16 | .9626 | .8840 | −.0786 |
| Outermost sheets only | 5 | .9104 | .9567 | +.0463 |
| Excluding lines with marked drawing cuts | 14 | .9234 | .9497 | +.0263 |
| Same exclusion, inner sheets only | 11 | .9777 | .9522 | −.0254 |
| All running-text types and title flags admitted | 26 | .9477 | .8936 | −.0542 |
| EVA characters per line, primary sample | 21 | .9651 | .9567 | −.0085 |

The outermost sheet ends the current gathering as well. Excluding it avoids counting that position as distinctive evidence for the sheet. In the primary comparison the difference is positive in three of seven gatherings. The two largest negative sheet contrasts, A-2 and G-2, both involve a drawing interruption on the last line of page four. Excluding cuts changes both the sample and the reference lines. A missing cut flag cannot establish an unobstructed line.

**Rectos.** For the 13 sheets with all four sides usable, mean group ranks in order are .7684, .9247, .7847 and .8751. The verso difference is −.0495 and the recto difference is +.0162. Subtracting the second from the first gives −.0658. With EVA lengths the same adjustment gives +.0208. A general difference between the early and late halves of a gathering could affect both contrasts.

**Sensitivity and saturation.** On 71 eligible pages with both kinds of preceding lines, internally marked paragraph ends score .8312 by groups and .8591 by EVA characters against lines without an end mark, averaged within page and then across pages. This verifies sensitivity to a familiar layout difference. The marks could themselves reflect line length. The page endpoint test never uses those marks to decide whether text continues.

In the primary verso pairs, 12 of 21 last lines on each side already score 1 by groups. After seeing this ceiling, we also measured one minus the ratio of last-line length to the median preceding length, without clipping. Average shortening on pages 2 and 4 was **42.51% and 42.27%** by groups, **43.82% and 40.98%** by EVA characters. The latter count sums the lengths of the stored group strings, excluding spaces. Neither metric measures physical ink width or available room.

## Sample and replay

We used the exposed Step 4A v0.6 material in ordinary herbal gatherings A–G. Quire T and M-1 are skipped before group access. Of 28 sheet positions, A-1 includes a non-herbal page and B-4 lacks f12. The other 26 have four herbal pages, one hand and one Currier variety per sheet. No comparison sheet is needed for this within-sheet question. The primary rule uses P0 lines without a following right title. An ineligible terminal line excludes the page without substituting an earlier one. Among 104 sides, 13 end with another line type and two have a following title. This removes C-3, E-1, E-4, F-2 and F-3 from the paired verso sample. Every exclusion is in [eligibility.csv](eligibility.csv).

Run from this directory with Python 3.10 or later, standard library only.

```sh
python3 endings.py --out replay
for f in eligibility.csv sheets.csv results.csv internal.csv
do
    cmp "$f" "replay/$f" || exit 1
done
```

[The script](endings.py) reads [line metadata without spellings](lines.csv). To rebuild the input too, supply `--source /path/to/01-voynich_step4a_line_records_v0.6.jsonl` with a fresh output directory. The script checks the source SHA-256 and includes all 1,401 A–G rows for exclusion checks. [Sheet scores](sheets.csv) and [summaries by gathering and subset](results.csv) include all variations. [Internal paragraph comparisons](internal.csv) use only lines preceding the actual last line. Blank scores mean unavailable comparisons.

Jefftopia, [Draft 2, §4.6, page 24](https://jefftopia.github.io/voynich-study/paper.pdf#page=24), reports short endings on 130 of 172 pages using a different rule. The present check compares positions on the same parchment. It reuses manuscript evidence and supplies no independent continuity labels.
