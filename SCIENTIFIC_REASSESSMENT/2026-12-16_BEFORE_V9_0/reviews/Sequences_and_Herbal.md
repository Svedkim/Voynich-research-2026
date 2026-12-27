# Independent assessment: sequence, spacing, prediction and herbal evidence

Pinned source: `Svedkim/Voynich-Research`, revision `da36ea1733c8feff3648964f757c43af9b47c6c5`. Active corpus: v8.8.50. This is a strand assessment for the independent reassessment before v9.0, not a corpus change. It covers H01–H06, P01–P07 and T01–T06/T08–T12. T07 and the R/Z/S claim families are assigned to other investigators.

## Judgment

The programme has made real progress in separating **recurrence of written order, recurrence of editorial group division, recurrence of metric layout, and recurrence of depicted components**. They do not coincide automatically. Its strongest results are observations that distinguish these possibilities at the same manuscript occurrences, together with correction of several experiments whose measured pixels did not represent the intended handwritten boundary.

It has not demonstrated one common transformation connecting terminal forms, graphic variants, spacing, group counts, plant depictions and prediction. A layered account remains sufficient: a restricted local written repertoire, repetition or copying of short forms, positional preferences, variable execution, and accommodation to a page containing illustrations. Those layers may interact; they should not be assumed independent. What is still missing is evidence that a change in one layer reliably entails a particular change in another at genuinely comparable occurrences.

Continuation 10 substantially improves the closure position. The three assigned outstanding tasks have now been executed. Their proper conclusions are bounded: T04 found no secure large internal change in its selected screen; H02 failed to confirm its named spacing consequence; T09 now has verified retrospective baselines. None of those conclusions is a licence to turn an exhausted procedure into a global historical law. Conversely, none requires indefinite postponement of a descriptive corpus consolidation.

## What I checked independently

The underlying original/Continuation01–10 domain reports, relevant scripts, data tables and published photographs were inspected, including the original spacing and marks reports, C01 leaves/olkain/context/choror, C02 roots/third/gaps, C03 roots/opportunity/recurrence, C05 contexts, C06 sheets/return, C07 herbal/forecast, C08 herbal/alternatives/middle/space/flanks, C09 links/junction/endings/openings/plants, and C10 T04/T09/H02/shared support. The consolidation was used as a locator. The register records where a legacy photographic claim was accepted from its documented prior assessment without fresh original-image measurement here, notably T11.

I wrote a fresh prediction implementation importing no repository analysis code. It reconstructed the 12,978 eligible ZL quartets, the 64 selected single-answer masks and all historical support lists exactly. It reproduced every one of 960 decisions: five models, 64 masks, three training exclusions. `prediction_audit.json` and `prediction_verified_decisions.csv` retain the outputs; `audit_prediction.py` is the implementation.

A second fresh parser verified both focal remaining-count comparisons in all 15 reading/spacing settings, the strict ZL 24/10/4 Q3 comparison counts, all fourteen Q3 `qokchy` occurrences and their ten countable tails, the two f22 overlap positions among 651 eligible triples, all twelve four-EVA `qokeees` positions, and the three `daiin`-before-`lg` endings. Outputs are `herbal_audit.json` and `herbal_count_verified.csv`; implementation is `audit_herbal.py`.

Original Yale TIFF crops were inspected for f21r.12/f28v.5/f32v.10, the four selected `qokchy` tails, f23r.7/f23v.7, the two reciprocal prediction passages, and all six C10 H02 reader sites. The C08 flanks measurements were replayed from original TIFFs and the full 60-row table is byte-identical to the published table. This verifies implementation and input provenance; visual inspection was separately needed to determine which strokes the measurements selected. Own inspection plates are `original_sequence_checks.png`, `original_herbal_checks.png`, `original_H02_checks.png` and `original_H02_traced.png`.

## Strongest surviving discoveries in this strand

