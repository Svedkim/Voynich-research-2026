# Independent assessment: physical sheets and graphical forms

**Scope:** S01–S08 and T07, with dependencies on T06/T12 and the herbal findings. Evidence is pinned to `Svedkim/Voynich-Research` revision `da36ea1733c8feff3648964f757c43af9b47c6c5`. This is a scientific strand report for the independent pre-v9 reassessment, not a change to corpus authority.

## Judgment

The new work has materially improved the evidence. Some conspicuous graphical habits travel farther than a particular picture, some supposedly terminal shapes occur well inside continued writing, and some distinctions suppressed in reduced transcription can be recovered at new photographic sites by guided readers. These are useful constraints on explanations of the writing.

They do not, together, identify one common transformation system. The most economical surviving account is layered manuscript production: a locally selected repertoire of forms, substantial reuse of short sequences, variation in execution and joining, and accommodation of those sequences to a page. That account can include language, abbreviation, notation, artificial text generation or several of these. These results do not discriminate that larger fork.

Two new positives deserve incorporation with narrow objects. C10 S02 answers whether the particular f6 occurrences lie immediately against an obstacle; it does not demonstrate a uniform interior habit across f3 and f6. C10 T07 establishes guided recovery of GC's low-curve distinction on one bifolio; it does not establish historical sign equivalence or resolve every older detailed-reading contrast. The reports themselves usually state these qualifications. A condensed status register is where they are most easily lost.

## Independent checks

I read the assigned consolidation entries, their living-register lineage, the original mark/contact investigations, relevant Continuations 01–03, 05, 08–10, and the corresponding scientific question-register entries. I inspected the photographic plates for the C2 terminal forms, f18v/f21r endings, f3 and f6 internal forms, `daiin.dam`, f23v's petal, qod marks, interline contacts, low-curve training and test sets, and the proposed stain transfer. The source manifest identifies 81 exact pinned files acquired for this strand.

`bounded_audit.py` independently reconstructs the C2/C4 contrast across four EVA renderings, the six-sheet survey, all C10 S02 eligibility counts, the full GC low-curve census, the first-four selection and key, raw reader scores and subgroup splits, and the supplied balanced-key enumeration. All checked arithmetic agrees. This verifies calculation and case identity, not the historical interpretation of the coding.

Six native TIFFs were independently hash checked for S02 and T07. Both T07 test plates and S02's `lanes.jpg` were reproduced **byte for byte** from the originals. An alternative image algorithm—successive thresholding and connected-component labelling rather than minimax paths—reproduced all 96 test-site threshold values and all twelve pair-count rows. See the [image audit script](../verification/scripts/original_image_audit.py) and [image audit results](../verification/physical/original_image_audit.json). I also inspected full-page f6 orientation views made directly from the originals. No new blinded reader experiment or independent human palaeographic replication is claimed.

## Ranked surviving discoveries in this strand

### 1. A substantial local terminal repertoire survives a simple layout control

On C2, f18/f23, 17 of 46 ZL prose rows end in `g` or `m`; C4, f20/f21, has zero of 44. Deleting every row containing a transcribed drawing interruption leaves **11/29 versus 0/42**. Both RF versions reproduce these counts; IT preserves the numerator contrast with uninterrupted-row denominators of 30 and 43. Four separately dotted `.g` endings are only part of the phenomenon: C2 has eleven final `g` readings across all four pages. The effect therefore does not depend on treating the four gaps as words. [C01 sheets][S01a]; [C09 break control][S01b].

This is strong descriptive evidence for locality associated with physical support. It is not an estimate of a causal sheet effect. Sheet, leaf, source passage, detailed hand habits, writing session, topic and page design have not been separated. Removing drawing-break rows removes one explanation, not every geometrical condition. A line without a transcribed interruption may still end near a drawing or local visual margin. Literal absence of `g/m` also does not imply absence of all related graphic alternatives: C4 has special curls recorded differently by the editors. [Detailed endings][D02].

