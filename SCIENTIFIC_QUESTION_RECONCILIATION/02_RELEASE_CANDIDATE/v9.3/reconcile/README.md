# Question and claim reconciliation · Senior v9.3 candidate

The eleven investigations change how we should describe a few central examples. They leave every historical verdict and treatment in force. A finding can narrow an interpretation without supplying the missing experiment, revising its original outcome or authorising another study.

## Scope of review

| Treatment | Questions | Claims | Reading |
| --- | ---: | ---: | --- |
| Bounded update | 24 | 5 | A later observation or limitation bears on the question or the specific witness. |
| Methodological context | 117 | 25 | A comparison, control or limitation is relevant but uses a different target, population or procedure. |
| Outside scope | 257 | 26 | The eleven investigations supply no new assessment of that comparison. |
| All preserved | 398 | 56 | Zero original dispositions changed. |

The original audit retains 249 answered at scope, 51 partly answered, 44 inconclusive and 54 untested here. Later recoveries remain dated separately. The 56 overlapping claims include six narrower Continuation 10 comparisons with their own closure language. The earlier status of a broader question can differ from the result of its later restricted comparison.

The review used the actual wording of each question and the scope of the older finding. Similar questions share a reason when the same distinction applies. No inference was carried automatically from a parent question to a claim or from a claim back to all its linked questions. The counts describe editorial assignments. They do not estimate the number of independent discoveries.

## Where the new evidence changes the reading

| Older records | Later findings | Decision |
| --- | --- | --- |
| r37, r89, r365, r372 and T06 | F02, F08–09 | Distinguish exact agreement in four aligned Study 16 representations from detailed distinctions recorded in expanded RF and GC. The four and five comparisons share 18 characters on f84r.22. |
| r147, r195–196, r199, r317, r319, r330–331 and r375 | F02–07 | Record character endpoints, groups and physical gaps separately. Some aligned strings end inside visible writing. A photographed difference does not establish a universal rule for segmentation. |
| T03, T04 and T11 | F03–05, F07–08 | Preserve the f75v variation, the earlier bounded internal screen and the f99v reversal. Different selected comparisons can show a frequent ordering while a single counterexample defeats a universal rule. |
| r71 and r76 | F01, F15–16 | Sheet attribution, page choice and locating a specific partner have different targets. Physical structure found all twelve same-sheet directed faces in five choices, using a score that favours the same sheet. It found zero of 64 cross-sheet targets at that budget. |
| r367–368, r371 and T09 | F13–15 | T09 supplied three groups, scoring 7/64 against 6/64 for pooling. The later exercise concealed four groups and missed all 731 single-output lists. IPR-1 hid relevant writing and ranked locations. The three denominators cannot be combined. |
| r217–218, r269, r378–379 | F08, F13, F15 | A documented resemblance or supplied completion does not identify the historical function of either occurrence. Concealed retrieval still begins with a known positive query. |

The table highlights selected questions. The machine file covers every ID. The five claims receiving bounded updates are T03, T04, T06, T09 and T11. The Missing Fourth contributes a constraint on what a local comparison can show. Its pair-preserving control forces absence of the focal D. No old claim tests this exact configuration. The register does not manufacture a direct match for that result.

## Finding the evidence

[Crosswalk.json](Crosswalk.json) contains the question and claim dictionaries, 17 finding records, and a reverse lookup by study. For example, follow T06 to F08 and F09, inspect those records’ source members, then return to all other questions using those members. A shared source does not supply another independent vote.

The question disposition is the dated audit verdict. The interpretation displays the subsequent reading when supplied, otherwise the original answer and limit. The claim disposition and interpretation preserve the original review judgment and action. Current recoveries, narrower closures and related question IDs remain available. Historical wording and punctuation in the inherited fields are verbatim. For full scope notes, dependencies, measurements and superseded worklists, read the complete saved input roots.

The two compressed source roots in `input/` derive from the v9.0 archive at revision `218bbbdc4b9763941bcfe100d649508e0c13b990`. Both complete JSON objects were compared field by field with the 693-root active Senior v9.2 parent. They agree exactly. The v9.2 scientific view names those same two objects. Earlier candidate metadata remains historical. It has no authority to change the active version or research queue.

The [member inventory](input/observations.json) identifies 28 source tables and records under their original archive paths. [The compact source archive](input/observations.zip) preserves their original uncompressed bytes. Multipart paths designate the joined file. IPR-1 is separately identified by its archive name and member digests. It was completed after the pinned parent. The study register resolves its location.

## Reproduction

Use Python 3 with assertions enabled from this directory. Only the standard library is required. Run `python3 -B audit.py` to check the supplied machine file, inherited fields, reciprocal links, source hashes and numeric observations. In a working copy, run `python3 -B build.py` to regenerate the Crosswalk file, then repeat the audit. Optionally append the path to the uncompressed v9.2 parent JSON to the build command to repeat the parent digest and object comparisons.

The source row digests use UTF-8 compact JSON with sorted keys, no ASCII escaping and no trailing newline. File digests use original bytes. The executable checks reproduce counts and the recorded editorial mapping. Assigning scope and assessing the scientific importance of a correspondence remain judgments.