| Rank | Finding | Scientific gain | Main limit |
|---|---|---|---|
| 1 | `chol.daiin.chkaiin` at f21r.12/f28v.5 keeps ordered groups and five-reading divisions while the larger exterior gap switches sides | A local written sequence can recur without retaining its metric spacing; ordinary whole-passage scaling is inadequate | It does not show a changed internal group boundary, a lexical unit or why spacing changed |
| 2 | Related root components recur with their distinctive internal order, especially f18v/miniature212 | A genuinely discriminating visual correspondence survives altered dimensions and detail counts | The subject, label referent, copying direction and unit represented by miniature213 remain unknown |
| 3 | f18v/f21v recurrent ordinal arrangements do not preserve distance to row end | Cardinal and spatial placement are empirically separable in the selected family | Tiny terminal groups make some metric difference unsurprising; selected `s.g` division is not secure in GC |
| 4 | Local same-leaf and cross-sheet textual families extend beyond one chosen opening | f23 next-row endings and f22 overlapping pairs are real, auditable additional relations | They are built from a small local repertoire and reuse several earlier hub occurrences |
| 5 | Joint context has some retrospective reconstruction value under the specified ZL task | Seven selected answers are correctly restored, including rare `cthor`; independent arithmetic is sound | Most apparent benefit is already captured by pooling the same triples; success is conditional on a selected roster |
| 6 | Graphic boundaries, projected blank columns and transliterator divisions can disagree | Several old interpretations can be corrected at their evidential source | It constrains strong boundary rules but does not imply that spacing contains no grouping information |

T01 remains a particularly clear local instance of a repeated undotted run with different editorial and physical division. C08–10 do not replace it with a universal rule. Instead, they show why its purpose cannot be inferred from one repeat: comparable variation occurs outside tandems, changes run both directions, fixed-neighbour opportunities are limited, and the apparent receiver of any “lost” space is not identified.

## The f18–f21–f23 complex: real relationships, no demonstrated genealogy

The first useful distinction is between f21 **recto** and **verso**. The sequence/prediction/exterior-gap bridge uses f21r.12; the herbal opening/count network uses f21v.1–3. Both belong to C4, but joining them as one manuscript occurrence would manufacture corroboration.

On the verso, the strongest result is H01: `qotchy.qokchy` at f18v.9 and f21v.2 has three remaining groups; `daiin.dal` at f23r.9 and f21v.3 has none. All fifteen source/spacing treatments retain those statements. Yet strict ZL offers four agreements among ten countable cross-sheet pair comparisons. The rival `qotol.daiin` on f19v.4 reaches into the very same f21v.3 passage with one remaining group. This gives the selected f21 junction a competing relation as precise as its celebrated connection to C2. It weakens a unique f18/f23-to-f21 copying genealogy while retaining evidence for a locally shared repertoire.

The double `qokchy` strengthens the description of a local textual family. It does not turn the family into a copied line: adjacency on f18v contrasts with two intervening groups on f21v. The three-group tails vary from tiny `s.g` plus a repeated group to three substantial groups. The 1.45-versus-2.80 selected-group-width contrast is physically real; it is not evidence that a mysterious constant “three-slot” spatial frame has been discovered. The safer f18v.9/f21v.2 comparison has a smaller but still real metric difference. There is no independent measurement of an intended right boundary.

H04 supplies a rare shared form, `ykcho`, but the long-order story should be reduced. Permitting arbitrary omissions leaves a three-type path with nine then two intervening fields on one page and two then none on the other. A single-letter `s` makes up one third of the match. Twenty-nine of the 96 equal-window Q3 comparisons have longer shared subsequences. The rare anchor is useful; the long-passage impression is not equally strong.

The f23 correspondence gains something from C09: the relation reaches the following row and its `daiin`/`lg` ending. But f23v.3 supplies a local counterexample to coupling that ending to the selected `tshol` opening. The row-seven gap directions are real; apparent equality of two gap sums fails when image settings change and ignores the central group becoming wider. Same-number rows are an ordinal coordinate and need not align in page space or paragraph function.

The f22 result is an attractive new connection. Its recto and verso each contain an overlapping-pair construction reaching f18 and f23, stable across all fifteen settings. However, both turn on common `daiin`; the second combination can obtain both component pairs from f23 alone. A chosen physical-sheet connection is therefore not unique evidence for a two-leaf exemplar. It is a good locality clue, not yet a route through the manuscript.

The strongest ordinary explanation is local reuse of a constrained repertoire together with positional habits. Copying from a common source, copying between pages, a formulaic technical text and a copying-based generative procedure all remain compatible. The present evidence does not decide whether the repeated forms were meaningful, how they were pronounced, or whether the manuscript had the same kind of units that modern tokenization imposes.