The historical evidence supports restraint. In the earlier balanced 7C comparison, inventories recognized sheets at 66.0% in ZL and 66.6% in RF, while the tested adjacency score gained no advantage from real order over shuffled order. Opposite-leaf transfer in 7D was weaker than the prespecified magnitude: 55.49% exact and 57.60% family recognition against 58%, across fifteen pairs. A threshold miss is not zero transfer; conversely, C2 does not establish uniform sheet-wide repertoires. [Question register r73 and r76][QR].

### 2. Internal `m` is real; immediate collision cannot be the universal explanation

A3, f3/f6, has sixteen final `m` rows and twenty-four rows with internal literal `m.` in ZL; A2 has neither in forty rows. The f3 photographs already showed a recognizable contour in final and interior positions. C10 adds the previously important f6 comparison. After each selected cut both readers place continued writing at least **266 native pixels** farther right. The three f6 cases are `ckham.okom.cthaiin` on f6r.6, `cthom.chor.cthy` on f6r.12, and `dam.okor.oty` on f6v.5. In one, the last following sign reaches the leaf; in two, writing later resumes beyond a drawing. Immediate obstruction at the `m` is untenable. [C03 sheets][S02a]; [C10 S02][S02b].

This does not establish equal interior extension on both leaves. Requiring at least two following clean ZL groups gives f3 **13/102** opportunities and f6 **3/78**. Requiring at least three gives f3 **7/72** and f6 **0/48**. RF and IT allow one or two deeper f6 cases, all dependent on divisions at f6v.5; IT also reads continuously across a photographic interruption.

This connects directly to the remaining-group-count question: **distance from an obstacle and depth in written order are different variables**. The three selected f6 examples have substantial physical continuation but exactly two clean following ZL groups. An immediate-width trigger fails, while anticipatory run ending, ordinal preference, lexical repertoire and ordinary local repetition remain. This is not evidence that `m` means “two groups remain”: cases were selected by a two-following-group criterion, other `m` occurrences have fewer followers, and divisions are editorial. It is a reason to keep the rival explanations separate.

### 3. Reduced transcription conceals a recoverable graphical distinction

C10 T07 used thirty-two new target crops from the first four literal `h(C|cc)[78]9` cases in each page/class/context cell on f108v and f111r. These were the only two pages in the 608-hit, 86-page census with at least four cases in every cell. The guided readers jointly matched GC in **27/32** cases: all sixteen `C` cases and eleven of sixteen `cc` cases. Their individual totals were 27 and 28; they agreed on 31. The within-row `ehC89`/`ehcc89` comparisons in opposite orders are particularly useful because local line, exposure and much adjacent spelling are held fixed. [C10 T07][T07new].

The conclusion is positive but conditional: a labelled graphical distinction generalizes to new occurrences in these contexts on one sheet. Calling this mere transcription noise is too dismissive. Calling it an established historical binary alphabet goes too far. Readers shared a model and labelled guide; the preparer knew the coding and placed the centres; neighboring ink remained visible. Every mistake was `cc` classified as `C`. The f108v/before-7 cell yielded only one of four jointly correct `cc` calls, against four of four on f111r. A degree of visible joining, ambiguous examples and a modern classification threshold remain a credible account.

The threshold-path calculation converges on the same photographs; it is not a new independent witness. Its 28/32 and 31/32 cross-class pair counts reuse individual images. Five reversals show that connection darkness alone cannot recover every code. Neither classifier nor bridge metric identifies stroke count, stroke sequence or historical interchangeability.

The new test concerns **C versus cc before 7/8**. The older contact inquiry concerns **RF `@152;` versus `d` / GC 7 versus 8**. These are different contrasts. The new result does not resolve the earlier sign-identity question; the report explicitly keeps the contact constraint separate. [C03 variants][T07old]; [C03 one-line contrast][T07line].

