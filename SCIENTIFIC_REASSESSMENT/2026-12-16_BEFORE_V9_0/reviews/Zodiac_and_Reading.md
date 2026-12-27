# Independent assessment: zodiac geometry, reader information and attachment

**Source revision:** `da36ea1733c8feff3648964f757c43af9b47c6c5`. **Scope:** consolidation entries R01–R08 and Z01–Z15, their original investigations through Continuation 09, and Continuation 10 Z07. This is a specialist contribution to the independent reassessment before v9.0. It does not amend an authoritative corpus or authorize new research.

## Judgment

The programme has materially improved our knowledge of how writing occupies and traverses the illustrations. It has also shown that several attractive angular or textual correspondences depend on which point, occurrence or unit is chosen. The strongest new zodiac evidence is **Dark Aries f70v1.6, where the held star changes sides but the inscription remains in the next interfigure gap**. That is more informative than the paired Taurus angles because the candidate references separate. Continuation 10 adds evidence that body geometry accounts for much of the apparent early placement on f73. It does not establish that each inscription tracks the individual body contour more closely than it follows a panel-wide placement habit.

The distinction is substantive. A writer can place a list in the available gaps while its wording concerns figures, stars, dates, procedures or something else. The observations establish layout constraints and some recurring written sequences. They do not recover the referents of the inscriptions, a positional sign value, a zodiac translation, or an execution order.

The consolidation already states most important limitations. I find no reason to overturn its 23 narrow dispositions wholesale. The main corrections concern **what was measured**, **what is being counted again**, and **which historical question remains unanswered**. The per-entry register is [correction_register_R_Z.csv](../Reconciliation_56.csv).

## Independent verification and photographic examination

I read the domain's reports, reader instructions, plans, source code and measurements, rather than treating the consolidation as primary evidence. The source files were acquired from the pinned Git revision and their bytes checked against Git blob hashes. I wrote a separate standard-library calculation, [verify_zodiac.py](../verification/scripts/verify_zodiac.py), without invoking the published replay scripts or altering their outputs.

The independent calculation reproduced all **512 fields in the 32 C10 prediction rows** to the published rounding, reconstructed the main error comparisons, reproduced the Dark Aries reversal arithmetic, and independently extracted the C09 complete `…or/…ar`–`aiin` counts from the native five-reading pack. I found no arithmetic error in these checks. They verify calculations conditional on the manual marks; they do not independently validate every mark.

I inspected the C09 and C10 photographic plates, both the masked stimulus and the revealed examples, and C07 root and jar plates. I also examined targeted native TIFF crops from Yale **1006201, 1006206 and 1006207**, with their exact source hashes in the root acquisition manifest. The native crops show the Dark Aries star reversal, the body bend missed by the f73r.11 interpolation, the f73v.11 successful approximation, and two excluded secure-span misses, f73r.17 and f73v.8. These observations are visible without the polar reconstruction. Crop coordinates and source provenance are retained in the [inspection manifest](../verification/zodiac/inspection_manifest.json); the inspections are visual checks, not new blinded measurements.

## Ranked surviving findings in this domain

### 1. Corresponding written order can cross a drawing without preserving physical distance

At f27r.3, `chy.daiin.chey` crosses a plant stem; at f32v.2 it is uninterrupted. The f27r interruption comprises approximately 33 clear columns, 43 across the stem, and 37 clear columns, followed by an ordinary 36-column interval. The opposed third rows are nearly level, and alternative rows lie much farther away. This supports a plausible route across the stem, and the sequence survives detailed transcriptions. It is a better positive case than the other crossing triple, which repeats `qokedy` and therefore supplies little independent information about the next destination. Neither case establishes the pen's execution order or a unique historical reading route. The two returns in the 578-join comparison reuse these same two triples. [C05 bridges](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_05/bridges/README.md)

### 2. A displaced star can be separated from inscription placement

For Dark Aries f70v1.6, the star is at **105.3125°**, the face at **113°**, and the inscription at **121.375–130.1875°**. A constant star-to-left-edge offset estimated from the other nine labels predicts **107°**, missing by **14.375°**. The corresponding face-offset predictor misses by −1.3125°. Centering the already measured inscription span between faces misses by +0.65625°. The last calculation uses the known width and is a centering check, not a prediction of an unseen inscription's length. The star error remains about 13.72–14.99° under the reported centre perturbations. [C09 zodiac](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_09/zodiac/README.md)

