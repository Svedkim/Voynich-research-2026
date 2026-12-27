# f90v1.4–5 · The same space receives a different interruption number

**Prompted joint review.** The two lines contribute all of the positive movement on the only positive bifolio in the MECH1-T1 primary comparison. Their shared reading sy has identical model scores and ranks on both lines. The rank difference between the lines comes from comparing different forms at position 7.

## Which position stays constant?

On Yale 1006237, crop x=280, y=855, 2250 × 336 px, the upper sy and lower sy sit between the same oblique blue left branch and nearly vertical dark central stroke. Approximate crop locations are x=1420–1480, y=97–190 and x=1440–1500, y=178–242. The upper descender approaches the lower group, so the boxes are location guides only. A green leaf tip enters the lower line before okeeody. To the right of the central stroke .4 has a small mark read s. The corresponding space on .5 appears empty before the next oblique branch. Both lines resume farther right with olcheey. The outlines support continuity of the space. They cannot establish sign identity or the order in which ink and pigment were applied.

| Strict ZL ordinal | f90v1.4 | f90v1.5 |
|---|---|---|
| #5 before first break | cheody | yty |
| #6 between breaks 1 and 2 | **sy** | okeeody |
| #7 between breaks 2 and 3 | s | **sy** |
| #8 after break 3 | olcheey | olcheey |

Both strict lines have ten groups and breaks after 5, 6 and 7. The additional writing before the left branch on .5 is balanced by the absent group to the right of the central stroke. Thus the same break numbers can describe different physical obstacles. Even the final recorded break can span more than one stroke.

**An important qualification.** ZL3b, RF1b extended and reduced, and IT2a all read sy at #6 then #7. IT has an ordinary separator before okeeody on .5. Consequently sy is between the first two recorded breaks on both IT lines, though its token number changes. In contrast, GC2a prints T9 then s9. A common EVA reading does not establish identical construction. Phase B retained .5 in all six ZL/RF views of BND1, BND3 and BND4-S. Those views never tested the IT omission. The nearby .2 already has sy at #5 before its first break, which cautions against an exclusive tie to this space.

## The scores and controls

All numbers below are historical model outputs. A superiority of 1 means beating both controls, and 0 means beating neither. In each row the two controls come from f90r1.7 and f90r1.8 in that order. Values are rounded to six decimals.

| Position of sy | OPEN test and raw score | STOP test and raw score | Controls | OPEN scores | STOP scores |
|---|---|---|---|---|---|
| .4 #6 | BND3 .233966 | BND4-S before break 2 .954243 | qokol, qokeey | .535872, .534713 | .155387, .053826 |
| .5 #7 | BND4-O after break 2 .233966 | BND4-S before break 3 .954243 | oteey, qodar | .395663, .542030 | .101018, .127048 |

The OPEN scorer uses the same token hash and folds for both sy occurrences. The raw values coincide at full stored precision and both ranks stay OPEN 0, STOP 1. Agreement of the model scores adds no independent evidence about the handwriting.

**BND6** compares only #6 with #6. It assigns sy on .4 and okeeody on .5 the same STOP-minus-OPEN margin of +1. Yet the raw STOP score of okeeody is .161198, only .005811 above the stronger control. Its OPEN score is .313361. Reading the two +1 margins as two observations of sy would be an error. BND2 also uses #6 only, with paragraph START scores .038827 and .188094 and both ranks 0. BND1 and MECH1-T2 use #5, cheody and yty, with STOP scores .234218 and .637264 and both ranks 1. T2 records preceding character masses 23 and 20.

**MECH1-T1** averages OPEN ranks at #7 and #8 and subtracts #6. On both lines the realized remaining run at #6 is zero groups and the mean after the later targets is one. That proxy cannot tell which obstacle was crossed.

| Line | #6 OPEN | #7 OPEN | #8 OPEN | Later mean minus first |
|---|---:|---:|---:|---:|
| .3 | 1 | 1 | 1 | 0 |
| .4 | 0 | 1 | .5 | +.75 |
| .5 | 0 | 0 | .5 | +.25 |

On .4 the lone s receives .635207 at #7. On .5 the same ordinal contains sy with .233966. Their controls are identical. At #8 both olcheey receive .500829. The three rows above constitute O-1, mean +⅓. Across the 19 primary lines the other seven bifolios are four negative and three tied. This local geometry helps interpret the only positive block. It cannot explain the entire inconclusive test, distinguish a writing mechanism or justify changing a frozen rule.

## Prior coverage and exact sources

The historical studies explicitly scored .5. The earlier 1-05 recovery records those ranks in same_line.csv rows 30–33 and 81–84. I found no prior local identification of the same branch pair in the v9.0 corpus, examined recovery narratives or native study notes. This is a bounded negative search. The independent historical register A2 rows 27–29 flagged the missing IT break before the current image exchange. The crop-based alignment was prompted later. No original register was changed.

- Step 4A v0.6 JSONL rows 2611–2612 and 2629–2632. Transcription pack v1 lines 6010–6013, 12591–12594, 18213–18216, 24003–24006, 29503–29506.
- Dropbox Voynich Manuscript, 02_CORE_RESEARCH_LINEAGES/03_BOUNDARY_AND_POSITION/BND_LO, native v0.1 execution bundles. BND1 target_scores 286–287, BND2 target_scores 279–280, BND3 LO1_target_results 163–164 and LO1_external_row_scores 436, 438, 644. BND4O target_scores 31–34 and mapping_scores 106–107. BND4S target_scores 47–50 and mapping_scores 157–164. BND6 target_precedence_scores 17–18, LO1_mapping_scores 55–58. Row 1 is the header.
- The same lineage root under 04_NOTATION_AND_MECHANISM/MECH/MECH1, T1 and T2 v0.1 execution bundles. MECH1_T1_line_results rows 22–24 and all primary-flagged rows for the bifolio check. MECH1_T2_event_scores 304–305. Phase B v0.4.1 worker JSON retained_ids.
- GitHub Svedkim/Voynich-Research at 58457fb8bc81d07dc5e380004c70bd2b0c7d1585, SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness, archives.csv and same_line.csv. Replayed the supplied overlap check against hash-verified archives, with identical paired rows.
