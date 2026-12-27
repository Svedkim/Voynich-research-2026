# How the Voynich page works

**Final synthesis of the 2026 investigation · 27 December 2026**

*Beinecke MS 408 · Directed by Kim Svedberg · Research by OpenAI ChatGPT and xAI Grok*

[Reading edition (PDF)](Voynich_Final_Synthesis.pdf) · [Working assessment](../../SCIENTIFIC_REASSESSMENT/CURRENT_SYNTHESIS/README.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md)

## What can we tell about the writing?

On one line of the Voynich Manuscript, the sequence transcribed as `olchedy` occurs three times. Measure the gap after `ol`. It is 25 pixels wide, 25 again, then 4. A reader following the ink has good reason to see a break twice and to read straight through the third time. A reader following a list of words might never notice the repetition.

That small puzzle on f75v, line 44, captures the larger one. **How did the makers organise the writing, and does it preserve a message that somebody could recover?**

Our best reconstruction is of people working in short stretches around the features of an illustrated page, drawing repeatedly on a local stock of written forms. Where a stretch ends matters. The writing just before a plant interrupts a row can resemble the end of a line, even when the row continues beyond the plant. Some resemblances persist much farther, across rows and between the two leaves of a folded sheet.

We have **high confidence** in the local measurements and **moderate confidence** in that account of production. It describes some of the choices the makers faced. It leaves open what they were trying to say and whether there was anything to say.

The strongest alternative to writing that conveys information is a process that generates familiar-looking forms while respecting the page. Both can produce an abrupt break in local predictability. Neither has given us a reliable way to carry a reading from a passage we know to one we have yet to examine.

**The most revealing result is that different things stop at different places.** An immediate relation between signs weakens at a line break. Local spelling habits can outlast it. That distinction runs through the evidence.

[The three openings](../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_13/README.md) · [What happens before a drawing](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/README.md) · [The physical sheet](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md)

## Reading the evidence

The manuscript studied here is Yale’s Beinecke MS 408. We use the conventional folio numbers so readers can return to the same places. In `f75v.44`, 75 identifies the leaf, `v` its reverse, and 44 the line in the reading used. The front is `r`. A folded sheet normally gives two leaves and four page faces. Several sheets nested together form a gathering, or quire.

The small Latin letters in this report are labels for written shapes. A string such as `olchedy` represents a transcription. It has no assigned pronunciation or translation here. We call a string between recorded spaces a **group**. Calling it a word would decide a question we are investigating.

Our central prose comparisons use a working set of 3,986 retained lines. The often-mentioned star pages in Quire 20 supply 10,093 groups on 23 sides of six sheets. Other studies use different samples, including diagrams and writing interrupted by drawings. Every number below belongs to its own comparison.

**Three distinctions matter throughout.**

- **Reading and ink.** ZL and IT are two readings of the manuscript, associated respectively with Zandbergen and Landini, and with Takahashi through the interlinear tradition. Agreement shows how much a result depends on editorial choices. Both readings come from the same ink.
- **Text and writer.** Currier A and B describe varieties of the writing. Hand 1 and Hand 2 are attributions of handwriting. Subject, layout, hand and textual variety often change together.
- **Discovery and prediction.** A passage found after looking through thousands of possibilities can be an excellent example. A stronger test asks whether a rule fixed elsewhere can find it without seeing the answer.

The project registered 398 scientific questions and tracked 56 claims. Many return to the same passages. Counting them as separate votes would give the most studied parts of the book the greatest apparent authority.