The native image makes the discrepancy clear: the figure holds its star on the preceding side, leaving two stars in one gap and none in the next, while the inscription remains on the following side. This rejects fixed local star-offset placement in that case. It does **not** reject an association with the person or the star through that person's hand, nor distinguish such association from an ordered list distributed among gaps.

This is stronger than the older Taurus comparison. There `al.oteey`, ground normal, face and star all move by about nine degrees on one support. Their co-movement means they cannot adjudicate which reference mattered. [C01 Taurus](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_01/angles/README.md)

### 3. Some apparent star attachment is generated by ordinary gap geometry

Across the 30 Light Aries and Taurus labels in C08, first ink is nearer the preceding face and final ink nearer the following face. Whole-entry midpoints lie nearer the preceding star in all 30. Yet replacing the real inscription midpoint by the **face-gap midpoint** preserves all 30 star choices. The star and face bisectors are displaced in a systematic direction. Thus the perfect nearest-star tally contains little evidence beyond the layout itself. The midpoint of an entire compound entry can also fall on blank parchment between its groups; it is an analyst's location statistic, not necessarily a written anchor. [C08 layout](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_08/layout/README.md)

This is useful scientific information, even though it weakens an exciting interpretation. It demonstrates a concrete way that a geometric success can be real while its referential interpretation is wrong or unidentified.

### 4. Body geometry predicts much of f73's early shift, with a crucial ceiling

All 32 C09 f73 label midpoints preceded the eye midpoint at nominal coordinates. C10 asked two masked model readers to locate flanks above and below a hidden annulus, then interpolated the facing edges. Fourteen gaps lacked required marks and three exceeded the agreement limit. Fifteen remained: nine on f73r and six on f73v. All 15 improved against the uncorrected eye midpoint; mean absolute error fell **4.45°→1.816°**. In the 12 cases selected for a greater-than-1.5° reference separation, it fell **4.685°→1.554°**. These results are correctly reported. [C10 Z07](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_10/Z07/README.md)

Three limits determine the inference:

* **A shared shift nearly suffices.** Applying the mean masked geometric shift of the other eligible gaps on the same side gives 1.955° MAE, only 0.139° worse than local interpolation. After each reference receives a leave-one-out median correction estimated from the other labels on that side, eye midpoints perform slightly better: **1.585° versus 1.742° on f73r**, and **0.818° versus 1.057° on f73v**. Individual tracking is not demonstrated beyond the side-specific average.
* **The measurement is an interpolation of hidden bodies.** The mask removes the contours at writing height. In all 13 primary cases with an exposed counterpart, the interpolated centre lies later than the analyst's visible-body centre, by 1.950° on average. On f73r.11, near-perfect endpoint agreement still misses the visible midpoint by 4.234°. The native image confirms a real bend within the hidden region. Reproducibility of endpoint marking is therefore distinct from accuracy of the inferred hidden contour. The exposed tracing's good fit cannot count as blinded confirmation.
* **The motivating exceptions were excluded.** The secure whole-span misses f73r.17 and f73v.8 lack marks, while f73v.9 exceeds the primary agreement threshold. The primary test does not directly adjudicate all three motivating cases. Both panels are on one leaf, adjacent gaps share bodies, and excluded poses need not resemble included ones.

The proper conclusion is positive but limited: **visible body geometry supplies a credible nontextual explanation for much of the early shift**. The test does not settle whether writing followed individual local bends, a shared pose/layout habit, or a jointly planned arrangement. It also defines a torso-and-leg proxy, not every obstacle in the available space: arms, hair, stars and ruling can matter physically even when excluded by the marking instructions.

### 5. `oteos.aiin` is a robust local recurrence, not a broad angular law

The whole-pair lead across zodiac panels survives multiple rendering and boundary policies. ZL has 783 eligible adjacent positions and only `oteos.aiin` reaches three panels; the corresponding pair leads in all 30 main policies. This is a meaningful conditional inventory result. Removing f72r removes its sole lead in every reading; only Pisces and Gemini are common to all five under the joined-comma, no-wrap whole-pair rule. Ignoring divisions recovers five ZL panels but reuses the same ink and adds overlapping windows. The different policies are sensitivity analyses, not independent manuscript replications. [C07 zodiac](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_07/zodiac/README.md)

The entire `oteos` family must not be made to count repeatedly as separate confirmations: selected outer bearings, inner bearings, a cross-role near-alignment, pair leadership, joined recurrence and immediate-`aiin` continuation share several of the same f72 sites.

