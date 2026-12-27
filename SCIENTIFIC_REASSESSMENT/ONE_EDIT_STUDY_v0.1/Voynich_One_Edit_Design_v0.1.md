# When does one character matter?

**Voynich · Systematic investigation of 25,140 spelling pairs · Design v0.1 · 20 December 2026**

**Proposal for review. No pilot or execution has begun.** This document gives no authority to run a study. It leaves Senior v9.0, the original spellings and the separate Option A investigation unchanged.

[Completed Small Changes study](../SMALL_CHANGES_v0.1/README.md) · [Pattern Atlas](../PATTERN_ATLAS_v9.0/README.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md)

## The question

Can evidence from surrounding writing distinguish three relationships when the forms are only one character apart?

| Example for a reader | Relationship to recover | What would be misleading? |
| --- | --- | --- |
| colour / color | Two written forms of the same word in the same grammatical form | An editor or region can favour one spelling. |
| apple / apples | One word in two grammatical forms | Singular and plural can have different neighbours. |
| horse / house | Different words, both nouns | Both can follow “the” and occur on a farm. |

The examples illustrate the labels. They are excluded from evaluation. A word can refer to different things on different occasions. Our strongest possible result is a resemblance to a relationship observed in readable writing. Shared meaning, reference, copying and the origin of the manuscript remain open.

**The decisive challenge.** Learn from one form on other sheets. Can that knowledge help recover a hidden group near its proposed partner more often than borrowing from a comparable wrong partner? Separately ask whether a recurring edit helps place the two supplied forms. A rule can predict the choice without making the two forms interchangeable.

### How we would read a result

| What succeeds on unseen material? | Strongest justified interpretation |
| --- | --- |
| Placement alone | A cue helps choose a form. The cue could be a local writing habit. |
| Borrowing improves prediction, but equally so for unrelated neighbours | A common context or topic can explain the gain. |
| The partner beats both alternatives and readable controls distinguish related from unrelated forms | Shared use is plausible within that tested class. |
| The above plus reliable spelling versus inflection separation | A resemblance to one kind of known variation, subject to the independent individual-call checks below. |
| Same-form or known positive controls fail, or support runs out | The method could not resolve the question. Preserve both readings. |

The unit of coverage is a spelling pair. The unit of a scientific claim may have to be a whole class of changes. A complete ledger can contain many unresolved rows.

## Why this test is needed

- The Atlas catalogued the pairs and tested five named contrasts. It also found English final s in shuffled text. A productive ending alone is weak evidence.
- In [Small Changes](../SMALL_CHANGES_v0.1/README.md) nearby cues placed an initial q in 70.1% of paired choices but an internal extra e in 50.7%. A deliberately imposed rule broke 32 of 77 exact triple matches. Those losses demonstrate sensitivity under that rule.
- In Underlying Identity the same-spelling comparison itself was inconclusive. The four English extracts supplied just 22–26 matched number challenges each. Two historical Greek extracts supplied zero strict abbreviation challenges. See the [reassessment, pp. 16–17](../2026-12-20_COMPREHENSIVE_REASSESSMENT/README.md) and the separately held author archive, Voynich_Underlying_Identity_Evidence_v1.0.zip, especially external/README.md. No private archive is needed to reconstruct the pair inventory.
- [Option B v0.3](../OPTION_B_v0.3/RESULTS/README.md) tested a synthetic book detector. Its ranking advantage and failure at a fixed cutoff are distinct. The proposed study scores pairs and includes a separate decision on whether it can identify individual examples.

## Order of work and stops

| Future stage | Access and deliverables | Stop |
| --- | --- | --- |
| 1 · Control feasibility | Known writing only. Check access, annotation, source independence, natural class support, matching losses and costs. Develop on the previously used examples. Freeze extraction rules, code, sources, masking and random streams. | Return a feasibility report before any blind evaluation. No Voynich scoring or new pair enumeration. |
| 2 · Blind controls | Score held-out writing systems, synthetic interventions and counterexamples. Seal predictions before the evaluator reads the labels. Report eligibility, errors, uncertainty and failed comparisons. | Return to the author even on success. No automatic manuscript run. |
| 3 · Manuscript | Only after separate approval and a successful relevant control gate. Reconcile every edge, issue the full ledger, run only supported comparisons and preserve all abstentions. | Author review. No automatic merging, rewriting, promotion or further study. |