### 4. A repeated written pair occurs at different stopping situations

`daiin.dam` appears at a row ending on f22v.8, before a stalk with continuation beyond it on f11v.2, and with two subsequent groups in an uninterrupted stretch on f23r.2. The contours support broad recurrence while showing execution differences. This limits assigning a unique physical-stop function to `dam` from appearance alone. [C03 sheets][S02a].

The seven dotted ZL occurrences yield five row endings, one drawing boundary and one continuation. This selected small set does not estimate a universal frequency, and detailed renderings do not treat every case as equivalent. Photographs do not independently establish a common meaning. Deleting the break on f42r.14 would manufacture adjacency rather than replicate the pair. Occupied space beyond some drawings also does not measure **unused opportunities** to continue. The older capacity/first-interruption question r174 and real-fragment rejoining question r377 remain unresolved. [Question register][QR].

### 5. A physical footprint matters more than a one-dimensional width proxy

The petal reconstruction usefully rejects an overly simple mechanism. Two wider same-page `daiin` donors fit the modelled f23v position while the narrowest collides; retaining the disputed descending stroke as an obstacle makes all five fail. Footprint, alignment and attribution of existing ink determine the result. This does not show that `dam` replaced `daiin` or that the writer considered these donors. [Petal reconstruction][S05].

C09's flower comparisons reinforce the point without requiring substitution: writing retreats differently on the two sides of a flower, and blue-paint width alone does not predict the interrupted span. A persistent blank vertical corridor and a constant clearance added to exposed blue width fail on some visible rows. These constrain an explanation's geometry; they do not recover a plan or order of execution. [C09 plants][C09plants].

## Connections, dependencies and the strongest alternative

The most defensible combined discovery is **partial independence of several dimensions**. A local repertoire can persist across changed pictures; a recognizable sequence can recur with altered spacing; and a detailed graphical distinction can coexist with the same reduced transcription. Neither page position, physical distance, an EVA token, nor one binary glyph label can stand in for the entire object of study.

That is an organizing principle, but weaker than a unified hidden code. A hierarchical production account naturally predicts local repertoire differences, ordinary recurring sequences, flexible spaces, contact and allographic variation, and picture-dependent layout. It predicts that photographs and finer transcriptions will both dissolve apparent exact matches and reveal omitted regularities. This account deserves priority until a recurring coupling survives holding the relevant local conditions fixed.

Several apparent convergences share evidence:

- S01's C2 signal contains f18v.2, f23r.2 and f23v endings reused in S03/S08 and herbal comparisons. S03 and S08 largely ask two questions about the same f18v.2/f21r.9 contrast.
- C09's f23r/v row-7 tail resemblance reuses the terminal repertoire underlying S01 and the same leaf involved in H05. This is informative coherence, not another independent sheet-level event.
- S04's two f23v.8 `dam` forms feed the S05 reconstruction and later contact discussion. Reinterpreting the geometry of this ink does not create a new occurrence.
- T07 adds new target pixels, but f111r.29 is also used by S06. Targets differ; page, pen habits and photographic conditions do not. Guided readers and a pixel metric are multiple analyses of the same sites.
- Pooling `g/m` is a robustness device, not proof of functional equivalence. C2 enrichment is dominated by `g`; the A3 interior phenomenon concerns `m`. A common cause must explain this difference rather than erase it by pooling.

One further cross-sheet comparison constrains the alternative. The exact line-final pair `daiin.dal` survives from f23r.9, beyond a flower, to uninterrupted f21v.3. A common ending therefore coexists with the pronounced C2/C4 inventory contrast. This is compatible with locally different mixtures of forms, without a global conversion of every ending when the sheet changes. The longer control originally sought was unavailable: no strict shared three-group sequence was found between distinct sheets within quire 1 or within quire 3 in any supplied rendering. This absence limits the adaptation test, not the existence of possible contextual rendering. [C06 sheets][C06sheets].