### 6. Recognition and grouping can improve without resolving attachment

At f99v, both model readers preferred grouping anonymous blocks 2+3 and 5+6. Both also allowed an alternative for 2+3. The full vessel inscription, partly excluded by the working crop, changes the plausibility of assigning the top-row blocks to the jar. The historical verdict should say **readers reproduced a preferred grouping**, rather than recovered a known original grouping. No ground truth was supplied for the intended object attachment. [C07 reader record](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_07/objects/BEFORE.md)

The related motif forecasts failed literally. That failure is preserved. But the f100 comparison contained no matching whole-entry destinations across the selected pages, and the favoured f88r/f99v root similarity had uncertain plant identity and attachment. Neither can reject object-following labels as a general mechanism. They reject those forecasts. [C06 objects](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_06/objects/README.md) · [C07 objects](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_07/objects/README.md)

## Cancer and the choice of what counts as the same continuation

Cancer's immediate-versus-delayed first `aiin` survives the supplied readings. It is not an identified expansion/compression operation. In RF and IT, the whole strings are outer `okeos.olaiin` and inner `okeos.aiin.olaiin`. Match the first `aiin` and the inner continuation appears earlier; match the whole `olaiin` and it appears later, after an extra inner group. Both descriptions are true of the same ink. The reversal is a warning against treating an alignment chosen for convenience as a historical correspondence. Only the `okeos` case supplies this whole-group alternative. [C08 rings](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_08/rings/README.md)

The two inner cases inhabit one short `aiin`-rich inscription. After matching final `s` and following initial `a`, neither Cancer case offers an informative reassignment against another continuation. C09 identifies Dark Taurus .18 as the only informative ZL band for that conditional exchange. Thus the local sample cannot separate ring role from repertoire. A deterministic opening-plus-band rule is contradicted by differing continuations within one band, but that does not reject a probabilistic preference. [C09 ringtext](../../OPEN_SCIENTIFIC_RECONNAISSANCE/CONTINUATION_09/ringtext/README.md)

The extra prose lead makes this alternative concrete. My independent pack extraction reproduces ZL `…or`→`aiin` at **63/153**, against `…ar`→`aiin` at **46/308**, when the following complete group begins with `a`. Restrict to rows offering both endings and this becomes **7/30 versus 6/36**; IT becomes **9/42 versus 12/54**, slightly reversed. The broad association can be carried by local repertoires. The restriction discards most opportunities, so it does not prove no within-row effect. This lead belongs separately as exploratory evidence, not as a 57th established discovery.

## Closure and historical equivalence

The closure decisions are mostly sound when understood as closure of **this comparison**. Repeating ambiguous f102 proximity measurements cannot establish its attachment. Further flattening demonstrations cannot show positional sign value. The Taurus pair cannot distinguish three references that move together. Lack of eligible matched bands is exhaustion of the existing contrast, not a negative answer to every inward-placement hypothesis.

Historical equivalence has improved at the level of operational constraints. We can now say more precisely what a flat sequence retains—selected ordering and literal recurrence—and loses—route alternatives, complete-entry grouping, distances, body contours, and possible object associations. An annotated transcription can preserve many of these relations. None of the present reader experiments independently establishes that differently drawn or situated signs had the same historical value, or that moving a sign changed its value. Group recognition, grouping preference, placement regularity, attachment, historical use and meaning must remain separate conclusions.

## Next scientific opportunity and readiness

I would prioritize a small number of **exceptional configurations where the plausible explanations actually separate**. The Dark Aries reversal is the model: no elaborate analysis was needed once the two reference points genuinely diverged. For attachment, the needed opportunity is an independently recognizable object or corrective/connecting stroke that selects between two real destinations. For body placement, the key is a readable contour at the actual writing height and a case where local gap displacement predicts something different from the ordinary side offset. Another set of co-moving stars and faces would add little.

I support v9.0 as a **qualified consolidation of the evidence**, following author review of the integrated reassessment. The domain is ready to incorporate exact observations, genuine strict-rule failures, competing alignments and dependence notes. It is not ready to present a single spatial encoding rule, an identified historical word division, or a recovered figure/star ownership convention as established. Preserve source images, native readings, counts and historical judgments separately from the new synthesis; no further blanket hold is scientifically necessary merely because the larger interpretation remains open.
