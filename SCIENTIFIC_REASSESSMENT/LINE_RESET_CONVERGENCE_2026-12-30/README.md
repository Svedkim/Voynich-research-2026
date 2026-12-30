# Do independent projects agree that Voynich lines reset?

**30 December 2026 · Convergence across six projects · External evidence**

[External research register](../../06_EXTERNAL_LITERATURE/EXTERNAL_RESEARCH_REGISTER.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Final synthesis](../FINAL_SYNTHESIS/README.md) · [Home](../../README.md)

**What does this show?** Six projects, working with different methods, report the same structure in the Voynich text. Within a line, the last sign of one group helps predict the first sign of the next. That link weakens sharply, or disappears, at the end of a line, and in several comparisons around drawings too. Lines therefore behave, in this respect, like units that reset. The agreement is strong, and one project reports it from the scans. It concerns one structural fact, not the meaning of the text.

**Confidence and alternatives.** We have high confidence that the link between neighbouring groups weakens at line breaks. Most projects work from the same manuscript and often the same transcriptions. A natural language written with attention to the line, a specialised notation, or a rule-following process without a message could all give this pattern. The structure argues against a continuous cipher or text that simply runs on across line ends, and against reading the lines as arbitrary wrapping of continuous prose. It does not decide between the remaining possibilities.

**Disposition.** This note compares published reports, with no new manuscript analysis. The investigation remains paused, with no active experiments or parked assignments.

## Six projects, six methods