## What the prediction comparison actually establishes

The distinction between “eight” and “seven” is important. Of 12,978 eligible ZL quartets, 12,908 yield no proposal, 64 yield one proposal, and six yield two. Eight actual quartets have the necessary cross-sheet supports, but one lies among the two-answer cases. The separate single-answer roster has seven correct answers and 57 wrong ones.

| Training exclusion; all 64 original masks retained | Overlap sole hits | Three-position neighbour-relation sole hits | Pooled-triple sole hits | Overlap abstentions |
|---|---:|---:|---:|---:|
| Target physical sheet only | 7 | 3 | 6 | 0 |
| Target sheet plus all 62 scored rows | 5 | 3 | 5 | 20 |
| Target sheet plus windows touching all 64 hidden positions | 5 | 2 | 5 | 13 |

These figures are verified, but the inference must be conditional. The roster was chosen because overlap could offer one answer. The comparison is informative about ranking answers on those selected masks; it is not an evaluation of unseen general reconstruction, and it is not directly comparable to a random missing-token task. The weak modal baseline obtains zero successes here; that is not a scientifically demanding alternative to a method using several observed contextual groups.

For the masked run `A ? C D`, the three-position neighbour baseline and both triple methods all use the same visible `A`, `C` and `D`. The neighbour baseline pools the candidate's separate relations to those positions; the triple methods retain joint contexts. Thus the seven-versus-three contrast concerns how the same context is represented and combined, not access to additional visible groups. The separate immediate-neighbour model, using only `A` and `C`, has one sole correct answer and one tie in the standard condition.

The pooled-triple model uses almost the same evidence and makes the same choice on 58 of 64 masks. The overlap rule adds a requirement that both contexts have support on distinct physical sheets. Its one additional standard hit over pooling, `qokaiin` at f107v.35, belongs to a reciprocal support pair with f103v.6. The masked target of one fold is visible training text in the other fold. That is legitimate under the original leave-target-sheet-out task; calling it leakage would be incorrect. It does make the two successes dependent. The purges ask a stricter sensitivity question, and both remove the distinct one-hit advantage over pooled triples.

The shared-support table is an important audit, not another independent discovery of predictability. Thirteen distinct support pairs account for fourteen links in the seven successes. Only f15v.12 (`cthor`) and f21r.12 (`chol`) retain both original support triples in all five renderings. That checks stability of those particular support occurrences; it does not rerun the predictive algorithm in five representations. The reciprocal originals visibly differ in the final group's detailed form, as GC records with `7` versus `8`. Thus modern representational equality is part of what the algorithm predicts.

One result deserves more attention than its frequency in the narrative suggests: the rare `cthor` reconstruction survives both stricter purges and both original supports are stable across the five renderings. It is the sole standard overlap hit outside the top fifty target-sheet-excluded frequency ranks. This is a stronger example of local contextual information than most of the successes involving common forms. It remains retrospective; the earlier fresh-reader forecast at that locus missed it. Its value is an unusually clear example to understand, not a recovered prediction victory.

## Measurement correction is a scientific result

The earlier following-gap test sometimes measured a different object from the intended handwritten boundary. C10 H02 shows the scale of that problem. At the primary f1r.20/f68r1.1 comparison, legacy settings gave 4 versus 1 clear columns, whereas the two readers locate gaps near 47–48 versus 43–44. Their combined endpoint envelopes overlap, so the primary matched-following-`ch` comparison remains unresolved. In the other two selected comparisons both readers place the y-side gap as narrower. Those are failures of the earlier compulsory-widening forecast, even though different following signs and handwriting prevent a clean general mechanism test.

C10 T04 supplies a related diagnostic: a supposed 45-column opening inside `otal` appears when the dark cutoff removes most of an oval and a stem. Restore those visible strokes and the estimate becomes nine, then seven. Running many cutoffs on a misattributed boundary does not validate a measurement of that boundary. Likewise, zero projected blank columns does not establish physical contact, and photographic contact does not establish pen continuity or stroke order.

This matters for v9 wording. Preserve legacy numbers and their operational definitions, but do not silently let “clear columns under this threshold and body band” become “the space the scribe left between these units.” Fresh traces, original-image inspection and correct attribution of neighbouring-row strokes resolved the actual measurement target in the decisive cases. The programmes that did not have enough eligible occasions should remain inconclusive, not negative evidence about the historical system.