All minima and cutoffs below are proposed decision rules. They are deliberately specified before a feasibility count. If they prove unrealistic, publish the shortfall and a new proposal. Never lower a threshold on a revealed test set.

## 1 · Known writing comes first

**Two natural panels.** Use the pinned [Reference Corpus of Middle High German, ReM 2.1](https://zenodo.org/records/13982324) in Latin script and [PapyGreek Treebanks 2.04](https://zenodo.org/records/7157692) in Greek script as proposed sources. The first supplies diplomatic writing and linguistic annotation. The second supplies annotated documentary papyri. These are candidates. No access test, usable class count or claim of sufficient coverage is implied. Confirm permitted use, text layers, witness IDs, editorial interventions and morphological alignment before adoption. Exclude missing original forms, supplied restorations and one-to-many token alignments from the main labels. Record each loss. A different edition or an additional corpus requires a documented revision before blind scoring.

Use the source spelling and a fixed, documented Unicode NFC rendering. Never let the scorer see editorial normalization, inflection tags, genre names, lemma identifiers or the contents of matching strata defined from the answers. Pass only opaque group IDs for permitted layout or source strata. Preserve distinctions including case and diacritics. Count Unicode code points in the main comparison, with a grapheme-cluster sensitivity. Restrict each main pair to one insertion, deletion or substitution. Reject changes created solely by export markup. Keep native units visible. A Latin letter, Greek character and EVA character need not encode equivalent units.

Two reviewers independently annotate actual occurrences from the edition and grammatical record, blind to the method's scores. Give each lexeme a stable source ID. A third adjudicates with a written reason. Publish agreement, unresolved cases and exclusions. A shared dictionary headword alone is insufficient.

| Key | Required reading in the source | Examples to withhold from this class |
| --- | --- | --- |
| S · spelling | Same lexeme, part of speech and complete inflectional feature bundle. Independent editorial or philological evidence of spelling variation. | Abbreviation, uncertain expansion, obvious error or merely different case styling |
| I · inflection | Same lexeme and part of speech, different attested inflectional features. Verify the written contrast belongs to the grammatical distinction. | Derivations, forms changed in spelling and grammar together, unresolved syncretism |
| U · unrelated | Distinct lexemes without the proposed relationship. Include hard negatives sharing part of speech and subject matter. | Uncertain derivational relation, unreviewed homographs |
| M · mixed or uncertain | Ambiguous analysis, conflicting uses, mixed causes, uncertain readings or disagreement | Retain in the audit and report abstentions separately. Never convert to U. |

Assign a pair label only if the relevant occurrences of each endpoint have a consistent adjudicated analysis across the panel. Audit every use of sampled endpoints. Keep mixed pairs out of the clean calibration sample and show how often the procedure would have made a confident call on them. Label custodians can see the originals. The scoring code receives anonymous character identities with consistent equality within each panel, text order and approved layout metadata. Hide names, dictionary analyses, normalized forms, labels and source keys. Record procedural limitations and any shared access.

**Held-out material.** Use the older English samples and Codex Sinaiticus excerpts only for development and historical stress checks. Group duplicate editions, parallel passages, fragments of the same witness and close copies together before splitting. For each natural system assign intact source groups to five balanced folds by decreasing size, ties by stable ID, next group to the smallest fold. Keep the original groups together. A small source with no usable page division counts as one page. Use original line or sentence breaks, documented before analysis. Never join documents to manufacture a context.

Test two views separately. The native view keeps the source layout. The size-matched view maps disjoint 32,052-group samples in frozen source order to the archived 50-sheet line and drawing stencil, preserving document breaks. Use source folds even when the imposed layout splits a source. No match may cross a source boundary. Record incomplete panels without topping them up or duplicating short texts. An effect seen only with more evidence than the Voynich sample earns no manuscript transfer.

**Hard comparisons.** Score the entire graph without labels first. The custodian alone uses the following matching rules on sealed features, without seeing scores, to construct evaluation sets and supply masked training IDs to the automated calibration step. Build S versus U, I versus U and S versus I sets separately. Match cases within writing system and layout on edit kind and zone, part of speech, genre, shorter length within one, both sorted endpoint counts within a factor of two, and both endpoint document counts and one-edit degrees within a factor of two. Include same-topic negatives from the same genre and editorial domain. For every contrast maximize the number of matched pairs of cases, then minimize summed absolute log count and degree ratios plus length difference. Resolve ties by stable IDs. Use each endpoint and each gold lexeme once per contrast, including as a negative. Report unmatched cases, residual imbalance and denominators. Within each system and view, freeze the largest training and evaluation rosters allowed by these rules. Use a deterministic ID order to resolve tied optimal solutions. Check exact edit symbols where feasible. No substitution of easy random words when hard negatives are scarce.

## 2 · Account for all 25,140 pairs

Use the public [Pattern Atlas replay](../PATTERN_ATLAS_v9.0/README.md), fixed at repository revision `7482f3691151384ad2d200c97db92e14c5229bb3`. The following SHA-256 values are from the existing archive record.

| Member | SHA-256 |
| --- | --- |
| inputs/lines.jsonl | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| inputs/folds.json | `f6a5b812062f6a2c01e2bdfa6ada778eb9495e80a137404b1c1614c5169745f3` |
| variants/edits.csv | `940979d4d57593db5a039264aafe8acf9c82c3f56e85730b110e820707835e27` |

The historical inventory covers 8,046 spellings and 32,052 occurrences. Expect 14,385 substitution pairs and 10,755 length-change pairs. Preserve every possible alignment for the 897 pairs with multiple edit sites. Recompute legal sites from the two strings because an inventory can retain only its first alignment. Reconcile the union of independently rediscovered training-fold pairs to the exact set, in both directions. Any discrepancy stops scoring.

Use one stable ID per unordered pair. Put the shorter form first or sort equal lengths by source character ID fixed before masking. Store both directions. Classify the edit as initial, interior, final or whole single-character replacement. For insertions use the extra position in the longer form. If valid alignments span zones, report the ambiguity and omit the pair from zone-specific inference. If all give the same zone, count it once. Uncertain x, conflicting segmentation or insufficient support have their own flags. Never infer A–C from A–B and B–C.

Tag previous exposure separately, including the 1,122 earlier named pairs, their relatives, all earlier e/ee and q cases and known passage witnesses. The 24,018 outside the five named contrasts are not a fresh holdout. Preserve every row, including rare edges. No form, occurrence or sheet becomes an independent replication by belonging to several comparisons.

**Sheet separation.** For each Atlas fold rebuild counts, observed vocabulary, opportunities, competitors and candidate edges using the other four folds. Use the full list only for reconciliation and reporting. Allow no donor or training window on a test sheet. Reuse the original 50 physical sheet assignments. Never cross a drawing, a line ending or an excluded reading. Exclude intervals containing uncertain x from main scoring. Harder checks remove comma-sensitive windows and require agreement at matched loci in IT, reduced RF and split ZL. Show matched and lost coverage. Different readings are correlated. GC needs a separate mapping and remains outside these literal tests.

## 3 · Two measurements, two possible failures

### A. Does the same edit behave predictably elsewhere?

Within an edit rule use the same oriented character change and zone. Pair one occurrence of each endpoint on different lines of the same page in source order, taking the first unused eligible opposite form. Keep both in the same section and hand where recorded. No reuse within an edge. Remove overlapping contexts. Training pairs must belong to other sheet folds and other remainders. Remove training pairs with any target or immediate neighbour equal to a test endpoint or a direct one-edit neighbour of either endpoint. Compute this exclusion from the supplied test pair and training vocabulary. In each comparison use the same observable exclusions in all systems. The custodian later audits lexical overlap and reports a separate sensitivity excluding genuine relatives. Hidden label information cannot change the primary fits. Repeat with the Atlas graphic exclusion as a Voynich sensitivity.

Require at least 20 training choices across five other endpoint-disjoint pairs and five sheets or independent sources per fit. Compare three paired logistic models on identical test cases. Use the difference of the two feature vectors, no intercept and the sum of logistic losses plus twice the squared coefficient norm. Orient the training difference toward the second canonical endpoint. Randomize the display order of the test alternatives. No target length, identity, line character total or answer enters a feature.

1. Position uses ordinal fraction of line and flags for the start and end of an uninterrupted run.
2. Facing characters add previous final and next initial, coded separately.
3. Wider context adds separate first and last characters of the groups two slots away on either side, with missing flags. Features absent in training contribute zero.

Report the facing gain over position and the wider gain over facing in bits per choice, as well as correct placements with half ties. Keep unseen and tied cases. A predictable boundary convention is a result about placement. Do not use it alone as evidence of shared identity.

### B. Does the proposed partner improve a hidden prediction?

For a training pair A and B, test both directions. With A visible on a held-out sheet, cover C in `A X [C]` and in `[C] X A`. Leave the bridge X visible. Use every eligible held-out start with two further uninterrupted groups in the chosen direction. Exclude a bridge equal to either endpoint. Do not filter on the hidden answer. Count answers equal to an endpoint and repeat with these removed as a sensitivity. Run the reverse with B visible. These tasks may share observations and are scored as one pair.

**Training profiles.** Keep sides separate. A donor for W is the second group away from W on the specified side in training, subject to the same breaks and bridge exclusion. Use only one donor per line per W, the earliest eligible position. Apply identical bridge exclusions to all candidate profiles. Derive every quantity, including degree and frequency used to choose D, from that training fold. Restrict training to the target’s broad section or genre and language stratum, using only fixed source metadata. In Voynich use illustration code and Currier group. Treat unknowns as separate categories throughout. If hand metadata are unavailable for a source, mark this and repeat the Voynich comparison without hand matching. Require at least four A donors, four B donors and four decoy donors, each spanning at least two sheets or source groups. Use at least two eligible held-out sites for each endpoint over the rotations and at least two evaluation sheets overall. Report direction-specific shortfalls. For a paired decision retain only common directions and sides with eligible proposed, wrong and same-form donors. No missing profile can be replaced with an empty background and called a tie.

**Wrong partner.** For A receiving information from B, select D among other training forms outside the direct one-edit neighbourhoods of A and B. Match B's first and last characters, length within one, frequency, sheet spread and degree within a factor of two, and distribution across hand and line-position thirds with total variation at most 0.25 each. Use the stratum above. Minimize the sum of absolute log ratios, absolute length difference and the two total variations. Break ties by fixed ID. Keep this rule identical on known and unknown writing. D may itself be related. Only after sealing scores, quantify such contamination in the controls using the true labels and show a sensitivity without those cases. Independently compare same-topic, one-edit U edges through the labelled controls. These are the hard negatives.

**Equal budgets.** Set m to the minimum of half the A profile rounded down, the B and D profile sizes and 20. Require m at least two. From a fixed shuffled order take m A donors for the baseline, the next m A donors for the identical-form check and m each from B and D for the proposed and wrong partners. Use 20 predetermined orders and average the log scores per site. Draw orders separately by training fold, stratum, direction, side, donor and order number. Never select donors using results on the held-out side. No donor may contain a test sheet. Keep training draws fixed across all comparisons at a given site. Repeat symmetrically for B. Report line sharing between donor pools and repeat excluding shared donor lines.

For a training vocabulary plus one unknown category, give every category one pseudocount in the stratum unigram distribution U. Map all unseen answers to unknown. Smooth the one-step distribution of C beside bridge X toward U with weight 20, giving P. With N denoting counts of a target answer among the m donors, use these probabilities.

- Separate baseline for A uses `(N_A + 10 P) / (m + 10)`.
- Augment with partner B, decoy D or second A sample by using `(N_A + N_added + 10 P) / (2m + 10)`.

For each added source record the log base two probability ratio over baseline for the actual answer. Average within site, then side, sheet and direction with equal weights over available levels. Require both endpoint directions, report missing sides and include zero changes. Record exact first guesses, unknowns and the share where neither addition helps. The principal pair score **G** is the mean gain with B minus the gain with D, averaged over directions. Also report raw gain **R** with B over baseline and same-form advantage **H** with second A over D. The decoy comparison cancels the common baseline. A method losing less than the decoy can still harm prediction. Require R and G positive in both directions for a candidate. Require H positive in aggregate at comparable support before interpreting any failures.

## 4 · Can these scores identify known relationships?

Use four locked discrimination tasks. The first asks whether related pairs, balanced equally between S and I, outrank U on G. The next two compare S against U and I against U separately on G. The fourth asks whether S and I can be separated. For this fourth task alone, fit ridge logistic regression on G, R and the two placement gains from A using all four features and no missing-value imputation. Standardize by training means and standard deviations, dropping constant columns. Give each class total weight half the training count. Use an unpenalized intercept and the penalty from A. Learn coefficients on German and test Greek, then reverse. Each label key stays with the custodian. Build both base feature sets and the matching-only shortcut using within-system training folds. For supervised calibration, use only the other writing system’s adjudicated cases as training labels. Do not adapt the model to the held-out distribution or fit a model using manuscript labels. Freeze both sets of feature tables before either automated fit and seal both predictions before the analyst sees either result. Never use word identities, source IDs, gold morphology or edit names as classifier inputs.

**Calibration unit.** One matched pair of labelled cases is one comparison. For the combined test use the mean of the S/U and I/U rates. A higher score for the labelled positive earns one, a tie within 1e−8 earns half, otherwise zero. S is positive in S/I. Score separately in each language and layout. For a matching-only shortcut repeat with training frequency, degree, dispersion, length, edge position and kind as inputs in the same cross-system logistic procedure. Report its result, and the paired improvement over it. No between-language pooling to conceal a failed arm.

**Minimum evidence.** Per contrast, system and view require at least 40 endpoint- and lexeme-disjoint matched comparisons, ten evaluation source groups and no source carrying more than 25% of weight. Require at least 20 same-topic hard negatives for each U comparison. For the combined rate require the component support gates. Give each matched comparison equal weight. Report the proportion of all labelled pairs lost at each filter. If full comparisons cannot be assembled, the corresponding distinction is unsupported. A successful S/U test alone cannot classify ambiguous S/I cases.

**Proposed go criteria.** Decide each distinction and edit class separately. For a pass require at least 65% ranking credit, a lower simultaneous bound above 50%, positive lower bounds for improvement over the shortcut and for the same-form advantage, and a positive mean R for the related class or classes. Check S and I separately in the combined task. Require all conditions in both systems and both views. No subtype decision without all four distinctions passing in the applicable class. For a failed class retain the actual test statistics for audit. If only the related-versus-U gate passes, the ceiling is a shared-use lead with subtype unresolved. Results on natural positives cannot be replaced by simulated success.

**Individual calls require more.** Use a predeclared candidate rule requiring G and R positive in both directions and a mean G of at least 0.03 bits. This proposed floor has no established historical significance. On held-out readable systems require a simultaneous upper bound of at most 10% for calls on U, including the same-topic subset, and a lower bound of at least 30% for recovery of each of S and I. Count unavailable calls on positives as misses in the eligible matched evaluation pool. If the rates cannot be bounded, report aggregate rankings only. Before a subtype call use a fixed 0.50 classification threshold. An exact tie abstains and counts as a miss for labelled recall. For a subtype additionally require agreement of the two frozen cross-system classifiers on Voynich features and at least 70% balanced accuracy on held-out S/I in each view. A score is never a probability of a historical meaning.

**Natural mix check.** Before label inspection, draw a simple random sample of 400 different eligible edges from each readable system and view, or all eligible edges if fewer. Use a separate stream. Reserve sampled endpoints and their known lexemes from the supervised fitting pools for this check. Do not balance the sample by answer. Have the custodian adjudicate all sampled endpoints, retain M cases, include abstentions and show the full denominator, call rate, correct calls, false calls and unknowns. Require at least 40 issued calls and a simultaneous lower precision bound of 80% for any individual lead list. Count unresolvable calls as wrong for this bound. Apply the same screen to subtype calls using exact class agreement. If the natural sample or independent support is insufficient, cap claims at the aggregate level. Precision on a readable system cannot be transported as a probability to Voynich.

### Falsification and variable spelling

- **Positive checks.** Verify same-form transfer at equal donor budgets. In separate copies, split known forms into two noncolliding one-character alternatives either at random or by the preceding ending. Test whether recovery survives. Preserve a zero-dose control and exact reversal.
- **Negative checks.** Include similar-looking unrelated nouns on the same topic, a local generator with an ending rule and no shared-word mechanism, and shuffled writing. Report how often each receives a related call. A strong placement result on the local generator is compatible with the design. A false-link rate exceeding the U limit blocks individual interpretation.
- **Spelling stress.** Separately choose 10%, 25% and 50% of eligible lexemes in frozen random order. Apply either independent 50% alternate spelling or a deterministic spelling conditioned on the previous final character being in a set covering approximately half the training predecessors. Fix that set from training frequencies, most frequent first until reaching half. Append a reserved character only in copies. Do not change breaks or underlying labels. Record affected tokens, exact repeats lost or gained, recovery after reversal, change in placement, G and false links. Never count another spelling as another book. Distinguish tokenization sensitivity in alternate transcriptions from an imposed writing convention.

## 5 · Error control, reporting and release

Use PCG64 with root seed 20261220. Derive a separate stream per study version, stage, source, view, purpose and replicate by taking the first 16 bytes of SHA-256 of their UTF-8 vertical-bar-separated identifiers prefixed by the decimal seed, read as unsigned big-endian. Lock stable IDs, input digests, seeds, environment, label manual and exclusions before scoring. Keep a separate truth key. No replacement draws for poor results.

Before revealing any labels or scores, list every directional bound required for decisions, including all six classes, both systems and both views. Denote the total by K. Use one-sided Bonferroni bounds at 0.05/K. Do not remove unsupported slots to make the remaining checks easier.

For continuous gains and ranking credit, draw independent exponential weights for source groups and matched case blocks. Use the same source weight everywhere a source occurs. Recompute each edge score from the reweighted held-out sites, then re-form each paired comparison before averaging with block weights. Use at least max(20,000, 400 K) common draws for adequate tail resolution. Withhold a gate with degenerate or unstable bootstrap tails. These ranges condition on fitted models and observed corpora.

For binary gates use the following safeguard in addition to the observed rates. First link evaluation cases sharing an endpoint, lexeme or evaluation source. Use independent components as blocks. For a lower bound count a block as successful only if all relevant members succeed. For an upper error bound count any error in the block. Apply one-sided Clopper–Pearson bounds at the same adjusted level, including at zero errors and perfect recovery. For balanced accuracy bound each class recall separately and average the lower bounds. Report both the per-case rates and this conservative block diagnostic. Require both to pass. If independence is implausible, blocks coalesce or even a perfect outcome could not meet a bound, withhold that decision. Check this feasibility algebra before blind scoring. No nominal sample floor guarantees a pass.

For the manuscript use only six main classes, substitution or length change crossed with initial, internal or final. Whole-character and mixed-zone cases remain in the descriptive ledger. Test two aggregate endpoints per class, wider placement gain over facing and G. Average within edge first, then equally across eligible edges. Require at least 20 endpoint-disjoint pairs and ten evaluation sheets per class, and adequate comparable control support. Passing placement alone permits a statement about predictability only. For a transferable shared-use claim require the related-versus-U gate, positive R and G in both directions at class level, positive H and a corrected G result. Any subtype claim also requires both placement models to be estimable. Report a class as outside calibration if its edit class is absent or its endpoint counts, imbalance and sheet spread lie outside the matched control ranges. Tag unsupported edges separately. Use minima and maxima in both passing control systems and both views for those support ranges. A broad pooled result cannot qualify an untested class. Run descriptive counts for all classes, withhold inference in unsupported ones.

Run 1,999 common whole-text rearrangements within page, uninterrupted-run role, length and first and last characters. Shuffle tokens once per stratum for all edges together, rebuild eligibility, matches and scores, and report mobility. Also inspect the looser page-by-role rearrangement. The restrictive comparison conditions on facing characters. A raw facing effect cannot be inferred from that shuffle. Use upper-tail plus-one probabilities with Holm adjustment over all 12 primary slots including unavailable slots at one. If fewer than 20% of contributing positions can move, a null score is undefined or the null distribution is constant, report unresolved. No significance hunting among 25,140 pairs.

Report results with the most frequent endpoint removed, with each sheet removed, and on a deterministic maximal set of endpoint-disjoint pairs selected in seeded order before scores. A change of sign blocks a robust claim. Preserve the unfiltered estimate. No class result is inherited by every member. Even a calibrated individual lead remains descriptive, subject to many opportunities and shared evidence. Publish no discovery list based on uncorrected pair scores.

### Required return

1. A flow table reconciling every original pair, every fold and both directions. For each pair record ID, literal forms, all alignments, exposure, degrees, frequencies, sheet support, availability, scores, matched controls, reading checks, decisions and explicit reasons for abstention.
2. A control report with label sources, agreement, losses, blinded errors, matched shortcut, same-form checks, artificial spelling losses and uncertainty. Include failed and unsupported arms.
3. A masked prediction ledger, reveal key, source references, checksum manifest, code, exceptions and replay instructions. Preserve licensing and private source locations.
4. A short reader showing successes and counterexamples at actual loci. Keep distinct statuses for graphic similarity, predictable choice, calibrated shared use and unresolved subtype.

**Decision now · Design only.** The next possible action is a separately approved control feasibility study. No pilot, pair scan, new Voynich measurement or normalization has been performed for this proposal.