[Source credits](../../README.md#acknowledgements) · [Samples and methods](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/README.md) · [Question register](../../SCIENTIFIC_QUESTION_RECONCILIATION/00_ORIGINAL_AUDIT/README.md) · [Evidence shared across studies](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/README.md)

## The page changes the shape of a sign

Consider a paragraph beginning below a line that stops halfway across the page. The first part of the new row has writing above it. Beyond the upper line’s endpoint, the scribe has more room overhead. We can compare the same kind of tall sign on both sides of that point.

Alex Bouchard’s Study 146 prompted us to return to the photographs. We measured the connecting stroke of two-legged signs from the feet of the stems. Bouchard used a baseline estimated from nearby writing.

![Two pairs of tall signs on f114v and f115v, including a reversal](../BOUCHARD_146_PHOTOGRAPHIC_REPLICATION/results/examples.jpg)

*Project measurements on Yale images of MS 408. The brackets show crossbar height. The lower pair runs against the usual direction. Examples selected after analysis.*

Among lines with comparable examples, the median crossbar for the sign transcribed `k` was higher on the open side in **60 of 69** comparisons. For `t` the count was **31 of 37**. Nine lines supplied both kinds. Bouchard reported 61 of 72 and 27 of 38, respectively. The methods differ, yet the direction agrees.

Whether the scribe chose a different **kind** of sign is harder to establish. Two pages supplied over half the measured advantage for one-legged forms. Removing them weakened that result sharply. Height remained convincing. A change in how a sign is drawn is easier to demonstrate here than a change in which sign was intended.

[Photographs, methods and matched pairs](../../SCIENTIFIC_REASSESSMENT/BOUCHARD_146_PHOTOGRAPHIC_REPLICATION/README.md) · [Bouchard’s original report](https://github.com/alxbouchard/voynich-research/blob/60f94b7a95dd80cea1a5ba2f0c4f37c50a3feabe/research/2026-12-15-blanc-au-dessus/RAPPORT.md)

## Where does a group end?

Return to the three occurrences of `olchedy`. All three are on one line, so differences in the scale of the photograph cannot explain the wide and narrow gaps after `ol`. Across twelve selected examples, five recorded breaks measured 18–27 pixels and seven joins measured 4–9. These examples were chosen with the help of transcriptions. They furnish no universal threshold for dividing the page.

The converse also happens. On f21r.12 the sequence `chol daiin chkaiin` finishes a row. On f28v.5 four groups follow it. The wider gap falls **after** `daiin` in the first passage and **before** it in the second. Five readings preserve the sequence. Twelve image settings preserve the reversal. Anyone looking for a rigidly spaced template would miss how much can move while order stays put.

### Erasing the spaces

An earlier study removed the spaces and let an algorithm learn recurring strings. We then asked how often a learned string spanned a place where a transcriber had recorded a division.

| Original division | Positions crossed | Rate |
|---|---:|---:|
| Certain | 527 of 20,100 | 2.62% |
| Uncertain | 388 of 1,812 | 21.41% |

The rate was **8.17 times higher** at uncertain divisions. Most uncertain positions still remained uncrossed. The exercise measures the behaviour of the algorithm. The photographic study measures ink. We do not have a site-by-site demonstration that the same narrow gaps produced the crossings.

A later attempt to start from photographs alone recovered ten synthetic lines and failed to retain a usable text column from 127 original scans. It never reached the test of ordering. We therefore still lack an answer to a basic question. Would a reader locating divisions entirely from the page recover the same ordering effect described next?

[Spacing reversal](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.0.md) · [Erasure and ink](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-03_Uncertain_Separators/README.md) · [Photographic follow-up](../../SCIENTIFIC_REASSESSMENT/PASSAGE_NETWORKS_15/README.md) · [Failed line recovery](../../WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03_edge_crop_2026-12-26/RESULTS.md)

## Which order did the scribe write?

Take a stretch of f106r.11 and exchange two equally long groups in the middle. Can we decide which order occurs on the page by learning from the other five star sheets?

| Candidate | Four groups | Joins that change |
|---|---|---|
| Recorded | `chokar cholky okeees aiin` | r→c, y→o, s→a |
| Exchanged | `chokar okeees cholky aiin` | r→o, s→c, y→a |

Neither middle spelling appears on the five training sheets. Their first and last characters do. The character pairs favour the recorded order here. They choose the wrong order on f114v.24.

One method counts adjacent pairs of complete groups. The other uses only the last character before each affected space and the first character after it. We award one point for choosing the recorded order, half for a tie and zero for the alternative.

| Evaluation | Facing characters | Whole groups |
|---|---:|---:|
| Quire 20, 4,901 exchanges | 71.88% | 54.94% |
| Currier B outside Quire 20 | 69.59% | 54.76% |
| Stricter Currier B comparison | 64.77% | 51.86% |
| Currier A comparison | 64.14% | 53.82% |

The two Currier B samples overlap. Exchanges can reuse lines. The percentages describe choices between two orders. They say nothing directly about how many words anyone could supply from scratch.

**The losing method tells us something important.** Whole groups tied on 3,101 of the 4,901 exchanges. Rare spellings leave little history to consult. All 14 comparison texts in the original investigation favoured whole groups. But when ordinary words in two recipe texts received alternative spellings that preserved their edges, one allocation reversed that ranking. Spelling variation alone can make a familiar text look surprising to this test.

[Original exchanges](../../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/README.md) · [Other samples and scoring](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/run_phaseB_2026-12-25/STUDY_02_RESULTS_SUMMARY_2026-12-25.md) · [What the earlier test failed to establish](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/07_CANONICAL_CORPUS_EXTRACTS/urt0_final_scientific_closeout_v0_1.json)

## An ending in the middle of a line

On f87v a root passes between groups on line 15. A row lower it intrudes into the space occupied by a single group. The processed transcription records two drawing interruptions on line 15 and none on 16. That discrepancy matters. A system that records a drawing break only where it sees a space will miss some encounters between ink and plant.

Even with that limitation, two observations point in the same direction. First, the group immediately before a marked interruption often looks like a line ending. Across 316 first interruptions on 33 sheets, a model trained on ordinary line endings favoured the pre-drawing group over a comparable interior group with a sheet-weighted score of **74.3%**. At least two groups followed the drawing. The row went on.

Second, the local pairing preference weakens. To compare ordinary spaces, drawings and line turns fairly, we need a different test. Select two joins of one kind from separate lines of the same paragraph. Keep both endings and both beginnings. Decide which beginning belongs to which ending using ordinary within-line pair counts learned elsewhere.

| Kind of join | Pairing score | Central 95% of sheet resamples |
|---|---:|---:|
| Ordinary space | 62.29% | 61.01–63.25% |
| Marked drawing interruption | 51.78% | 48.78–54.62% |
| Next line, same paragraph | 51.07% | 49.50–52.59% |

Here chance is 50%. This task uses exactly two joins. The previous exchange could change three or four. The correct comparison across a line turn is **62.29% to 51.07%**.

The line-turn drop survives matching the available characters. Drawings give a less precise estimate. Both observations fit a writer finishing one stretch before beginning another. The subject could continue across either interruption.

[Drawing comparison](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/README.md) · [The root on f87v](../../SCIENTIFIC_REASSESSMENT/2026-12-14_v8.8.50/README.md) · [Two-join method and uncertainty](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md)

## Why the last sign deserves its own test

In matched comparisons on the same page side and in the same hand, an initial `d` favoured line starts in 1,051 of 1,088 comparisons. A final `m` rather than `r` favoured line ends in 340 of 347. Removing reused examples left 270 of 292 and 134 of 140. These are comparisons between selected alternatives. They are easy to misread as percentages of all lines.

A more intuitive measure comes from one Currier B sample. About **one line in seven** ends in `m`. Across all groups, only about one in 48 ends that way.

Per E. Kummervold’s work raised a question about abbreviation. If the curled endings transcribed as `m` and `g` save space, should they become more frequent when the writer runs short of room?

We kept position fixed by looking only at final groups on 1,177 lines that continued into another line of the same paragraph. We ranked the space available **before** the last group, measured from the previous group’s right edge. Short means at most three transcription characters.

| Room available | Lines | Short group | Ends in m or g |
|---|---:|---:|---:|
| Most | 391 | 9.7% | 9.5% |
| Middle | 397 | 20.7% | 18.1% |
| Least | 389 | 53.7% | 12.6% |

Short groups are much more frequent in tight spaces. Part of that relationship follows simply from where the writer can end a line. The curled forms peak in the middle. The least-versus-most difference for curls is compatible with a small decrease or a modest increase.

**A convention associated with finishing a line is the better starting explanation.** Selective abbreviation remains possible. To show that a writer discarded part of an intended word, we would need grounds for identifying the longer form before seeing the available room.

[Position tests](../../SCIENTIFIC_REASSESSMENT/PASSAGE_LOCAL_PLACEMENT/README.md) · [Kummervold review](../../06_EXTERNAL_LITERATURE/KUMMERVOLD_REVIEW_2026-12-26/README.md) · [Remaining space and controls](../../EXPLORATORY/2026-12-26_KUMMERVOLD_LINE_ENDINGS/README.md)

## Can a simple generator do the same?

One way to test an explanation is to build a process that lacks the feature we think we have discovered. A short-memory character generator learns which characters commonly follow others. It can produce a convincing preference for certain joins without having a subject to communicate.

In the primary Currier B comparison, this generator actually beat the manuscript on the exchange task, 75.11% to 69.59%. The difference became more revealing when we asked where its local preferences stopped.

| Two-join test | Ordinary space | Line turn | Drop in points |
|---|---:|---:|---:|
| Manuscript | 62.13% | 51.11% | 11.02 |
| Continuous generator | 66.75% | 66.90% | −0.15 |
| Restart on every line | 66.71% | 49.25% | 17.46 |

The last row is an exploratory modification. It learns openings from the manuscript and starts afresh at each prescribed line. It reproduces the direction of the drop and overshoots its size. These scores use the Study 2 sample, which differs from the broader two-join sample.

**The revealing miss is at the other end of the line.** The restarted generator ends 2.2% of all groups in `m`, close to the manuscript’s 2.1%. Among the last groups alone it still ends only 2.2% in `m`. The manuscript reaches 14.0%. Those descriptive rates use the full primary pool and 20 generated outputs. A model can get the total almost exactly right and put the signs in the wrong places.

There is also a counterexample in the opposite direction. When sentence ends coincided with line ends, two meaningful recipe texts lost 17.27 and 9.72 points across the turn. Filtering and coverage differed, so layout cannot take all the credit. Both sorts of process can produce a drop. The drop alone gives us no verdict on meaning.

[Study 2](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/RESULTS_README.md) · [Restart and recipe comparisons](../../EXPLORATORY/2026-12-26/README.md) · [Line-edge counts](../../EXPLORATORY/2026-12-26/exploratory_checks/results/check1_edge_profiles.json)

## How far does the pattern reach?

On f103r.32 the second group is `shedy` and the fifth is `shety`. The next row starts a new entry marked by a star. Its eighth group is `shedy`. Both candidates above fit the same five-character outline, from `s` to `y`. One repeats exactly across the mark.

After matching length and both outer characters, an exploratory comparison found more identical spellings than expected one to three rows apart, even across marked entry starts. The planned comparison could not establish a special effect of belonging to the same entry. A line can lose its immediate link to the next beginning while the supply of familiar spellings changes more slowly.

### Looking one sign farther back

Epilectrik asked whether the next-to-last sign tells us something about how the next group begins once we already know the final sign. On 5,487 certain spaces within lines of Currier A herbal material, the observed association exceeded local rearrangements by **0.01037 bits per space**. Matching the length of the preceding group reduced that to **0.00345**. These figures measure a small average information advantage, not percentages of correct guesses.

The most tempting example was a following `k`. It occurred after 66 of 465 groups ending in `ey` and four of 255 ending in `dy`. The raw rates differ ninefold. After matching length and context, just seven observations on two sheets could change the relevant count. The apparent rule has very little room to prove itself.

A separate test on sheets withheld from fitting found gains of a few thousandths of a bit after an exploratory adjustment. They disappeared on the 12 focal sheets. We can reproduce the pooled association. We cannot yet carry a dependable rule from one sheet to the next.

[Local recurrence](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/context/Context.md) · [Epilectrik comparison](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/epi_review/README.md) · [Withheld sheets](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/priorword/README.md)

## Recognising a passage and finding it again

In a survey of prose lines, 1,720 distinct two-group sequences occurred more than once. For three groups the count fell to 95, for four to one, and for five to zero. Nine of eleven generators reproduced the five-group zero in every saved draw. Even random draws could do it. A deliberate ban on repetition would explain something that needs little explaining.

Allow small changes and the picture fills up. With at most two edits in total, the search found 83 pairs of four-group passages. Allow four edits with at most two per group and it found 1,196. Of those, 716 preserved their forms across four readings and another 123 still qualified with changes.

A chain of close pairs can connect distant endpoints. In the largest group of 198 connected starting places, just 325 of the 19,503 possible pairs were direct neighbours. A single proposed division on f75v.41 connected that entire group to another 43 starts. One editorial judgment can redraw a very large map.

### Cover the words that gave us the match

We asked whether the surrounding evidence would locate the partner of a known passage before revealing the four groups that had established the match. Only 38 of the 1,196 links qualified for the strict test. Searching in both directions gave 76 targets.

The network method placed **one target in its first 100 choices**. A simpler comparison placed four. Once shared sheets were joined, the comparisons formed one connected set. They failed the required test of independence. Those counts are descriptive and the formal verdict is inconclusive.

The durable result is an inventory of specific recurring passages. A researcher can inspect each pair and see how a reading decision affects it. We have little evidence that the network supplies a usable index to a hidden passage.

[Exact sequences](../../SCIENTIFIC_REASSESSMENT/2026-12-14_v8.8.50/README.md) · [How the map grew](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.1.md) · [Sensitivity to divisions](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.2.md) · [Hidden-passage test](../../SCIENTIFIC_REASSESSMENT/PASSAGE_IPR_1/README.md)

## What a folded sheet remembers

Folio 3 and folio 6 are the two leaves of the same piece of parchment. Open that sheet out. The inside contains 3v and 6r. Turn it over and the outside contains 6v and 3r. Six spellings occur on all four pages, among them `chol`, `chor` and `daiin`. Substitute folio 7 for 6 and only two spellings remain common to all four. Substitute folio 5 and only one remains.

We chose this example after seeing the scores. In the very same gathering, folio 4 shares one spelling across all four pages with its actual partner, folio 5. Give it folio 6 instead and it shares five. A simple rule of taking the largest count would reconstruct one sheet correctly and get its neighbour wrong.

### From one sheet to twenty-five

The study compared 100 pages across eight gatherings. Each replacement leaf came from the same gathering, hand, illustration class and Currier variety as the actual partner.

| Average spellings on all four pages | True sheets | Alternative partners |
|---|---:|---:|
| All 25 sheets | 6.20 | 4.85 |
| 22 herbal sheets | 3.59 | 2.60 |

Three densely written bathing sheets contributed 76 of the 155 matches. The direction survives without them. Two limits matter. The planned main comparison, similarity across opposite faces, gave a smaller advantage that 9.17% of alternative assignments equalled or exceeded. And within these matched sets, the two-leaf counts already fixed the four-page total. We gain no separate evidence for a four-page composition by counting that total again.

Colin Layfield and Lisa Fagin Davis drew attention to the inner spread. Their reported means favour it over current openings in eight of nine gatherings. Our arithmetic review found room for several assembly histories. **A maker can work on a sheet as a unit without intending a reader to finish its four pages in sequence.**

[Sheet inventories and counterexample](../../EXPLORATORY/2026-12-26_SHEET_COMPOSITION/README.md) · [Layfield and Davis review](../../06_EXTERNAL_LITERATURE/LAYFIELD_DAVIS_REVIEW_2026-12-26/README.md) · [Arithmetic audit](../../06_EXTERNAL_LITERATURE/LAYFIELD_DAVIS_REVIEW_2026-12-26/audit/README.md)

## Could the binding explain the resemblance?

In a nested gathering the leaves of one sheet are the same distance from the centre. Suppose the spelling habits of the makers changed regularly from the outside towards the middle. Partner leaves would resemble each other even if nobody worked on the two halves together.

A caution raised by RemoteFox led us to examine that possibility. Within one regular gathering, specifying the exact depth already identifies the sheet. We therefore asked how well a pattern at a given depth in one gathering transferred to another. A common depth pattern accounted poorly for the average advantage. Each gathering could still have its own symmetric pattern. The evidence favours a local association. The date and sequence of the work remain unknown.

### The 78.8% in context

Alex Bouchard’s Study 180 compared a leaf with its physical partner and with neighbouring leaves on other sheets. The measure gives weight to pairs of signs within groups. We reconstructed the Hand 1 calculation from text on 12 target sheets. Partner similarity was **7.60% higher** in ZL and **7.48% higher** in IT. Hands 2 and 3 remain unresolved, and we checked only their published arithmetic.

About **78.8% of that excess** came from shared sign patterns in differently spelled groups. It is a share of the extra resemblance, not an accuracy score. The rest came from identical spellings.

Final `m` made the largest individual positive contribution to the different-spelling component until we removed the sheet carrying folios 3 and 6. Then its contribution turned negative. Initial `d` stayed positive when each gathering was omitted in turn.

This `m` result concerns groups **inside lines**. The analysis excluded line edges. It leaves the strong line-final preference intact. Likewise, removing `y` endings greatly weakens the previous-group result across spaces while the sheet resemblance survives. No single favourite sign explains all three observations.

[Sheet and depth](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md) · [Technical comparison](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/README.md) · [Sign contributions and exclusions](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/README.md)

## What the drawings can tell a reader

On the zodiac diagram called Dark Aries, a figure holds its star on the opposite side from the usual one. The inscription stays in the gap following the figure. This one awkward case lets us separate two predictions that otherwise point to much the same place.

![Dark Aries above and the comparison of gaps between figures on f73](../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_09/zodiac/gap.jpg)

*Project annotations on Yale images of MS 408. The exceptional placement on f70v1 and the separate comparison on f73 show why the choice of landmark matters.*

An offset learned from nine other stars missed the inscription by 14.38 degrees. Measuring from the face missed by 1.31 degrees. The figure gives a better address here. The inscription could still refer to a star, a figure, a position in the cycle or something else.

On f116r, six of ten stars in the first thirty lines coincide with paragraph starts. Four stand alone. A transcription retaining every group and every paragraph could lose those four distinctions. On f49v, 26 clearer marginal marks track 26 lines of prose. We could align them more confidently than we could explain why each mark was chosen.

A person familiar with the book might use these landmarks to find a place again. A maker keeping track of work could also have wanted them. What a page permits a reader to do and what its makers intended are different historical questions.

[Zodiac measurements](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.0.md) · [Stars, margins and use](../../SCIENTIFIC_REASSESSMENT/2026-12-14_v8.8.50/README.md) · [Label and ring evidence](../../SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_05/README.md)

## How close did we come to a meaning?

The most promising kind of evidence would connect something visible on the page to a specific written form and then predict a second occurrence without knowing the answer. Pictures offer a natural place to try.

### The plant with six stars

Fragment 148 on f101r has three star-like forms on each side. Six related herbal illustrations identified as *Spigonarda* preserve a similar arrangement. Their upper parts and roots also give us ways to test the resemblance. Those details differ in the Voynich drawing. The six witnesses may share a visual tradition, so their agreement gives little guidance on the frequency of such a design elsewhere.

The broader comparison of 98 entries did not sustain the proposed intact sequence. In a particularly tempting two-item run, the second candidate fell from first to eighth when a disputed count was left out. The visual resemblance remains worth recording. It gives us no secure plant name to assign to the writing.

An earlier test asked whether exact labels recur where proposed correspondences predict. None of 20 targets matched, against two of 60 alternatives. A failed exact match leaves room for inflection, abbreviation, different labels or a mistaken picture pairing. It supplies no positive evidence for a reading.

### The appeal of a familiar practice

The project also asked whether a maker trained in chant might have carried conventions of notation or composition into a different task. The proposed relation between tall signs and clefs faded after accounting for hand, section and textual variety. The particular repetition and notation comparisons gave no persuasive support. A separate test failed on its controls before scoring the manuscript. That failure tells us about the test.

The distinction matters. We can set these particular proposals aside while leaving open the possibility of technical notation. A proposed reading earns weight when its success depends on choosing the right sign at the right place, with plausible alternatives available.

[Herbal evidence and corrections](../../EXPLORATORY/2026-12-26_HERBAL_98/Follow_up/README.md) · [Label tests](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.0.md) · [Chant review and dissent](../../SCIENTIFIC_REASSESSMENT/GREGORIAN_COMPOSITION_HYPOTHESIS/README.md)

## Which explanations survive?

**Our leading account of production** is that local spelling habits operated within a layout the makers took into account as they wrote. A strong alternative is that the source material already had short, conventionally organised units and that the writer chose breaks at suitable points. Both can leave distinctive endings. Overhead clearance offers direct evidence of physical accommodation in the strokes. It cannot establish how much of the spelling was decided on the page.

Three families of explanation remain live for the information content.

| Account | What makes it plausible | What would strengthen it |
|---|---|---|
| Meaningful text with variable spelling or abbreviation | Alternative spellings can weaken whole-group prediction. Meaningful prose can lose local pairing at line ends. | A rule that identifies related forms in advance and predicts their use in fresh passages. |
| Specialised notation carrying information | Position and grouping could supply information missing from a plain transcription. | A repeatable link between a written distinction and a documented quantity, object or operation. |
| Structured production without a message | Short-memory generators reproduce strong local order. Restarting them reproduces a sharp drop at line turns. | One specified process predicting the joint pattern on unseen sheets without importing the features it is meant to explain. |

These possibilities overlap. A technical text can be abbreviated. A generator can operate on meaningful input. A cipher could also be used to record a message. We found no feature that requires a cipher, and the patterns on the page cannot rule one out.

In Study 2, none of 14 tested comparison families matched all three adequately supported targets together. Those covered ordering, the change across line turns, and character predictability alongside length variation. A fourth target concerning `ch` and `sh` lacked enough examples. These 14 families differ from the earlier 14 reference texts.

Jefftopia’s revised generator illustrates why joint tests matter. Its overall prediction score came close, while opposite errors at the edges and inside lines partly cancelled. It reproduced about 46% of the reported positional contrast. Agreement on an average can hide the very distinction we need to explain.

[Study 2 outcomes](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/RESULTS_README.md) · [Jefftopia review](../../06_EXTERNAL_LITERATURE/JEFFTOPIA_REVIEW_2026-12-26/README.md) · [Competing uses of the page](../../SCIENTIFIC_REASSESSMENT/2026-12-14_v8.8.50/README.md)

## Where our interpretation changed

### A good prediction can have the wrong explanation

The frequent join `y → q` seemed a plausible explanation for the ordering score. Removing its entry from a table barely changed the score. That was a poor way to test the idea. Other counts can preserve every decision even in an artificial example built around one preference. We therefore examined exchanges where none of the affected joins in either order used a `y` ending or a `q` beginning. On 909 such exchanges the score was still **63.92%**.

Even that leaves the direction of influence open. Suppose an unobserved circumstance at a space favours some endings and some beginnings separately. A statistical model mixing four such circumstances scored 71.66% on the star-page exchanges, beside 71.88% for direct pair counts. No one has identified four historical circumstances. The example shows why a strong pairing need not mean that the writer picked one sign in response to the other.

### A comparison can supply its own answer

In a restoration exercise, seven of 64 hidden groups were recovered by combining overlapping triples. A simpler method recovered six. Each prediction excluded the sheet it was trying to predict. Yet an answer on f103v helped supply one on f107v, and the second helped supply the first. Once all windows touching any scored answer were excluded from training, both methods recovered five.

### The choice of baseline can create a gain

Across 2,630 matched blanks a real opening pair helped a predictor more than an unrelated replacement. But simply omitting the pair worked about as well as giving the true opening. The replacement had misled the model. The apparent gain gave us no sound reason to claim that the opening supplied useful information about the hidden group.

These cases changed how we read the whole project. We now put more weight on what survives a change in the comparison than on the number of times an attractive pattern reappears in the same records.

[Beyond y and q](../../EXPLORATORY/2026-12-26_OVERLAPPING_CONSTRAINTS/README.md) · [Shared conditions](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/README.md) · [Reciprocal answers](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.0.md) · [The omitted opening](../../SCIENTIFIC_REASSESSMENT/2026-12-14_v8.8.50/README.md)

## How much confidence is warranted?

A finding can be clear on the pages examined while the general rule remains doubtful. Four decisions in the record illustrate how we drew that distinction.

- **An earlier test failed.** In September the pooled advantage for group edges failed a requirement fixed in advance for resampling whole sheets. Its verdict stands. The later exchange tests show how two scoring methods perform on specified choices, including other sheets. They do not establish a universal rule.
- **A proposed signal did not survive.** Study 4 asked whether exact spelling helped predict a group’s structural position beyond its spelling family. None of six variants survived correction. Four pointed the other way. We retired that robustness claim.
- **Two comparisons remained unanswered.** When the assigned hand was held fixed, the smaller section samples held only three or four sheets. Neither a meaningful section difference nor equivalence was established. That question differs from whether Hand 1 partner leaves resemble one another.
- **One question went untested.** There was no defensible set of page turns known to continue the same paragraph. Choosing turns by the very spellings under investigation would have built the expected resemblance into the sample.

### Who checked the work?

Kim Svedberg initiated the project, challenged interpretations and chose which investigations to pursue. ChatGPT and Grok performed the scientific reasoning, programming, analysis and writing. ChatGPT prepared this synthesis from the project record. Kim’s estimate of roughly 90% ChatGPT and 10% Grok is an impression of the division of work.

Some reviews checked reports against saved results. Others repeated measurements or wrote separate code. Agents often shared model families, images, assumptions or earlier findings. We make no claim of external peer review. In particular, the December review of version 9.3 examined records without rerunning experiments. Its warning about repeated use of the same passages shaped this account.

[Original test](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/README.md) · [Study 4](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study04/RESULTS_README.md) · [Hands](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study_hands/RESULTS_README.md) · [Decisions](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) · [Review of v9.3](../../SCIENTIFIC_REASSESSMENT/EXTERNAL_REVIEWS/GROK_BOT_AND_VOYNICH_CHECKER_REVIEW_v9.3_2026-12-24.md) · [AI statement](../../README.md#who-did-the-research)

## What would change our minds?

The investigation ends with five questions. Each has an answer of sorts, and each needs evidence that the present comparisons cannot supply.

**1. Why do signs facing each other across a space predict order?** Their pairings recur even when whole spellings are unfamiliar. A direct transition rule and a shared local condition can produce almost the same score. A useful distinction would predict where the usual preference reverses.

**2. Why does immediate pairing weaken at a line break?** A physical break marks a change in the local behaviour of the writing. A passage known on other grounds to continue across it would help separate the effects of layout from the organisation of the source.

**3. Why does final `m` concentrate at line ends?** A closing convention fits more of the evidence than steadily increasing pressure for space. A reliably identified long and short form in otherwise comparable contexts would make the abbreviation account more specific.

**4. What survives across lines?** Familiar spellings recur nearby and partner leaves share forms. Predicting a change in that repertoire on pages excluded from the discovery process would tell us how far the regularity travels.

**5. What connects the writing to a documented practice?** A visual parallel can suggest where to look. The decisive advance would be a correspondence that predicts something new in the writing, with the competing readings stated before inspection.

### The limit of this investigation

Imagine taking the page away and leaving an exact transcription in a single column. We would retain much of the evidence that lets us choose between two orders. We would lose the height available above a crossbar, the root in the middle of a run, the star that stands alone and the fact that two leaves were once the same piece of parchment.

**We can now say something specific about what such a copy would lose. We still cannot say what a historical reader would have understood.** That is where the evidence leaves us.

[Five questions in the decision record](../../00_AI_NAVIGATION/SENIOR_DECISIONS/README.md) · [Current assessment](../../SCIENTIFIC_REASSESSMENT/CURRENT_SYNTHESIS/README.md)

## A guide to the evidence

This synthesis closes the 2026 investigation at the pause recorded on 27 December. It draws on the approved v9.3 corpus and subsequent reports through PR 39, consolidated in [PR 40](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#earlier-pull-requests). It adds no experiment and changes no study verdict. The later exploratory results retain that status.

### Where to start

- **For the physical page**, read [the December reassessment](../../SCIENTIFIC_REASSESSMENT/2026-12-14_v8.8.50/README.md) and the [v9.0 synthesis](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.0.md). These introduce interrupted lines, changing gaps, annotated photographs and alternatives to the proposed readings.
- **For repeated passages**, follow [v9.1](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.1.md), [v9.2](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.2.md) and [v9.3](../../01_CANONICAL_CORPUS/CURRENT/Scientific_Synthesis_v9.3.md) in order. The changes in search rules are part of the result.
- **For the central numerical comparisons**, see [the exchange study](../../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/README.md), [the pairing study](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/README.md), [the joint benchmark](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/RESULTS_README.md) and [the restart comparison](../../EXPLORATORY/2026-12-26/README.md).
- **For the last investigations**, see [the folded-sheet study](../../EXPLORATORY/2026-12-26_SHEET_COMPOSITION/README.md), [nesting depth](../../EXPLORATORY/2026-12-27_SHEET_AND_DEPTH/Overview.md), [individual signs](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/README.md) and [prediction on withheld sheets](../../EXPLORATORY/2026-12-27_SIGN_PAIRS_AND_PREVIOUS_WORD/priorword/README.md).

### Reproduction and credit

This was a review of the archived evidence. We did not rerun the experiments for this synthesis. Some original inputs remain outside GitHub. In Study 2, seven of 175 included files differed from an earlier manifest. All 20 scripts in the governing version 4.1 directory verified. Consult the [verification note](../../WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/STATUS_NOTE_2026-12-25.md) before attempting a replay.

Please cite the study and revision you use. We welcome corrections, failed replications and competing interpretations. The manuscript images come from the Beinecke Rare Book and Manuscript Library, Yale University. Source authors retain their own rights.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Source locations](../../00_AI_NAVIGATION/SOURCE_LOCATIONS.md) · [Acknowledgements](../../README.md#acknowledgements) · [Licence](../../LICENSE.md) · [Citation](../../CITATION.cff)