T04's new screen is a proper bounded result: nineteen cross-sheet pairs, forty-six corresponding internal cuts, thirty-three complete in all settings, thirteen incomplete, no persistent large internal contrast. Its selection required exact three-group agreement in five encodings, which already favours stable distinctions. Only two pair contexts had an alternative editorial division anywhere in the earlier pool, both using the same one-in-352 `d.aiin` precedent. The screen was not calibrated to demonstrate internal equality; its failure to find a robust change is consistent with sparse opportunities. It does, however, discharge the named investigation.

## A useful connection hidden in the plant results

The most interesting synthesis is conditional: **miniature213 may represent a single root module rather than a reduced copy of the complete double root on f23r. If so, much of the apparent reversal of relative scale disappears.**

The source is not a fresh visual guess about dimensions. C02 `roots/spans.tsv` records f18v endpoints 870–2520 (1,650 pixels), miniature212 endpoints 5290–6790 (1,500), f23r endpoints 405–2305 (1,900), and miniature213 endpoints 6850–7850 (1,000). C03 `roots/README.md` and `roots/compare.py` place the f23r joint at 1370, giving component spans 965 and 935. The same C03 investigation reports a single visible branching attachment on miniature213, approximately x7270–7310, and projects the two whole-root stems to 7142 and 7603.

| Proposed comparison unit | Large span | Miniature span | Miniature/large raw span | Ratio after published local-height normalization |
|---|---:|---:|---:|---:|
| f18v complete lower component → 212 | 1,650 | 1,500 | 0.91 | 1.00 |
| f23r complete double bar → 213 | 1,900 | 1,000 | 0.53 | 0.55 |
| f23r left module → 213, conditional | 965 | 1,000 | 1.04 | 1.08 |
| f23r right module → 213, conditional | 935 | 1,000 | 1.07 | 1.11 |

The local leaf heights are 3,635, 3,562, 3,319 and 3,423 pixels for f18v, f23r, 212 and 213 respectively. `conditional_component_scale.csv` supplies the arithmetic. These dimensions are approximate photographic picks, not physical measurements with calibrated error. The table does not establish proportional copying. The f18v/212 upright counts differ, the drawings' outlines change, and miniature213's possible joint lies in a difficult fold region.

The point is about the comparison unit. The reported width reversal securely rejects a single proportional reduction of **both complete large drawings**. Once one-module selection is allowed, it no longer separately demonstrates that one miniature was strongly shrunk to fit. The single-stem evidence and size evidence become mutually interpretable rather than two independent grounds for differential resizing. A selected part, a combined attachment or a shared related model remains possible.

This is a promising discriminating comparison because an answer could identify the unit of depiction without first identifying the plant or reading its inscription. The decisive features are attachment position, an actual joint, and how hatching and lateral faces continue through it. The dimensions alone cannot decide. A careful targeted assessment of those features, including the stronger f19r/miniature240 selective-component control, is a better next use of effort than another generic label-fragment search.

The general connection to writing is logical, not causal: identify what is being aligned before interpreting its dimensional change. A complete compound and one of its components are not interchangeable measurement objects. This does not establish that drawings and writing obey one production mechanism.

## Historical equivalence: what improved, and what did not

The reconnaissance gives stronger evidence for **modern recognition of a recurring graphic sequence** and for how placements can differ while that recognition remains possible. It improves candidate construction for historical equivalence. It does not provide an independently attested equivalence class from the historical maker or reader.

For recognition, five-reading stability and photographs can establish that specified runs are reasonably comparable. For grouping, repeated divisions and changing intervals constrain universal spacing rules but cannot choose between two historical constructions with the same undotted spelling. For placement, ordinal tails and direct image accommodation are real relations but lack an intended metric frame. For association, adjacent miniatures and repeated components are stronger than partial text matches, yet the relevant label/prose attachments remain unsettled. For historical use and meaning, no new witnessed correction, direction of reference, independently identified subject or reading instruction has been established in this strand.

Removing context can therefore preserve short order while losing several distinct kinds of information: detailed variant shape, uncertainty of separation, body/raised-stroke geometry, line role, physical sheet, and relation to an illustration. Conversely, an overly fine graphical description can separate historical allographs that actually counted alike. More detail is necessary for testing equivalence, but it does not by itself decide the right equivalence relation.