We call the strings separated by spaces *groups*, because [the spaces vary](../CURRENT_SYNTHESIS/README.md#what-the-spaces-mean). The projects measure the link between neighbouring groups differently, so their numbers are not directly comparable. The contrast between joins inside a line and joins across a break can be compared.

| Project | Method | Reported result |
|---|---|---|
| [Our pairing study](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md) | Recorded against crossed pairing of two endings and two beginnings | Correct pairing 62.29% within lines, 51.78% around drawings, 51.07% across line turns; chance 50% |
| [Bouchard’s team, issue 84](https://github.com/alxbouchard/voynich-research/issues/84) | Mutual information, last sign to next first sign, above a shuffled baseline | Zandbergen–Landini paragraph text 0.188 bits within lines, 0.019 across breaks; Takahashi 0.175 and 0.008 |
| [RemoteFox, fact E1](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/docs/fakta/fakta.toml#L744-L750) | Sign-to-sign linkage across the seam between groups | Currier B 247 mbit inside a line, 5 across the line end; Currier A 138 and 4; wrapped Italian 67 and 44 |
| [Handmer’s team, in our review](../HANDMER_2026-12-29/README.md) | Line openings, resumptions after drawings, openings of consecutive lines | Pairing weakens at line turns; openings of consecutive lines still relate: a partial reset |
| [Seeredon, on X](https://x.com/JohnSeeredon/status/2137455140453978347) | Edge shapes clustered from Yale scans, without a transcription | +0.083 bits per space across 1,514 pairs; +0.066 within lines and −0.023 across 137 breaks |
| [Valery and ASTRA, fifth report](https://github.com/Valery35/voynich-structure-research/blob/9c121f2baf572ff67c86d3140252035f8a1c6a22/research/en/memory.md) | Predicting the next first sign; associations across line pairs | The last sign helps predict the next onset within lines; weak evidence across 452 line pairs |

**Our pairing study.** At ordinary spaces the recorded pairing was found well above chance. Around drawings and across line turns the score fell close to 50%, and a small residual association is possible at both.

**Bouchard’s team.** The team recomputed the link on two transcriptions. Within lines it was far above the shuffled baseline, and across breaks it fell close to it. It was stronger in Currier B than in Currier A in both readings. The team calls it a replication of known structure. The same issue supports the narrowed form of RemoteFox’s I680: the share of `t` rises along the line, and in Currier B the added effect of earlier tall signs sits mainly in the group just before.

**RemoteFox (Bystroushaak).** [Fact E1](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/docs/fakta/fakta.toml#L744-L750) records that the linkage disappears across the line end. Wrapped Italian, by contrast, keeps much of its linkage across line ends. RemoteFox also reports that the seam is almost as weak across a drawing as at a line end. Its line-edge rules describe openings: [I589](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/docs/fakta/fakta.toml#L6745-L6752) treats a line opening as a mixture of an added sign and a word selected for its first sign, and [I682](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/docs/fakta/fakta.toml#L7489-L7496) finds that the first sign of a line changes in one direction down a paragraph. The [narrowed I680](https://github.com/Bystroushaak/lets_crack_voynich/blob/3f35e5d1cdcb132820bbc33b09da6be0ab832927/data/results/2026-12-30_i680_place_or_gallows/README.md) followed our review in [issue 21](https://github.com/Bystroushaak/lets_crack_voynich/issues/21), as recorded in our [RemoteFox review](../../06_EXTERNAL_LITERATURE/REMOTEFOX_2026-12-29/README.md).

**Handmer’s team.** Our [review](../HANDMER_2026-12-29/README.md) separates two questions. The last sign of one line gives little help in matching it to the next line’s first sign. Yet the first sign of one line tells us something about the first sign of the next: consecutive lines in the body of a paragraph began alike less often than expected. A line can lose one connection to its neighbour while keeping another.

**Seeredon.** In two posts on 28 December ([first](https://x.com/JohnSeeredon/status/2137455140453978347), [second](https://x.com/JohnSeeredon/status/2137455159282429952)), Seeredon reports working from Yale’s full-resolution scans with no transcription. He froze eight edge-shape clusters from f111r and f76r, then ran the test once on four unseen Currier B pages, reporting +0.083 bits per space across 1,514 pairs (p = 0.0001). He reports that the effect dies at lag 2 and when reversed, and resets across line breaks, with +0.066 within lines against −0.023 across 137 breaks. In a [third post](https://x.com/JohnSeeredon/status/2137455185286902182) he notes that f85r1 was not significant on its own, Currier A is unresolved, and he had seen the text of f108v earlier. His protocol and notebook are not public. **This result is reported, not verified.**

**Valery and ASTRA.** Their [fifth interim report](https://github.com/Valery35/voynich-structure-research/blob/9c121f2baf57267c86d3140252035f8a1c6a22/research/en/memory.md) finds that, within lines, the final sign of a token helps predict the next onset in all three scribal groups, while across line breaks the evidence is weak. For 452 neighbouring pairs of paragraph-interior lines, shuffling within continuous runs of the same paragraph gave p = 0.0925 and 0.124 in the two readings. It also shows why the baseline matters: neighbouring lines looked much more alike against a page-wide shuffle than against a shuffle within the same paragraph, which is the cleaner control.

## How independent is the agreement?

The methods differ: pairing choices, mutual information, predictive gain and image clustering. Seeredon’s is the clearest departure, because it starts from the ink rather than a transcription. If his result holds, the effect is less likely to come from how transcribers read spaces or signs.

The evidence is less independent. All six study the same manuscript, five rely on transcriptions, and some have read and cited each other’s work. This is strong agreement about one structural fact, reached by different routes. It is not six independent clues to meaning.

## What does the structure rule out?

It puts pressure on models in which the text is a continuous stream broken into lines. In RemoteFox’s comparison, wrapped Italian keeps much of its linkage across line ends. A cipher or text that ran on across line ends would be expected to do the same, unless the break itself changed the encoding.

It does not show whether the text is meaningful. Our [exploratory recipe comparison](../CURRENT_SYNTHESIS/README.md#does-the-drop-tell-us-whether-the-text-is-meaningful) found that meaningful prose also lost pairing strength when sentences ended at line turns. A writer who treats each line as a unit, a notation laid out line by line, or a process that restarts at each line could all produce a reset. Our [earlier generator comparison](../../EXPLORATORY/2026-12-26/exploratory_checks/REPORT_EXPLORATORY_2026-12-26.md) found that starting a character model afresh on each line produced a sharp drop at line turns, but missed other features of line endings.

The partial reset matters here. Openings of successive lines suggest that lines are not wholly independent of their neighbours. “Reset” describes the link between one group’s end and the next group’s start, not every relationship between lines.

## What new evidence would justify reopening?

Our [decision record](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) asks for a material reason, such as independent new evidence, and only Kim can commission a reopening. Further agreement about this structure would not be enough on its own. These would deserve attention:

- A contemporary document, table or key that uses the same signs and has an established meaning.
- A confirmed identification of a plant, star or other drawn object that ties a label to something known.
- A working reading of even one line that others can check on new passages.
- A published, reproducible version of Seeredon’s image-based test, or another measurement taken directly from the scans.
- A demonstrated error that changes the contrast between joins inside lines and across breaks.

Until such evidence appears, the investigation remains paused.

Repository files are linked above at fixed revisions. Issues and X posts can change after publication.

Assessment by Kim Svedberg’s Voynich project with ChatGPT and Grokbot (xAI Grok).