Three rigid mechanisms are less persuasive: a strict previous-line endpoint, overhang alone causing the raised qod mark, and immediate obstacle contact causing every internal `m`. More flexible accounts survive: a visual target with occasional overrun, separate corrections or flourishes, anticipatory closure and contextual allography. Rejecting the rigid versions cannot, by elimination, select a single connected system.

## Historical equivalence

The reconnaissance advances **recognition and description**. We can point to photographic recurrences and a guided distinction that survives into new examples. It improves **grouping and placement** by exposing disagreements between dots, commas, drawing breaks and physical clearances. It advances **association** locally: common physical support is established, and drawings and writing can be examined together.

It does not establish that a particular root label names a component, a terminal form performs a particular role, or a shortened group preserves the same intended expression. Those steps require independent attachment or functional evidence. The r378 limit survives: “the same reduced token appears here” differs from “the same item was rendered differently here.” T07 makes this more urgent because some information really is lost by reduction. Conversely, recurrence under changed spacing makes an exact image too fine an identity criterion. The missing bridge is between **recognizable recurrence at a specified resolution** and **historically tolerated equivalence**. [Question register r378][QR].

## Closure corrections and opportunities

The accompanying CSV gives a disposition for every assigned consolidation ID. The material recommendations are:

1. **S02: narrow the closure.** Close the immediate-obstacle comparison on the observed f6 cases. Keep equality across leaves and the cause of the positional repertoire open.
2. **T07: separate its components.** Retain the older contact counterexamples and add guided C/cc recognition. Historical identities, stroke sequence and portability across supports remain unresolved.
3. **S01/S03/S06: state the rejected object.** The rejected objects are drawing-break-only, hard-endpoint and overhang-only rules. Their observable contrasts and broader spatial hypotheses are not rejected.
4. **S05/S07/S08: preserve real uncertainty.** Petal-stroke attribution matters; proposed paint transfer is unproved; nearly matched endings do not isolate sheet causation. Current colour photographs do not remove these questions.
5. **Do not close r193 or r174 from occupied-writing strips.** Locating visible continuation does not validate a general writable corridor or measure unused continuation capacity. The new work gives better examples, not the missing measurement of those original targets.

If choosing one further comparison from this strand, I would seek a **naturally repeated, detailed written run in which ordinal depth and physical space disagree**. The f3/f6 and `daiin.dam` observations motivate it. The useful case preserves enough preceding and following writing to distinguish a fixed repertoire from position-dependent rendering while changing obstacle or available width. This is more informative than accumulating isolated endings: a bounded search for one discriminating manuscript comparison, not a broad statistical programme.

A second opportunity is an intact detailed contrast in the same local written context—like the paired low curves—whose appearance does not depend on surrounding interline contact. A clear additional case could establish whether the modern categories are stable enough for a textual comparison. The next scientific advance would be finding where preserving or merging such distinctions changes a successful reconstruction or a securely associated repeated object, rather than merely increasing classification accuracy.

## Implication for v9.0

This strand can contribute **audited observations with explicit scopes** to a new consolidation. Its positives need not be discarded because the historical code is unknown. It does not justify installing a unified-system interpretation, revised alphabet, universal equivalence classes or causal sheet model as fact. Preserve image coordinates, native reading alternatives, unsuccessful comparisons and historical verdicts. Keep mechanisms and future leads identified as hypotheses. The warranted promotion is in evidence quality and representational precision, not solved semantics.

[S01a]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_01/leaves/README.md
[S01b]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_09/endings/README.md
[S02a]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_03/sheets/README.md
[S02b]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_10/S02/README.md
[T07new]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_10/T07/README.md
[T07old]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_03/variants/README.md
[T07line]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_03/line/README.md
[D02]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_02/details/README.md
[S05]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_05/petal/README.md
[C09plants]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_09/plants/README.md
[C06sheets]: ../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_06/sheets/README.md
[QR]: ../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json
