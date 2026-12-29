# What survives a line break in the Voynich Manuscript?

**Research note and open questions · 29 December 2026**  
Beinecke MS 408 · Kim Svedberg’s Voynich project · Prepared with ChatGPT

**Does a new line start afresh?** Partly. The last sign of one line gives little help in matching it to the next line’s first sign. Casey Handmer’s team reports that the **first** sign of one line does tell us something about the **first** sign of the next. Consecutive lines in the body of a paragraph begin alike about half as often as expected. A line can lose one connection to its neighbour while keeping another.

**Confidence.** High that the pairing signal we measured weakens at line turns. Moderate that the opening pattern deserves treating as a separate constraint, given its size and consistency across readings. Its cause remains uncertain. Different kinds of lines could occur in sequence and favour different openings, even if the scribe never consulted the line above.

This note brings together our [27 December synthesis](../FINAL_SYNTHESIS/README.md) and [Casey Handmer’s published research](https://github.com/CHandmer/voynich-attempts/tree/025043541399c347ddb1b39df45df6c3d90071d1). We checked the cited reports and methods without rerunning the experiments. Both projects study the same manuscript. Different transcriptions give useful checks on the reading of the ink, but they share that evidence. Our investigation remains paused. The questions below are available for others to pursue.

## 1. Which part of the previous line matters?

Imagine covering the beginning of a line. One clue sits at the far right of the line above. Another sits at the beginning of the line above. Our test used the first clue. Handmer’s used the second.

We call the strings separated by spaces *groups* because [the spaces vary](../CURRENT_SYNTHESIS/README.md#what-the-spaces-mean). In a separate [exchange study](../GREY_MASS_INVESTIGATION_v9.0/README.md), the signs facing each other across spaces predicted the recorded order of groups more reliably than counts of whole neighbouring groups. The question here is how much information the facing signs retain at a break.

In our [pairing study](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md), we took two endings and two beginnings from the same paragraph. Could the signs facing each other identify which beginning belonged with which ending? Chance was 50%.

| Where the two groups meet | Correct pairing | Central 95% of sheet resamples |
|---|---:|---:|
| Ordinary space within a line | 62.29% | 61.01–63.25% |
| Interruption by a drawing | 51.78% | 48.78–54.62% |
| Turn to the next line | 51.07% | 49.50–52.59% |

Handmer’s team compared adjacent lines, excluding paragraph openings. On 25 held-out pages, **29 of 329 pairs began with the same sign**. That is 8.8%, against 16.5% expected from the openings available on the same page. The effect also appeared in the Takahashi and Glen Claston transcriptions and was weaker in the team’s machine reading. The held-out pages gave no convincing evidence of an A–B–A alternation.

The percentages answer different questions. The first measures success in choosing between two pairings. The second counts repetitions. Together they narrow what we mean when we say that a line behaves as a unit.

[Handmer’s opening counts](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/reports/line_onset_alt.json) · [Eligibility and shuffling code](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/scripts/line_onset_alt.py) · [Lab notebook](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/NOTES.md#L17624-L17639)

### A thought experiment for anyone following up

Shuffle the interior lines of a paragraph as whole lines. Every group, space and join inside a line survives. So do the frequencies of the opening and closing signs. The shuffle changes which openings are neighbours. If the reported effect holds, we would expect more repeated openings on average.

Now **reverse** those same lines. Every neighbouring pair remains together, in reverse order. The count of equal neighbours stays exactly the same. Avoidance alone cannot tell us which way is down.

A separate entry in Handmer’s [experiment inventory, item 1025](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/reports/writeup/inventory.json#L25130-L25149) reports that transitions between openings distinguished the recorded order from its reversal in 208 of 276 held-out passages. The project marks that result as unaudited. It is a lead about direction. Choosing between two orientations is a much easier task than reconstructing a shuffled paragraph.

**Open question.** Does the opening above improve prediction once paragraph position, indentation, line length, hand and page layout are accounted for? A useful comparison would preserve paragraph boundaries, shuffle only comparable lines and reserve whole sheets for evaluation. Test repetition and direction separately. If position alone predicts as well, the case for a direct relationship between openings weakens.

## 2. Is writing around a drawing like starting a new line?

The two interruptions gave similar pairing scores in our study. Handmer’s counts show where the resemblance ends. Across 102 pages, the team examined 594 breaks. The drawing column gives the first group **after** a drawing for opening signs and the last group **before** it for closing signs. The letters are transcription labels. Their sounds are unknown.

| Sign and position | Physical line edge | Drawing edge | Ordinary interior |
|---|---:|---:|---:|
| Initial `y` | 15.5% | 16.3% | 3.8% |
| Initial `s` | 9.2% | 9.9% | 2.6% |
| Initial `d` | 17.2% | 18.5% | 10.2% |
| Initial `t` | 7.4% | 0 of 594 | 2.2% |
| Initial `q` | 16.0% | 3.7% | 13.6% |
| Final `m` | 12.4% | 2.4% | 1.4% |
| Final `g` | 3.5% | 0.2% | 0.1% |

One possible explanation is that `y`, `s` and `d` accompany the resumption of writing in either setting, while `t` and the endings `m` and `g` respond more specifically to the margins. The individual sign contrasts are descriptive. Zero observed instances of `t` in this sample cannot establish a prohibition.

**A correction matters here.** Handmer’s team withdrew the claim that openings beside a drawing also avoid repeating the opening above. Their original shuffle could pair a sign with itself. The corrected comparison found 65 repetitions against 62.3 expected beside drawings. Avoidance persisted at the left margin.

[Drawing-gap counts](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/reports/gap_starts.json) · [Selection rules](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/scripts/explore/gap_starts.py) · [Correction](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/NOTES.md#L18064-L18070) · [Corrected counts](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/reports/gap_onset_placenull.json)

**Open question.** Would the differences survive matching for available room, group length, hand and paragraph position? Check the marked interruptions against the scans. Compare ordinary interior positions, resumptions around a drawing and true line starts on the same pages. If the contrast tracks available room, a scribe adapting to space could explain much of it.

## 3. What can the spelling tell us about a folded sheet?

A sheet folded once makes two leaves and four pages. In [our reproduction of Alex Bouchard’s Study 180](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md), the two leaves of a Hand 1 sheet resembled each other more in spelling than matched neighbours did. Hands 2 and 3 remained inconclusive. A simple account based on how deeply sheets were nested in a gathering left that association unexplained.

Handmer’s team split each sheet’s lines into odd and even sets. Using frequencies of adjacent transcription characters, including markers for group edges, they asked which set of even lines most resembled each odd set. They also ranked the sheets by spelling similarity using each half separately.

| Material | Correct sheet identified | Agreement between rankings, absolute Kendall τ |
|---|---:|---:|
| Hand 1, herbal | 20 of 23 | 0.76 |
| Hand 2 | 9 of 11 | 0.78 |
| Hand 3 | 8 of 8 | 0.71 |

After inspecting the rankings, the team associated them with the frequency of `eo` in Hand 1 and the ending `-edy` in Hands 2 and 3. Hand 2 also separates strongly by subject section. Odd and even lines share pages, so page vocabulary can help identify a sheet. Neither end of the ranking has an established claim to come first. Checks of paint and drawing features in Hand 1 supplied no independent chronology.

[Sheet results](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/reports/sheet_order.json) · [Method](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/scripts/sheet_order.py) · [Interpretation](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/NOTES.md#L17832-L17841) · [Visual checks](https://github.com/CHandmer/voynich-attempts/blob/025043541399c347ddb1b39df45df6c3d90071d1/NOTES.md#L17866-L17873)

**Open question.** Can one leaf predict where its partner falls in the ranking when the two halves share no page? Compare sheets within the same hand and section, then repeat without the dominant spelling feature. Even a stable ranking would need independent physical or historical evidence to distinguish subject matter, writing sessions and intended reading order.

## What would a convincing explanation have to account for?

Our [earlier generator comparison](../../EXPLORATORY/2026-12-26/exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md) illustrates the difficulty. Starting a character model afresh on each line produced a sharp drop in pairing at line turns. In the Currier B sample it also produced almost the right overall frequency of final `m`. Yet only 2.2% of its line-final groups ended in `m`, against 14.0% in the manuscript. Those figures come from a different sample from the drawing comparison above.

A stronger explanation would account together for how groups fit across spaces, how a line opens and closes, what happens around a drawing, which relationships persist down the margin and which spellings persist across a sheet. The new question is whether a single explanation predicts several of these observations without adding a separate rule for each one.

| Possible explanation | What would give it more weight? |
|---|---|
| Meaningful writing with abbreviation or variable spelling | A recurring change of spelling linked to layout that preserves the same independently identifiable content in new passages. |
| Specialised notation in which position carries information | A positional distinction that predicts an independently identifiable function on previously unused sheets. |
| A scribal convention or a procedure capable of producing text without a message | A simple procedure that reproduces the combined patterns on fresh material. That would establish sufficiency for those patterns. Whether the manuscript carries a message would remain open. |

The combined pattern puts pressure on simple explanations. Independent random choices miss the local relationships. Ordinary prose with routine line wrapping, a simple relabelling of its letters, or copying nearby groups would each need an account of the different behaviour at the two margins and at drawings. These observations alone cannot exclude whole families of writing systems. In our [exploratory recipe comparison](../CURRENT_SYNTHESIS/README.md#does-the-drop-tell-us-whether-the-text-is-meaningful), meaningful prose also lost pairing strength when sentences ended at line turns.

These possibilities overlap. A writer can vary the appearance of successive lines while recording meaningful information. A procedure that produces convincing imitations can reveal how a pattern arises without telling us why the manuscript was made.

**The most useful first comparison is the simplest one.** Preserve the contents of each line, change its neighbours, and ask what becomes harder to predict. A result that disappears after matching for layout would be as useful to report as one that survives.

[Working assessment](../CURRENT_SYNTHESIS/README.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Casey Handmer’s project](https://science.caseyhandmer.com/voynich/)
