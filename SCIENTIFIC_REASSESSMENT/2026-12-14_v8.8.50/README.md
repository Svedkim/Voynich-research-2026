# How the Voynich page works

**Independent integrated scientific reassessment** · Voynich v8.8.50 · 14 December 2026 · For author review

[Read the PDF](Voynich_Integrated_Reassessment_v8.8.50.pdf) · [Scientific basis](../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-3dcb69d20b) · [Jump to the three recommendations](#17-does-a-change-survive-the-opening-line) · [Independent criticism](#20-where-we-disagree)

> My best reconstruction is an illustrated compilation made in short, locally coherent stretches. A writer could finish a run of writing at the edge of a plant and carry the passage on across it. A reader could plausibly find a place by its picture or margin. We have much better evidence for the first operation than for what the reader could recover there.

The major outlines generally preceded the main writing. Paint usually came later. We cannot date every local mark or assume the writer saw today’s colors. I picture someone working around a prepared outline, drawing on a familiar stock of forms and giving particular attention to how a run finishes. Some stretches occupy a field on their own. Others continue across conspicuous divisions. The writer could be composing, copying or varying an exemplar. The physical work is easier to reconstruct than the source of the material.

### Three judgments with different levels of confidence

**Strong.** Where a group is written carries information about its form, even within a line. Which groups are available locally also matters. A model confined to global spelling frequencies would miss both.

**Tentative.** For use, I would first imagine someone familiar with the book finding a section, attending to a short entry and returning to it. The recurring fields and local landmarks make this economical. Dense running text and continuity across entries argue against treating every field as a self-contained card. The producer could have been the only person who needed those landmarks.

**Open.** Within this evidence, no reading has recovered a specific ingredient, operation, name or sentence in a way that predicts a second independent case. I would give no historical family first place on the present comparisons. Even a copyist who understood nothing could transmit meaningful writing. A maker of a convincing technical-looking book could also reproduce its divisions.

### My first move

I would take the two most conspicuous lines out of the paragraph comparison. Do the ordinary lines on either side still draw on different stocks of forms? I would then ask which spaces beyond plants go unused and whether the original marks help someone find a row again. My priorities are set out in sections 17–19.

*Evidence base • [Live orientation](../../00_AI_NAVIGATION/START_HERE.json) · [Production sequence](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L3053) · [Physical interruptions](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/boundaries.md) · [Locality](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/scale.md) · [Entry starts](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/bridges.md) · [Interpretive history](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/history.md)*

**Reading map**

[A page in detail](#02-what-a-perfectly-copied-string-could-lose) · [Writing around pictures](#03-an-ending-in-the-middle-of-a-line) · [Local changes](#05-the-exceptional-first-line) · [Signs](#07-strong-constraints-uncertain-units) · [Diagrams](#09-an-address-can-be-easier-to-find-than-to-read) · [Predictors](#11-what-the-machines-have-learned) · [Historical explanations](#13-what-would-have-to-survive-copying) · [The plateau](#15-why-a-good-prediction-can-miss-the-rule) · [Unresolved routes](#21-where-the-other-questions-stand) · [Sources](#22-where-the-evidence-comes-from)

---

## 02 What a perfectly copied string could lose

> Give a copyist every sign, gap, paragraph division and even the correct reading order. Ask for a plain column without drawings or marginal marks. On f116r we can say exactly which distinctions the page would cease to show.

| Region on f116r | Lines | Groups | Visible organization |
|---|---|---|---|
| Ten starred entries | 1–30 | 319 | Six stars coincide with paragraph starts. Four occur alone. |
| First unstarred paragraph | 31–45 | 155 | Eight distinct pairs shared with the register in 140 pair positions. |
| Second unstarred paragraph | 46–50 | 45 | No shared pair in 40 positions. |

The editorial paragraph starting on line 18 spans **four** visible entries. The marks at 21, 24 and 27 supply distinctions the paragraph record omits. Equalize just the star centres instead, and all three places remain marked. Placement and variation answer different questions. Someone familiar with the writing might reconstruct the divisions even in the plain copy.

### Follow the writing past the last star

Seven entries contribute to matches on seven later lines. Line 35 begins `shedy qokeey qokain qokeey lchey`. Its first pair also appears in entry 9, its second and fourth pairs in entry 3. No exact three-group sequence connects the register to either later paragraph. These are within-line strings. Their order on the page gives no copying direction.

The spread of matches tied for first on the corrected distribution score among 732 windows, many overlapping. Yet on f111v.49, one line also combines fragments from three entries while stars continue. A single-group comparison changes the picture again. The two lower paragraphs share 46/107 and 18/42 distinct forms respectively with the upper register, both about 43%.

The strongest outside phrase match, selected after inspection, changes from f103v, on the same physical sheet, to f111v. Shifting the first lower window by a line retains all eight pairs. The layout changes precisely at 31 in the recorded division. Neither the repertoire nor the three eligible transitions in the section locate a comparable source switch. Only this discovery case showed carryover in the saved short excerpts.

*f116r • [Passages and exact positions](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/bridges.md) · [Ranks and f111v](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/benchmarks.md) · [Fixed windows](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/profile.md) · [Three transitions](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/transitions.md) · [Analogue limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/rrt.md)*

---

## 03 An ending in the middle of a line

> Some of the best evidence for a convention at the end of a run comes from places where the writing continues on the same row.

A model learned what ordinary line endings look like. Before a drawing it often gave a higher score to the group next to the break than to a control at the same position on a comparable uninterrupted line. At least two groups had to follow the break. Separate models scored ordinary and paragraph openings after it.

| Position and score | Targets / sheets | Superiority | 95% interval |
|---|---|---|---|
| Before first · ending | 316 / 33 | 0.743 | 0.687–0.795 |
| Before later · ending | 56 / 16 | 0.793 | 0.650–0.906 |
| After first · ordinary opening | 178 / 26 | 0.634 | 0.573–0.697 |
| After later · ordinary opening | 35 / 11 | 0.480 | 0.319–0.616 |
| After first · paragraph opening | 306 / 33 | 0.408 | 0.367–0.448 |

ZL is the primary transcription. Superiority averages wins, with half credit for ties, giving equal weight to each folded sheet (bifolio). Evenly matched forms would score 0.50. First and later count qualifying interruptions within a line. The samples overlap. The two ending results survived all six representation checks. First ordinary opening fell to 0.498 when ambiguous ZL lines were excluded. The later estimate admits a substantial effect. On 25 shared lines, later openings ranked 10.58 points lower against their own controls, a descriptive difference with unresolved uncertainty. Paragraph opening missed both formal directions.

### A revealing exception on f87v

On line 15 a narrow root passes between groups. On line 16 it intrudes into the space of `olcthr`. The transcription comments on this, yet the processed record counts two drawing breaks on 15 and none on 16. The split notation presupposes a space. Starting with it selects encounters already resolved a particular way.

This is why I trust an ending-like surface profile among selected interruptions more than a universal rule about what plants did to the writing. A pooled resemblance score even changes its closest post-break class from openings to interiors when rare forms are kept separate.

*Comparisons • [BND designs](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/boundaries.md) · [Phase B](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/phase_b.md) · [Same-line overlap](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/overlap.md) · [Pooled distances](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/r111.md) · [NOV26-R004, Yale 1043429](https://www.dropbox.com/scl/fi/ggrbngfimmn70tza8acjk) · [r320](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5982)*

---

## 04 What came first, the form or the break?

> Suppose a writer reaches the edge of a field with room for one short group. The writer might shorten what comes next, choose something that fits, or have stopped here because a suitable ending was already present. All three can leave a distinctive last group.

### The last two positions behave differently

The line-ending scorer drew on 2,488 ordinary lines. In 2,299 eligible lines the score rose by 0.050 from group two to the fourth from last. Against comparable positions in longer lines, the penultimate difference was only +0.003 (1,401 targets) and the final difference +0.306 (783). The comparisons have different baselines. Joining those numbers into a smooth curve would invent a trajectory. The original outcome remains mixed.

Scoring a form given a known endpoint and forecasting the endpoint from what came before are separate tasks. Accumulated character count supplies a progress cue. Space available to the pen is another quantity. In the extent study of 233 finals and 103 obstacle targets, score changes per standard deviation of prior length (0.023 and 0.013) were close enough to satisfy the difference criterion. Both intervals included zero. A shared positive response was never established.

### Even similar endings might be made differently

In ordinary non-paragraph finals, fixing eleven of twelve formal slots still left information in the variable slot. Held-out log-likelihood gain was 0.0528 over 89 matched sets on 16 sheets. The related pre-drawing test had negative discovery gain (−0.0046, 43 sets on 11 sheets). Replication stayed closed. The broader drawing comparison on the preceding section lets whole forms change and uses different matches. Together they provide no direct test of a difference between sites.

A writer could select a different mix of familiar forms around a plant while varying a detail within families at line ends. That would reconcile both observations. Selection of a complete form can look exactly like modification of its relative.

*Mechanism • [LC1](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-04_Threshold_Misses/lc1.md) · [LC2](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L2683) · [Extent](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-04_Threshold_Misses/mechanisms.md) · [Family study H3/H5](https://www.dropbox.com/scl/fi/v5csqjlksdjqxd4xo2pxm) · [r86](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1702) · [r87](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1716) · [r88](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1730) · [Whole-form transfer](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/boundaries.md) · [Finality and identity](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L2357)*

---

## 05 The exceptional first line

> Imagine inserting a conspicuously different heading into a passage that otherwise continues unchanged. Similarity would drop on both sides of the heading. This produces one of the manuscript’s most interesting statistical patterns with no change of subject at all.

In the paragraph study, two groups were relatives if one character insertion, deletion or substitution turned one into the other. Exact matches were separate. The table gives the fraction of cross-line group pairs related in this way under the study’s sampling rule.

| Relationship | Cases | Pair density |
|---|---|---|
| Old last line to new first | 411 | 2.05% |
| New first line to new second | Same 411 | 2.25% |
| Internal adjacency baseline | 2,186 | 3.01% |

Both drops were reliable. The difference between the drops was poorly determined. In the distinct renewal test, which source better covered new spellings on line two through one-edit relatives? The first line’s advantage over the preceding paragraph’s last was **−0.86 percentage points** (95% interval −1.99 to +0.25). The stipulated positive renewal failed. A heading is an analogy. The study never identified one.

### Nearby on either side

The preceding line beat similar-length older lines by 3.68 points on target coverage across 3,254 targets. But around 1,096 eligible targets, the matched advantage of near over far was positive **both** looking back and looking ahead. Past minus future was −0.45 points (−2.14 to +1.22), below the required +2.00. The exploratory lead depended on the relation and controls chosen.

This weighs against the specified directional one-character update. It leaves common subject matter, practice effects, descent from another text and more involved reuse possible. Symmetry by itself can even arise in copying. If B is copied from A, a symmetric resemblance score links A to B equally well.

*Local evidence • [GM1 and MU1 definitions](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/mu_gm.md) · [Step 4C / NOV26-R117–118](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/november.md) · [Stage 8 controls](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/stage8.md) · [r138](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L2551) · [r139](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L2570)*

---

## 06 Where a form belongs

> Short passages can give away their physical neighborhood. A label can give away its role. In neither case have we identified the thing that stays the same when the writing moves.

### What carries the neighborhood?

Length and format alone give real clues. Against that control, raw text added 0.0137 in mean reciprocal rank in Stage 7B, short of 0.030. Its numerical adjacency lead never qualified for a carrier decision. Once candidate sizes were balanced in 7C, exact inventories picked the correct folded sheet over a matched rival about 66% of the time in two transcriptions. The residual adjacency score gave 23–25%, with no advantage over shuffling. Transfer to the opposite leaf missed its required magnitude.

In a related local recognition task, 379 cases on 28 sheets scored 65.6–66.9% across four ways of treating boundaries and transcription. Excluding entire ambiguous lines left zero and nine cases. Neither comparison could run. On the same-paragraph test, exact inventory scored 57.903% (53.23–62.81%) over 178 queries in ZL and 61.19% in RF. The primary ZL result favors the true paragraph while missing the 58% threshold. Distance remains entangled. No single radius of influence follows.

### A label can occupy both edges at once

N3 distinguished labels from same-page, same-length prose in 252 sets. Normalized log-loss skill was 0.480 over eight sheets, positive on all eight in the primary analysis. The prose excluded its first two and last two positions. This sharpens the contrast with interiors while leaving the isolated label’s exposure to **both** edges unmatched. Sensitivity to omitted sheets also matters.

On f80r, label skill averaged +0.592 over ten sets. Yet only one of ten isolated label types recurred in lines 11–27, tied fifth of eleven windows in the corrected exploratory comparison. Recognizing the shape appropriate to an inscription need not help identify a name. This selected contrast reuses one page. The corrected windows had already been inspected.

*Place • [7A–B](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/stage7ab.md) · [7C–D](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/stage7cd.md) · [N1](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness/n1.md) · [OPEN03](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-04_Threshold_Misses/locality.md) · [N3 rules](https://www.dropbox.com/scl/fi/98aj4yujqv8fftk2zco03) · [N3 results](https://www.dropbox.com/scl/fi/1ivohtxnviqepefl1yuxc) · [Page table](https://www.dropbox.com/scl/fi/72t8batwhuz4ieupks4t3) · [r189](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L3609) · [RRT1](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-08_f116r_Transition/rrt.md)*

---

## 07 Strong constraints, uncertain units

> Written forms have a striking internal order. The fit is strongest for what occurs often. Any proposed account of the writing also has to explain the long tail of uncommon forms.

A rule assigning elements to twelve ordered slots accepts 24,734 of 32,052 occurrences (77.2%) against 19.6% after internal shuffling. It covers only 2,971 of 8,046 distinct spellings (36.9%). Even among accepted occurrences, 8,173 have more than one parse. Almost all recurrent uniquely parsed types have a neighbor differing in one slot (817/819). A one-slot relative in this set is so common that it provides little evidence for a historical relationship.

### Where does one piece end?

After `daii`, the next character is `n` in 304/330 cases. After `kaii`, it is `n` in 223/240. Yet the study’s intact-versus-split preferences point opposite ways and a shared context model beats both intact models. Predictable completion gives no unique cutting rule.

After recorded spaces were stripped, learned pieces crossed 388/1,812 uncertain gaps and 527/20,100 certain ones. The 18.79-point difference survived the original criterion. Measured ink gaps were also smaller on average at 21 uncertain than at 265 certain sites in one limited check. Editors could have used spacing itself. Most uncertain gaps still went uncrossed. The other two unit tests failed.

Take f79v.8 and f81r.12. ZL has `tedyol.sheedy.qokeey` and `tedy.ol.sheedy.qokeey`. Photographs show about 7 versus 30 pixels before `ol`. Some finer readings also distinguish signs. This example shares a discovery sheet. No further strict four-versus-five grouping witness appeared outside discovery in either search. All 199 matched shuffles also returned zero. This census had little ability to decide between explanations.

### A pen can join what an analyst might separate

In photographic pilot 3-01 observers grouped a ring with its left neighbor at 8/8 sites before low forms but only 5/12 before upright posts. At 12/13 of those left choices the transcription continues past the ring without a break. Contact, visual grouping, useful prediction and a reader’s unit may sit at different scales. Both pilot criteria failed. BGT-1 stopped at calibration.

*Form • [r344](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6366) · [Grouping v1 §§1–4, 6](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/GROUPING_V1/Voynich_Grouping_v1_Review_2026-12-12.md) · [URT-0 rates and physical gaps](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-03_Uncertain_Separators/quant.md) · [Witness 2](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-03_Uncertain_Separators/witnesses.md) · [Search](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-03_Uncertain_Separators/census.md) · [3-01 report](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/RECOVERY_3-01_GRAPHICAL_GROUPING/Report_3-01.pdf) · [Pilot interpretation](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-09_Image_Independence/graphical.md) · [BGT-1](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/BGT1/BGT-1_v0.3_Closeout_2026-12-12.md)*

---

## 08 Similar signs can vary in different ways

> On f115r the same surroundings admit four different tall signs. It is tempting to call them four versions of one word. The position predicts a feature. It does not identify a word.

| Recorded line | Place in the paragraph | Selected spellings |
|---|---|---|
| f115r.19 | Opening | `qofchedy` and twice `qotchedy` |
| f115r.20 | Later | `qokchedy` |
| f115r.29 | Opening, another paragraph | `qopchedy` |
| f115r.31 | Later | `qotchedy` |

In matched written frames within paragraphs, even excluding the first group, the odds of a one-legged tall sign were 6.48 times as high on opening lines. Nineteen of 21 pairs favored this direction. That result depends mainly on the p/t contrast. The loop-count association is smaller and 416/435 observations concern k/t. On the f57v wheel the recorded f/f/p/p contrast changes loops while preserving leg count. The strong paragraph result supplies no rule for that wheel.

The one-legged forms in photographs of those same cases are taller and reach farther left. Perhaps plentiful room permits them. Neither reading provided a close-clearance match accepted by the other. On f9r a two-legged `cthy` occurs with at least four body heights available. Ample space alone cannot require the one-legged form.

### How much is lost in transcription?

Stage 5A found a high-confidence match with at least one transcription at 74/84 clear supplied sites. One conversion (GC to STA1R) lost detail in five intervals, all controls or disputed cases. None of those 84 clear sites changed in that step. Across readings, prefix and suffix rankings can correlate above 0.98 while only 1,842/3,986 lines agree exactly. On a selected echo comparison both alternate readings still retained 70/76 line classifications. Recovering 5,670 line boxes directly and 99 after fitting reproduces an export. It supplies no independent test of which ink belongs to which group. A real loss becomes an explanation of the plateau only if restoring it changes a discriminating result.

*Details • [Frame report](https://www.dropbox.com/scl/fi/ghp5iuu4rd2kd7uncbmhy) · [Clearance](https://www.dropbox.com/scl/fi/22uh4oitnypq8ycmg604y) · [Variable Positions pp. 2–5](https://www.dropbox.com/scl/fi/oln4kd4vz7udcl7dmwh2t) · [r394](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L7384) · [r395](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L7403) · [r398](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L7468) · [Stage 5A](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/STAGE5A_TRANSCRIPTION_AUDIT/Voynich_Stage5A_Result_Review_2026-12-12.md) · [r342](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6333) · [Echo transfer](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-02_L06-XTR1/README.md) · [Coordinates](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-09_Image_Independence/coordinates.md)*

---

## 09 An address can be easier to find than to read

> There is substantial investment in where material goes. Sometimes geometry predicts how much will be written in a place better than it predicts which forms will appear there.

**A matched plan.** On f68r3 and f68v3 a mirrored design has alternating long and short paths averaging 7 and 4.25 groups. Eight matched path pairs share no exact group. On f69r all 44 rim positions alternate in pigment, yet parity fails to specify the 22 text lanes, 12 shafts and ten others. On f69v, 14 dark and 14 pale places alternate exactly without the tested seven-step or opposite-position textual relations.

**A nearly filled template.** Ten surviving zodiac signs have 299 labels for 300 reconstructed places. On the f73 pair, all 58 scorable figure–star pairs share handedness. Respecting that still leaves 320 possible mappings under the recorded orientation. Someone consulting the chart might need only the right neighborhood. A modern solver optimizing a match can exploit hundreds of alignments unavailable to a reader who must already know where to begin.

**A visual match with no demonstrated name.** Independent reviewers could often find the nominated visual counterpart of a plant component. Yet its associated text yielded no exact label hits on 20 eligible target comparisons against two hits among 60 alternatives. Eighteen sets had no hit anywhere. Resembling parts may belong to different wholes. Even two genuine names need not recur in this exact spelling. These hits give no reliable way to identify a depicted object.

**Finding a place and predicting its content can come apart.** On f76r, neighboring marks let observers locate a concealed place, yet the predicted figure-eight failed. The first eligible prose reveal on f15v.12 also missed. Locating the blank can be a genuine success even when what fills it remains unpredictable.

A similar limitation applies to copying order. The arched material on f83r allows competing traversals. An apparent lexical neighbor in a linear file can depend on an editor’s path. The plain copy imagined earlier would discard even a securely known relation such as “writing in this lane” unless it explicitly encoded the layout.

*Diagrams • [r99](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1904) · [r100](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1918) · [r103](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1963) · [r211](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4072) · [r214](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4123) · [r220](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4218) · [r223](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4271) · [r94](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1826) · [r202](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L3903) · [r203](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L3921) · [r205](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L3958) · [r208](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4013) · [CV-07](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Candidate_Scientific_View.json#L126) · [r325](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6056)*

---

## 10 A regular sequence with no assigned value

> On f115r, two consecutive dotted centres make a whole side fail the original ten-in-a-row rule. The same side contains eleven changes in twelve adjacent pairs. Both descriptions are true.

The second survey recorded 141 changes among 142 adjacent pairs on individual page sides and five changes at the ten joins between sides in present order. The prediction preceded that part of the survey. Ten sides qualified there. Across both parts 235 of 322 markers lay in qualifying runs on 17 sides. The proposed six–seven–eight point progression failed. All six physical sheets in the second part already appeared in discovery.

### Three jobs for an observer

| Task | Agreement or usable cases | What survives |
|---|---|---|
| Align star with entry | 310/322 | Alignment passed. |
| Classify centre in five states | 230/322 | Below the required 95%. |
| Recover unique usable text mapping | 12/48 | Calibration stopped. |

The third task used a separate calibration enriched for difficulty. Identifying all 322 crops did not recover exact addresses. The 274 reserved cases stayed sealed. Independent verification of alternation never passed the annotation stage. The earlier order record remains evidence about what the survey saw. A maker alternating for visual contrast, to keep count or to express a binary distinction could leave this same record.

### Another margin, another problem

On f49v the 26 clearer marks track 26 prose lines, including the largest prose gap at 13–14. The largest marginal advance is at 1–2. Counting a faint curve improves the apparent spacing of the repeated centres from 3/11/18 to 3/11/19 while interrupting the second repeated sequence and introducing a 27th mark. Only the 26-mark alignment was tested for paragraph role. It showed no reliable selection. On f76r the completed comparison of nine marked and twenty other rows turns on a disputed final placement for the width contrast. No common marginal system follows.

*Margins • [Ordered labels](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/order.md) · [Prediction](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/survey.md) · [Reliability](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/reliability.md) · [Mapping](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/linkage.md) · [f49v](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/f49v.md) · [f76r](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/2-01_MRT-1_f76r/README.md) · [Crop and text crosswalk](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L10072)*

---

## 11 What the machines have learned

> So far the machines give us the best evidence about how a familiar-looking stretch of writing is likely to continue. Their successes are most interesting where they break apart.

**Predicting the rest of a spelling.** On 15 held-out sheets a model adapting to local spelling improved by 0.01414 bits per character over a strong context model. The uncertainty envelope 0.00713–0.02225 includes the 0.020 practical target. Most gain concerned which letter comes next inside a group. Separating adaptation at starts from adaptation inside groups retained 96.1% of the observed gain. The predictor can change its mind about which training pages resemble a passage even if the historical writer changed nothing.

**Continuing versus choosing.** On sheet T-1 the predictor gained 78.51 bits in total for favoring continuation where a letter did follow, yet lost 60.33 on which letter it was, given continuation. The combined score on these letters improved. A correct prediction that the group goes on can conceal worse knowledge of its spelling. This comparison concerns spaces within lines.

**Looking further back.** The official small neural model with earlier lines available did worse overall than the within-line model (1.8383 versus 1.8000 bits). Two implementations even disagree on the direction for the same 708 early character positions in biological material. This is evidence about two ways of using context. It gives no warrant for declaring lines independent.

**One of the most informative null results.** On 2,630 matched masks, the real opening pair of a sliding six-group window beat a substitute by 0.01734 bits per hidden group. Yet the real opening versus simply omitting it scored −0.00115 bits, with a 95% interval from −0.01079 to +0.00987. The apparent success came from the cost of the misleading substitute. A proposed reader’s key needs the omission comparison too.

A held-out sheet can be new to one model and familiar to the wider project. The same physical sheets recur in these analyses. Two algorithms, a second transliteration and a second reading of the scores can expose fragility. They do not add new pieces of parchment.

*Prediction • [Withheld sheets](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-10_Predictive_Generalization/prediction.md) · [Loss decomposition](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-10_Predictive_Generalization/loss.md) · [Profile changes](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-10_Predictive_Generalization/profiles.md) · [Neural comparison](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-10_Predictive_Generalization/neural.md) · [Distant openings](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-10_Predictive_Generalization/masked.md) · [r358](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6674)*

---

## 12 Which failures actually matter?

> Producing many different forms while getting their local reuse right is a harder constraint than avoiding very long exact repeats. The difference changes what we should ask of a proposed writer.

| Groups in a sequence | Within-line windows | Distinct sequences recurring |
|---|---|---|
| Two | 28,066 | 1,720 |
| Three | 24,085 | 95 |
| Four | 20,161 | 1 |
| Five | 16,383 | 0 |

Nine of eleven generators reproduced the five-group zero in every saved draw. Even simple random draws from bags of tokens did so. A prohibition on exact quotation is unnecessary to explain this zero. Shorter recurrence and the placement of repeats still need explaining.

There is a real numerical deficit at line turns. The last group equals the next opening at 6/3,240 strictly adjacent joins against 249/28,066 ordinary within-line pairs. A different retrospective local-opening comparison expected 7.65 repeats and found six at 3,229 eligible joins. Restricting what tends to finish and what tends to begin can itself depress repeats. Looking anywhere in the preceding line measures another event entirely.

### The harder failure

All eleven implementations received the line lengths, paragraph divisions and other layout information. None matched the eight target families together. Every one failed on the diversity of the vocabulary, on local and paragraph behavior or on both. Seven failed both. A writer who repeatedly borrows a little from the surroundings must explain how the stock stays diverse. One who invents freely must explain why local relatives cluster and position still matters.

These failures constrain specific procedures. A skilled imitator could use long-term memory or copy a model the simulations never saw. A meaningful abbreviation scheme owes us a demonstration of the same joint fit. The earlier preference for a meaningful hybrid was withdrawn. This review finds no reason to restore it by elimination.

*Generation • [Step 4D](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/tournament.md) · [Phrase counts](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/phrases.md) · [Boundary opportunity](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-04_Threshold_Misses/repetition.md) · [r340](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6291) · [Model limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/mechanisms.md) · [Preference history](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/history.md) · [Untested variants](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5433)*

---

## 13 What would have to survive copying?

> A scribe’s task, an author’s subject, a reader’s knowledge and the way signs encode information are different questions. A cipher can conceal abbreviated language. A table can contain ordinary names. A copyist can transmit either one.

### Meaningful connected language

Local vocabulary, repeated short phrases, differing registers and dense passages fit connected discourse. The pressure comes from the strong order within forms and the response to where writing finishes. On the selected comparison, within-group conditional uncertainty was 2.14 bits per unit against 2.80–3.14 for seven reference means. Merely renaming each symbol preserves this quantity on fixed units and cuts. The chosen composite signs, other alphabets and limited texts preclude a general language exclusion.

A stronger language account should predict recurring grammatical contrasts in previously unseen spellings beyond page and position. In one frequent-type transfer study the following neighbor helped classify unseen forms in English (+0.133 bits) and gave effectively zero in Voynich. A grammar expressed at another scale could evade that test.

### Formulaic or abbreviated language

A trained writer could preserve a few particulars and leave conventional wording to a trained reader, as in a notarial minute. Abbreviation near a boundary could reconcile local continuity with a change in rendering. But no one has independently fixed the underlying item on both sides of such a change. A persuasive case would recover the same particular through a change of role and distinguish it from a close alternative. Free expansion into plausible sentences has almost no cost to the interpreter.

### Cipher or rule-based transformation

A restricted set of legal code groups could explain orderly forms, while an advancing table can vary what repeats. Could someone start halfway down a page or would they have to reconstruct the preceding sequence? What happens after an omission? Why do code groups respond to fields? A local substitution needs less machinery but faces the fixed-unit problem. A particular key should risk a wrong prediction about the next affected group after a break or error. No such key has been established.

*Rivals • [Entropy and historical limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/history.md) · [r351](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6513) · [Transfer](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6972) · [Equivalence](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4176) · [VHP-1 pp. 2–5](https://www.dropbox.com/scl/fi/ov0pkpz6x1i90c45hogfy) · [Polygraphia](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1761) · [r91](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L1775)*

---

## 14 What would a user have to know?

### Specialized notation

A predetermined place can supply part of a value. The rings, fields and strong positional grammar make that plausible. But adjacent positions can be ambiguous, and extended prose would need conventions a user could actually follow. An operational proposal should predict the result of moving one sign while holding the rest fixed. Known musical ciphers make this a real historical possibility. In Sloane MS 351, family and place together recover 47/47 signs by the supplied key. Each alone recovers at most 24 or 25 in the worked comparison. A six-sheet Voynich pilot found no reproducible staff-like levels.

### Mnemonic cues or procedures

A trained user might need only to recall which material or step comes next. This tolerates variable wording and makes local entry marks useful. It must explain the investment in long stretches of detailed writing when a small reminder might suffice. What does the ink add to picture and prior knowledge? A particular instruction should be recoverable, or an independently expected error should follow from substituting a plausible wrong cue. We lack that target.

### Mixed systems

A mixture could explain why a drawing, short inscription and nearby passage behave differently. To earn a preference it must state in advance which channel supplies which distinction, how they meet, and which independently checkable answer fails when one is removed. Without that constraint, one can simply reassign each exception to a different system.

### Structured production without readable content

A practiced producer can vary locally available forms, end runs recognizably and make a page look usable. This explains why elaborate organization can coexist with no demonstrated reading. It still needs a sustainable task, enough innovation without runaway repetition and coordination across sections. A specific version relying on the immediately preceding output predicts propagation of its accidental innovations beyond common context. The matched edit test gives it little help. Other production routines need no such dependency. Failure to find a reader gives this family no positive evidence.

*Rivals • [Sloane and Oxford](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L7297) · [Height pilot](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L7228) · [Procedural limits](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5068) · [r271](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5135) · [External analogue](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5546) · [Adaptations](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5433) · [Directional limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/mu_gm.md)*

---

## 15 Why a good prediction can miss the rule

> In a comparison where historians already knew the answer, two analysts each predicted 352 of 368 familiar-family endings. Both missed a finer dependency on the following antiphon. Even the packet contained clues. A high hit rate can leave the user’s most important information outside the model.

The opposite problem occurred when a chant criterion admitted 17 of 43 gating controls. The study stopped before Voynich scoring. Sensitivity without specificity and specificity without sensitivity leave us stuck for different reasons.

### Outside groups meet the same problem

**A real local dependency can travel poorly.** Pippett reports gains of 0.203 and 0.182 bits per initial in two transcriptions, turning negative when both forms were unseen. Bouchard finds a strong effect of a preceding ending on whether q appears, yet the same preceding `qokeey` on f76r.16 and .19 precedes both `okeey` and `qokeey`. At high confidence 2,737/2,908 artificial masks were right. Only 50/99 real uncertainties agreed with another transcription, itself fallible. Selected difficult signs are a different population.

**A calibrated failure can be valuable.** Bystroushaak reports 85–98% recovery in small planted Latin syllable catalogues, with no passes in 20 tested manuscript settings. But 23–55% of words were outside those catalogues. This weighs on the covered proposals. Conversely a generator in the same project reportedly meets 19–21 of 21 tuned criteria yet gets about 2% against 15% for an untuned final `-am` comparison. Supplying line lengths and refreshing preferences builds part of the behavior in.

**A better kind of exclusion.** Bouchard’s literal comparison with the Lapidario required one recurring standalone term at five Cancer positions. Even a permissive union of readings allowed at most four, including two free places. No rotation fixes that shortage. The argument concerns that particular roster and way of writing it. Its strength comes from stating what the source would force before choosing an alignment.

These are the investigators’ reported results. They address different tasks on overlapping materials. The revision-named Bystroushaak archive is now present in Dropbox (1,482,481,530 bytes). The claims here use the preserved source snapshot. ZIP completeness and checksum remain unverified.

*Calibration • [r229](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4398) · [r230](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4414) · [r232](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4444) · [r305](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5706) · [Pippett](https://github.com/johnpippett/voynich/blob/b6e1d9100100d0d52b29819e7e1d3c7d769e84c6/reports/BOUNDARY_PREDICTION.md) · [Bouchard §§2, 4–5](https://github.com/alxbouchard/voynich-research/blob/5509e719d0383b5112650db3a9451c01a992d0f6/research/2026-12-12-initiales-masquees/RAPPORT.md) · [Lapidario](https://github.com/alxbouchard/voynich-research/blob/5509e719d0383b5112650db3a9451c01a992d0f6/research/2026-12-12-unites-de-lecture/images/lapidaire/RAPPORT.md) · [I446–448](https://github.com/Svedkim/Voynich-research-2026/blob/main/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/SOURCE_SNAPSHOT/ZMENY.md#L9) · [FAKTA](https://github.com/Svedkim/Voynich-research-2026/blob/main/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/SOURCE_SNAPSHOT/docs/FAKTA.md#L97) · [gen_d](../../06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/SOURCE_SNAPSHOT/scripts/archive/gen_d.py) · [External register](../../06_EXTERNAL_LITERATURE/EXTERNAL_RESEARCH_REGISTER.md)*

---

## 16 Where the difficulty really lies

> My diagnosis is that we have repeatedly asked which observations go together when we need to know which distinctions a person had to preserve. The missing evidence is often a second way to know the right answer.

**First, several histories have the same observable consequences.** Suppose two spellings occur in a fixed frame at different positions. One item may change appearance with position. Two whole items may instead be chosen at different positions. With no independent item identity, even perfect counts allow both accounts. This is the strongest obstacle. A second transcript of the same ink cannot fix it. A stronger prediction would answer what must change if only the identity changes, and what should survive a change of place.

**Second, the controls often permit shortcuts.** Hand, section, illustrations and local vocabulary move together. Broad Currier A/B differences survive in interiors, so the entire distinction cannot be put down to special edges. Yet even a seemingly semantic task can become trivial for length. In one masked-line ranking, length alone scored 0.974 mean reciprocal rank, versus 0.329 for paragraph context. And at drawings a space supplied by the editor can decide which events are studied.

**Third, measurements may collapse a decisive distinction.** Plain text loses orientation and some entry divisions. A different cut can destroy an apparent name match. For example, f99v.31 and the final group of .34 share `doldam` in ZL while Takahashi divides the latter `dol.dam`. Better images might resolve some such cases. They cannot by themselves tell whether that recurring form names anything. Neither a transcription bottleneck nor an underlying absence of content has been shown.

### What could break the tie?

A corresponding passage with an independently identified particular, a correction whose earlier and later values can both be fixed, or a historically linked instruction for using the book would change what can be inferred. The documented Kircher encounter and partial imitation leave original use remote. Until such an anchor appears, we can still separate physical and organizational predictions cheaply.

*Diagnosis • [r378](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L7064) · [r28](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L624) · [6E-H2](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-11_Generator_Failures/mechanisms.md) · [Grammar of Writing It Down, pp. 2, 5](https://github.com/Svedkim/Voynich-research-2026/blob/main/01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.50.json#L823375) · [Image limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-09_Image_Independence/matrix.md) · [Historical reception](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6113)*

---

## 17 Does a change survive the opening line?

**Priority 1 / Local writing**

> First choice of both Joint Leads. We want to know whether a paragraph draws on a distinct stock of forms or whether a few unusual rows make it look that way. This can begin from saved line records.

### A comparison at a fixed distance

Take consecutive, unbroken prose rows on one page. Call the old paragraph’s last row n. Leave that row and the new first row out of every score. Compare only groups away from line edges.

| Compare | Earlier row | Later row | Separation |
|---|---|---|---|
| Across the division | Old n−1 | New 2 | 3 rows |
| Wholly before | Old n−4 | Old n−1 | 3 rows |
| Wholly after | New 2 | New 5 | 3 rows |

Compare rows of similar length. For each pair of rows, count exact spelling matches across them and divide by all possible pairs of interior groups. Average both within-paragraph scores and subtract the crossing score, once per break.

**Feasibility first.** Require both paragraphs to have six or more actual rows. Skipping excluded rows changes the distance. With a control on just one side, differences in vocabulary concentration can even reverse the contrast. Such cases are descriptive only. Require secure divisions independent of the scored spellings. In six-row paragraphs, positions two and five are second and penultimate, just as across the break. Check longer cases against position effects, spacing, intervening text and comparable artificial cuts where available. Use known examples of edge-only and sustained changes to check sensitivity. Estimate uncertainty across sheets. The earlier 411 triples may yield too few such cases.

**What we learn.** Greater sharing within paragraphs after these controls favors a difference reaching into the interiors at this lag. Topic, an extended opening convention and source changes remain possible. A precise small difference limits change in this score, which favors frequent forms and may miss rare ones. A reversal challenges the expectation of greater sharing within paragraphs. Sparse exact repeats, few sheets or inability to separate second-row effects would leave the question open. I would accept that outcome without searching for a more favorable distance.

*Inputs • [Paragraph lengths and controls](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-04_Threshold_Misses/locality.md) · [Existing triples](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-06_Local_Repertoire_and_Copying/mu_gm.md) · [Skipped joins](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6291) · [Local transfer](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L508) · [Calibration](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L578)*

---

## 18 Where could the writing have resumed?

**Priority 2 / Physical space**

> Start from a row approaching an outline. Can the room beyond it help predict whether writing starts again near the far edge? The rows that never resume are essential.

Pilot 3-02 began with 62 occupied spaces. Twenty-three widths survived the checks. Only two disjoint matched pairs qualified, both in one quire. Wider spaces had longer resumed spellings by two and three characters. Other panels exposed all four primary sites. Those measurements cover selected resumptions. They cannot tell us how often usable space went unoccupied.

### A smaller measurement

Select a single kind of outline, such as near-vertical plant stems. Require a secure approaching baseline and evidence that the outline preceded the writing. Register eligibility, approach, passage role and corridor width in local writing heights with all far-side ink hidden. Keep unsplit contacts separate. Use separate isolated views and readers. An independent reader scores a new run starting in a **fixed-width entrance band** just beyond the outline on that baseline, including zeroes. Require room for that band at every site. This avoids handing wider gaps more area in which to find ink. Record later starts separately.

Compare rows with similar approach, place on the page, line spacing and passage role, preferably against the same outline. Does actual width improve prediction on other sheets over both omitting width and assigning a comparable other row’s width? Known filled and empty examples must establish that detection itself works across widths.

**What we learn.** More near-edge starts with greater width would support accommodation, including joint planning or copying a layout. A rule based only on passage role predicts little conditional gain. A precise small effect limits this version of a width rule. A reversal challenges simple room-seeking. Uncertain baselines, chronology, few empty sites or accidental exposure would prevent interpretation. True passage endings can also leave blank spaces. A missing onset says nothing by itself about why writing ceased.

This ranks second because independent geometry could distinguish production accounts, but the necessary independent measurements and usable denominator are missing.

*Inputs • [3-02 study](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/3-02_Physical_Writing_Space/README.md) · [Masking and selection](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-09_Image_Independence/graphical.md) · [Physical edge cases](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5781) · [Unsplit contact](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L5982) · [Pilot limits](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L394)*

---

## 19 Do the marks help you find your place?

**Priority 3 / Use**

> Let someone look at a particular row, look away to do something else, then find that row again. This tests one plausible job for a margin without asking anyone to decipher a sign.

Use permitted page images with visible stars. Identify target rows from the writing before considering marker positions. Include ordinary rows as well as those beside stars. Assign readers randomly to a version of each page. Each person sees only one version of a given page, the **same** version at learning and return. Shift the page on screen at return. Hold the task time fixed and measure correct row retrieval, allowing for variation among people and pages.

| Comparison | What it separates |
|---|---|
| Original versus erased marks | Total practical benefit over omission. |
| Uniform marks in place versus erased | Benefit of indicating locations. |
| Original versus uniform in place | Added benefit of visual variation. |
| Original versus displaced marks | Whether alignment adds to the same number of landmarks. |

Keep count, size and overall darkness comparable where marks remain. Apply matching image edits away from informative areas to detect artifacts. Include a known usable locator and avoid trivially easy or impossible rows. Use no sealed cases. No five-state judgments or exact transcription addresses are required.

**What we learn.** A gain over omission would demonstrate a modern use for the marks. A further gain over uniform marks would implicate their visual differences collectively. It could reflect individual shapes or tails. The design cannot isolate centre alternation. A loss confined to displacement would show a cost of that arrangement alone. A precise null limits this return task. Editing artifacts, poor targeting or weak sensitivity would make the result inconclusive.

The material exists. Clean stimuli and independent participants do not yet exist for this comparison. I rank it third because even a strong effect could help a producer, a reader or a modern observer for different reasons. It cannot establish original intention.

*Inputs • [Marker sequence](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/order.md) · [Class limits](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/reliability.md) · [Alignment](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-07_Marginal_Marks_and_Stars/linkage.md) · [Omission lesson](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-10_Predictive_Generalization/masked.md) · [Linkage](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L427) · [Human use](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L532)*

---

## 20 Where we disagree

> The critical investigator rejects even the claim that consultation by a reader was a minimum intended function. I accept that objection. I would still try to use the book that way first.

The Joint Leads for production and document use independently favored local consultation and then worked out the three recommendations together. The use lead weakly expects at least some conventional content, on historical plausibility. The critic sees a maker tracking work, an opaque copy or a display object as equally capable of supplying the landmarks. A later reader might exploit them accidentally. We retain that disagreement. Neither side has an observed historical reading episode.

**What would change my judgment?** A gloss or correction that predicts the right particular at a second occurrence would increase my confidence in content carried by the writing. Evidence that each section required a continuing calculation from a previous one, with no reliable way to enter locally, would make consultation less attractive. A second copy retaining content while moving line endings could separate the copyist’s contribution from the author’s.

### A sharper objection from the experiment specialist

Why measure occupancy if we could refute a mechanical rule directly? If the whole stretch between two drawings would have fitted in the space left before the first, even its first intact group would have fitted. One secure case would challenge strict packing in that direction at unchanged size. We retain this argument but give it lower priority. The piece between outlines on f34r.9 is measured. Its earlier spare space is unknown. Changing size, clearance, chronology or sequence changes the prediction.

### Dependence changes the verdict

Consider 22 groups each bounded by two drawings. Fourteen beat at least one common control on both opening and ending scores. Yet the separate win totals already forced 36 or 37 joint wins in 68 comparisons. There were 36. Coexistence tells us very little about special coupling. The same discipline applies across the review. Reusing sheets, cropping them differently or recovering a result in November adds no independent replication.

*Challenge • [Collision report](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-01_BND6_Joint_Regime_Recovery/BND6_1-01_report.pdf) · [R27 on f34r.9](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/RECOVERY_3-02_PHYSICAL_WRITING_SPACE/measurements.csv) · [Role and position](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4697) · [Known limits](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L4176) · [Reception](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json#L6113)*

---

## 21 Where the other questions stand

I would spend the first day on the paragraph comparison’s **available contrasts**, before looking at a single similarity score. If comparable interior rows exist in useful numbers, I would want to know whether the manuscript changes its stock of forms where it appears to change passages. If those rows are too scarce, I would move on to the physical opportunities. I would leave further gains in next-character prediction for later.

### How the open routes enter this judgment

| Route | Reason for its place |
|---|---|
| 3-07 · Local transfer | Priority 1 separates interior locality from edge effects. Direction still needs separate evidence. |
| 3-03 and 3-08 · Linkage and use | Priority 3 needs a visible row, no assigned value. Identifying a referent remains open. |
| 3-10 · Known answers | Use controls with known outcomes inside each measurement. A general benchmark would be less decisive. |
| 3-04 · Visual components | Picture-to-text comparisons need reliable attachment and alternatives with real chances of a hit. |
| 3-05 · Corrections | Potentially decisive if both states become legible. The existence of images cannot supply their order. |
| 3-06 · Equivalence | Highest interpretive payoff, presently missing independent evidence that two occurrences stand for one item. |
| 3-09 · Traversal | Geometry permits many maps. A start or seam chosen for its fit cannot arbitrate between them. |
| 3-11 · Historical sources | A securely linked witness could outrank all three. Resemblance to another practice alone cannot. |

The two photographic pilots leave both grouping and physical choice open. Priority 2 changes the observation from a comparison of already occupied spaces to opportunities for resumption. None of the three proposals has begun. Senior stays paused and Junior remains independent.

*Open record • [All nine routes](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json) · [Grouping pilot](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/RECOVERY_3-01_GRAPHICAL_GROUPING/README.md) · [Writing-space pilot](../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/3-02_Physical_Writing_Space/README.md) · [Historical evidence](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L595) · [Interpreting transfer](https://github.com/Svedkim/Voynich-research-2026/blob/main/SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json#L485)*

---

## 22 Where the evidence comes from

This is an independent interpretation for author review, dated **14 December 2026**. The source is the activated Voynich v8.8.50, Scientific Recovery Batch II. The two Joint Leads developed separate readings of production and use before exchange. They share responsibility for the synthesis and ranking. Investigators in graphical structure, historical comparison and experimental design supplied independent challenges. A separate critical investigator examined the argument and the final proposals.

### How to follow a claim

Source lines in each section link to the evidence. An r number goes to the dated project question record, including source roots and subsequent qualifications. The readable release extracts are linked for convenience. The live corpus controls. Folio suffixes r and v mean recto and verso. The dot in f115r.19 identifies a recorded line or locus. A group is a space-delimited transcription unit unless specified. EVA strings are identifiers for written forms. ZL, RF and IT are different transcriptions, often of the same physical marks.

**Scientific record.** [Activation](../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v1.9_2026-12-14.json) · [Corpus](../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.50.json) · [Current view v0.4](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Candidate_Scientific_View.json) · [Questions v1.2](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json) · [Batch I](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.49/Recovery_Batch_I.json) · [Batch II](../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Batch_II.json) · [Active state v1.79](https://github.com/Svedkim/Voynich-research-2026/blob/main/01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.50.json#L917000) · [Dependency graph v0.21](https://github.com/Svedkim/Voynich-research-2026/blob/main/01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.50.json#L237996). Historical verdicts stay in place. In WT-03 I retain the importance of position, local repertoire and layout. The evidence does not require a hidden item undergoing a transformation or a reader who can reverse one.

**Native archive.** Under Dropbox `/Voynich Manuscript/02_CORE_RESEARCH_LINEAGES/`, the position-family H3/H5 tests are in `03_BOUNDARY_AND_POSITION/POSITION_SENSITIVE_TOKEN_FAMILY_SIDEQUEST/`. The label comparison uses N3 v0.1, fixed data rules, primary results and page scores, in `04_NOTATION_AND_MECHANISM/N_SERIES/N3/`. Other direct archive links require access. The f87v record is NOV26-R004. The f99v comparison is in the late November–December source root.

**Scope.** All numerical results are from the existing studies and recoveries, with rounding for readability. No experiments, new readings, fitting or historical verdict changes. Graphical study homes and annex copies count once.

*Navigation • [Start here](../../00_AI_NAVIGATION/START_HERE.json) · [Graphical research](../../GRAPHICAL_RESEARCH/00_NAVIGATION/RESEARCH_STATUS.md) · [Evidence annex](../../GRAPHICAL_RESEARCH_EVIDENCE/README.md) · [External inventory](../../06_EXTERNAL_LITERATURE/EXTERNAL_RESEARCH_REGISTER.md) · [Archive reconciliation](https://github.com/Svedkim/Voynich-research-2026/blob/main/01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v8.8.50.json#L832876)*