## Reconciliation and readiness

The [combined reconciliation register](../Reconciliation_56.csv) includes all twenty-four assigned rows with their prior assessment, independent verdict, disposition, support, rival/limit, dependencies and source paths. The most consequential changes are:

- H02: preserve the local f18 observations; close the named C10 forecast comparison as unconfirmed, with two contrary results and one unresolved matched comparison. Do not install an r/y joining or space-compensation rule.
- T04: retain the strong exterior-gap reversal; close the executed internal-gap screen as an inconclusive negative. Do not promote it to stable historical segmentation.
- T09: incorporate the verified baseline and purge comparisons; distinguish predictive information in joint context from the overlap rule's unestablished extra benefit. Preserve both historical failed forecasts.
- P04: add the conditional component-unit reinterpretation of scale. This is an open hypothesis with explanatory value, not an established single-root identification.
- P02: retain rare recurrence and interior placement; exclude robust third-position and drawing-exclusive interpretations.
- P05: preserve exact-label negatives. A parser with zero eligible sets gave no evidence about a structural preference; rehabilitation means correcting that scope, not asserting the hypothesized preference.
- P06/H01/H03/H05/T06: expose reused manuscript occurrences. Their different analyses may add different information, but the occurrence count must not increase each time it acquires another research-entry number.

I see no remaining reason within these assigned investigations to require another round before an **observational** v9 consolidation, provided the conclusions are written at these scopes and historical measurements/negatives remain accessible. The prior through-C07 request for these specific checks has been substantively answered. A v9 presentation as a discovered common encoding, reliable new decipherment procedure, validated reading units or identified botanical semantics would not be scientifically ready.

If taking over this strand tomorrow, I would first inspect the one-module-versus-double-root problem at miniature213 with the existing best imagery and the documented attachment control. That is a concrete chance to learn which depicted object persists. For the writing, I would give priority to the stable rare `cthor` context and comparable genuinely diagnostic historical uses, not launch another large search for familiar substring returns. Without a new independent alignment or use anchor, another round of the same pattern mining is likely to reproduce the same uncertainty.

## Principal pinned sources

All paths below are relative to [`OPEN_SCIENTIFIC_RECONNAISSANCE` at the authorized revision](../../OPEN_SCIENTIFIC_RECONNAISSANCE/). The claim CSV gives more precise row-level sources.

- `CONTINUATION_08/flanks/README.md`, `measure.py`, `measures.csv`; `CONTINUATION_10/T04/README.md`, `screen.csv`, `comparisons.csv`, `adjusted.csv`, `example.jpg`.
- `CONTINUATION_10/T09/README.md`, `compare.py`, `masks.csv`, `summary.csv`, `supports.csv`; root `shared.csv`, `shared.py`, `reciprocal.csv` and `reciprocal.jpg`; `CONTINUATION_05/predictions.csv`.
- `CONTINUATION_09/links/README.md`, `links.py`, `edges.csv`, `overlaps.csv`; `junction/README.md`, `tails.py`, `tails.csv`; `endings/README.md`, `gaps.csv`.
- `CONTINUATION_08/herbal/README.md`, `alternatives/README.md`; `CONTINUATION_09/openings/README.md`; `CONTINUATION_10/H02/README.md`, `plan.md`, both reader CSVs and `widths.csv`.
- `CONTINUATION_01/leaves/README.md`; `CONTINUATION_02/roots/README.md`, `spans.tsv`, `compare.py`, `bulb.jpg`, `widths.jpg`; `CONTINUATION_03/roots/README.md` and `compare.py`; `CONTINUATION_09/plants/README.md`, `fields.csv`.
- `spacing/passage.md`; `CONTINUATION_01/olkain/README.md`, `context/README.md`, `choror/README.md`; `CONTINUATION_02/gaps/README.md`; `CONTINUATION_03/opportunity/README.md`, `recurrence/README.md`; `CONTINUATION_06/return/README.md`; `CONTINUATION_07/herbal/README.md`, `forecast/README.md`; `marks/marks.md`.

No corpus files or historical source reports were changed. No remote repository writes or v9 construction were performed by this strand.
