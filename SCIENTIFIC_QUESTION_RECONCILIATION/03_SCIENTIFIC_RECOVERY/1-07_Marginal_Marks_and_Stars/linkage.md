# r148 · Which identities did OPEN04 recover?

**A0 recovered the crop pairings. A1 located the page reliably but stopped at exact entry linkage.** The 322 original pairs and the 48 calibration targets count different operations on overlapping material. No centre-state analysis formed part of this calibration.

## The five levels of identification

| Level | Archived evidence | Limit |
|---|---|---|
| Original image region | A0 verified both final DP1 response files, 322 rows each. A shared `image_region_sha256` paired each B3 review ID with one C3 review ID and preserved their annotations. | A crop digest identifies the reviewed image region. The DP1 comparison file lacked canonical manuscript coordinates and textual identifiers. |
| Page side | R1 and R2 agreed on all **48/48** canonical page sides, covering 20 sides. The form separately recorded the official Yale image ID. | This counts agreement on the calibration targets. It cannot place a marker within its page. |
| Visible entry alignment | **44/48** identical visibility labels. Both called 39 clear, four possible and one unaligned. | Agreement includes shared uncertainty. It does not guarantee a single identified text line. |
| Marker position and ordinal | Reviewers recorded the centroid of the whole outer marker envelope. Only **23/48** anchor pairs were within the frozen normalized distance tolerance of 0.005. | A0 lacked a page-local ordinal. A1 did not assign a sequence ordinal. Deterministic geometric ranking by y then x was deferred until completion of the full phase, which never opened. A neutral target ID carries no such rank. |
| Exact transcription locus | A1 requested one candidate IVTFF locus and its Step 4A ordinary-line link. **15/48** agreed on the required combination. Only **12/48** met every unique-use condition. | The 15 comprised 12 clear starts, two possible starts and one shared unaligned case. The latter three cannot supply usable unique links. The full crop-to-text table remains unavailable. |

The visibility breakdown above is a retrospective count of saved calibration flags. Neither the 12 usable rows nor the 48 calibration rows constitute an independent validation set. Geometric placement, manuscript reading order and text-record order are separate questions.

## Frozen calibration decision

The two masked reviewers worked in separate orders without the prior labels. They assessed visible entry alignment using the whole marker, with no classification of the inner centre. The 48 deliberately included **all 14** prior discordant or nonclear cases and 34 hash-selected cases previously judged clear by both DP1 reviewers. This was a stress test. Its rates should not be extrapolated to all 322 markers.

| Check | Prior clear / 34 | Challenge / 14 | All / 48 | Required | Result |
|---|---:|---:|---:|---:|---|
| Page agreement | 34 | 14 | 48 | ≥46 | Pass |
| Visibility agreement | 33 | 11 | 44 | ≥44 | Pass |
| Agreement tuple | 10 | 5 | 15 | ≥44 | Fail |
| Usable unique link | 10 | 2 | 12 | ≥41 | Fail |
| Hard conflicts, frozen engine | 7 | 3 | 10 | ≤2 | Fail |

Both returned 48/48 records. Source identity failures and forbidden-field or morphology events were both zero, as required. R1 called 42 mappings unique and R2 called 43 unique individually. The joint criteria required more.

- **Agreement tuple.** Same identified page and Yale object, anchors within tolerance and identical visibility. Clear or possible starts needed the same nonblank IVTFF locus and compatible Step 4A status. Shared unaligned cases required blank locus fields. Unresolved cases could not count.
- **Usable unique link.** Both clear, same identified object and page, anchors within tolerance, same single IVTFF locus and exact Step 4A line, each classified unique with high or medium confidence.
- **Recorded discrepancy.** The frozen engine counted nonblank unequal locus fields even on ambiguous cases. Applying the written ambiguity exemption in the archived sensitivity gave **6/48** conflicts instead of 10. Both exceed two. The original decision is unchanged.
- **Recorded diagnostic.** Ignoring only the anchor tolerance raised tuple agreement to 30/48 and usable linkage to 26/48. Even those values miss their gates. Coordinate placement alone cannot account for the shortfall.

Preserve `STOP_CALIBRATION_REMAINING_274_SEALED_A2_SEALED` and **CLOSED-15**. The A0 hold remains `HOLD_322_MARKER_PAGE_ORDINAL_TEXT_ENTRY_CROSSWALK_NOT_PREVIOUSLY_CREATED`. The other **274 remained sealed**. No A2 causal comparison was scored. These are limits on the linkage procedure. No result about star function follows.

## Two different procedures

**RS0** associated a star annotation in the ZL3b-n comment stream with the following IVTFF locus, separately reading the paragraph flag. It could distinguish visible entry starts from paragraph starts. It supplied no missing correspondence between the original DP1 crop identities and the specific text positions.

**OPEN04-B0** concerned registration for a separate visual-unit experiment. The preserved closeout reports 84 confidently located events among 120, 16 ambiguous ordinary-line targets and 20 unlocatable structured-register targets, with no substitutions. Keep **CLOSED-14** and `STOP_CURRENT_B0_PATH_COORDINATE_INFRASTRUCTURE_EXCEEDED_SMALL_EXPERIMENT_SCOPE_NO_TOKENIZATION_INFERENCE`. CR1 was frozen but never activated. No independent locator returns, morphology annotation, competing tokenization or scientific scores followed.

The 16 September loss register supersedes the August preservation description for custody. It records loss of the executed B0 coordinate-locator v0.2.2 bundle, the unactivated CR1 core and transfer bundles, and their checksum manifest. The B0 totals survive in the closeout. No missing CR1 observations are implied.

## Verification

- A0 v0.2.1 source-clearance report and `open04_programme_a_crosswalk_feasibility_closeout_v0_2_1` → A0_source_recovery. A1 v0.2 frozen preregistration → metric_definitions, calibration and output schema. No reserved roster inspection.
- A1.1 v0.2.1 stop ZIP → gate evaluation, pairwise audit, exact response CSVs and post-result implementation addendum. The response hashes agree with the separate R1 and R2 returns. [check_linkage.py](check_linkage.py) reads only the completed calibration ZIP via `python3 check_linkage.py A1.zip`. It totals existing flags without matching, rescoring or adjudication.
- B0 scope-control closeout report and `OPEN04_B0_CR1_ARTIFACT_LOSS_REGISTER_v0.1.json`. Corpus roots `open04_b0_scope_control_closeout_v0_1` and `rs0_recipe_stars_visible_entry_paragraph_crosswalk_v0_1`. See dependency M03 for scope.
