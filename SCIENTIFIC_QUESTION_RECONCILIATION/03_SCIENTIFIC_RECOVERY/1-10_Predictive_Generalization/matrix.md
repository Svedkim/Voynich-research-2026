# Evidence matrix · What was actually compared?

**Units and sign.** For the November predictor, positive gain means lower log loss for the named model. For neural comparisons, Δ means cross-line loss minus within-line loss, so **positive favors within-line**. Both use bits per scored character (bpc) on different streams. Restoration uses bits per **whole masked spelling**. Profile percentages describe fitted variation. Pooling these quantities or ranking models by losses on different streams would be misleading.

| Question | Model, comparator and target | Eligible population | Strongest surviving observation | Limit |
|---|---|---|---|---|
| Held-out gain | C vs B, next letter or internal space | 72,026 normalized ZL events, 1,337 loci, 58 pages, 15 bifolios, ten quires | +0.014141 bpc with equal sheet weights, +0.007098 with equal event weights | Local history and supplied metadata allowed. No end marker scored. |
| Practical qualification | Same comparison, original paired cluster envelope | Same sheets and whole-quire resampling | [0.00713, 0.02225] clears zero | Lower bound did not clear 0.020. A larger gain is still compatible with this interval. |
| Alternate representation | C vs representation-specific B on admitted text | Clean raw ZL 594 loci, IT 1,316 of the same 1,337 | +0.012930 and +0.014059 bpc | Only IT clears 50%. Refit support, gaps and eligible histories differ. Both use the same ink. |
| Within-role adaptation | C-minus vs B, each role updating its own weights | Same 72,026 primary events | +0.013594 bpc, 96.1% of the equal-sheet point gain | B retains its own cross-role history. The ratio depends on weighting and blend selection. |
| Cross-role sharing | C vs C-minus, shared vs separate evidence | 15 sheets, 68 uninterrupted segments | +0.000548 bpc, 6/15 favor sharing. Separate end leaders differ in 61/68. | Paired interval includes zero. Leaders alone do not measure predictive benefit. |
| Existing classifications | Weighted variance of log multipliers between groups vs total | 146 fitting pages, 349 occupied context–outcome cells. 33 pages in higher-support slice | Currier, hand and section 40.2%, rising to 57.1% on restricted pages. Adding RZ gives 52.8% on all pages. | Overlapping categories, smoothing, position and changing composition. No isolated out-of-sample gain for residuals. |
| Conditional identity | C vs B given continuation | 50,465 interior letters, contribution divided by all events per sheet | +0.010947 bpc. All three primary losing sheets lose on this component. | No separate component interval. Selected failures do not define a validated class. |
| Boundary prediction | C vs B for space vs another letter | 10,112 spaces plus 50,465 continuation letters | −0.000321 bpc on the same additive scale. Onsets separately add +0.003516. | No general result on line completion, physical spacing or native units. |
| Earlier-line access | Official Stage 3 and Grokbot, each against its own within-line control | 69,380 common characters on 15 sheets, 844 new starts separate | Official Δ +0.0383 equal-sheet. Equal-character Δ +0.0427 official and +0.0147 Grokbot. | Common preparation. Training and access differ. No estimate of all information in previous lines. |
| Biological openings | Same two comparisons at positions 2–4 with preceding text | 708 common characters, 243 lines, M-2 and M-5 | Δ −0.0567 Grokbot versus +0.026735 official | Retrospective cuts and only two sheets. No Grokbot character losses for a paired contrast. |
| Distant context | Genuine earlier pair vs local, then vs displaced pair | 2,634 whole groups, 2,630 with donors | −0.001285 bits over local, +0.017344 over substitute | Right context and other page lines available. Donor substitution damages a good baseline. |
| Historical rule | Competing accounts would need distinct predictions about independently defined units | No qualifying independent rule comparison here | Reproducible statistical regularities constrain candidate explanations | Equivalent observable predictions do not identify writer, function, copying or meaning. |

## Which material was held out?

The November experiment reserved 15 physical bifolios during development. The final estimation bank used training and development pages. Later Stage 2B retained the roles of all 50 November sheets and added K-1 and L-1 to training. Grokbot and the masked-group study reused that allocation. Earlier project work had already seen manuscript material. The [saved roster join](check_overlap.py) compares sheet IDs and counts, with no matching of new targets.

| Evaluation view | Pages or panels | Loci or lines | Scored targets |
|---|---:|---:|---:|
| November primary | 58 | 1,337 | 72,026 characters |
| Neural Stage 2B source | 60 | 1,439 | Stage 3 produced 70,232 candidate rows including eight unknowns |
| Shared neural comparison | 60 | 1,399 | 69,380 known characters |
| Distant opening | 54 | 732 | 2,634 masked spellings |

Membership overlap does not imply identical observations. Only the specifically reconciled 708-character comparison used the named biological target verification. Even there, one implementation supplied only aggregate losses for the subgroup. The 15 physical sheets cannot be counted again for each transcription, model, ablation, seed or analysis.
