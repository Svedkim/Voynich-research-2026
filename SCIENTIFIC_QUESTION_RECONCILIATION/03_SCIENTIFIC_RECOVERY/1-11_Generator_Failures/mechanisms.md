# What the later mechanism studies added

Step 4D asked whether simulated text reproduced a joint profile. Stage 6 asked whether particular document relationships could be recovered. GM1 and MU1 tested predictions about the direction of local dependence. MGML1 built several of those findings into its development requirements. Counting them together as independent rejections of historical mechanisms would double-count evidence and mix different questions.

## Stage 6 · Does the proposed record structure carry an extra signal?

**CLOSED-02.** The visual register of 30 intended places per zodiac sign, 300 across the surviving set, remains supported. The independent-label prediction was materially weakened. The larger distributed-record prediction was substantially demoted after failed replication. Neither earned positive Stage 6 credit.

| Test | Saved comparison | Decision |
|---|---|---|
| 6Z-H1 · outer versus inner | ZL character n-gram balanced accuracy 0.45197 against 0.570 required. Length alone 0.53470. Margin −0.08272 against +0.030 required. Only 1/6 scored signs above chance. | Deterministic stop. No full permutation test. The 1.0 used for multiple-testing closure was a placeholder. |
| 6Z-H2 · exact ordinal | Score 0.50273 vs 0.550 required. 4/8 signs above chance. Rotation p = 0.41846. | Discovery negative. |
| 6Z-H3 · clockwise neighbor | Score 0.52844 vs 0.550 required. 6/8 above chance and +0.05689 over length. Permutation p = 0.20659. | Directional consistency alone was insufficient. Discovery negative. |
| 6E-H1 · paragraph to page | Gain in mean reciprocal rank (MRR) over local repertoire in discovery +0.35958 (0.75607 vs 0.39649). One-shot replication **−0.03015** (0.52776 vs 0.55791). | Discovery promoted. Replication failed. |
| 6E-H2 · reconstruct masked interior line | Paragraph-context MRR 0.32945 vs immediate neighbors 0.32283 and length alone 0.97429. | Discovery closed. The task strongly favored length. |
| 6E-H3 · distinguish intact page from corruption | Macro AUC 0.51374 vs length 0.54017. Order, allocation and within-line corruptions gave 0.52220, 0.51977 and 0.49926. | Discovery closed for the frozen features and corruptions. |

**Different stages of testing.** Stage 6Z used 240 discovery rows. Its operative pre-feature visual register was v0.5.1 and linkage v0.6.1. Only H2 and H3 completed their 100,000-assignment nulls. No f73 replication result exists. Stage 6E used 46 discovery bifolios. Only H1 reached the four equally weighted replication blocks C-3, F-3, M-3 and T-5. ZL and RF ranks (0.52776 and 0.70224) both exceeded chance (0.29290). The ZL increment over page repertoire missed both its minimum and 80% retention (+0.28767 required). Only one of four blocks improved, against three required, concentrating all positive gain there. RF reads the same material. Above-chance ranking cannot rescue the failed increment.

The historical **Goblin Summa** demotion stands. Local repertoire was a stronger comparator on the replication task. The source of that repertoire remains unknown. Stage 6D portability, 6F adversarial challenge and 6G historical semantics never activated. The fRos confirmation reservation closed unused. These supply no additional negatives. No result settles document function in general.

## From resemblance to directed inheritance

[Recovery 1-06](../1-06_Local_Repertoire_and_Copying/mu_gm.md) gives the accepted populations, controls and original 95% page-cluster intervals. Both tests use strict ZL prose. ED1 here requires a **different** spelling one character edit away. Step 4C uses at most one edit in EVA units, admitting exact matches and treating selected multicharacter groups as single units.

- **GM1 · CLOSED-06.** One-edit pair density into a paragraph start was 0.02050 and out of it 0.02246, both below 0.03014 on 2,186 internal comparison triples. On 411 real boundaries across 118 pages, the primary comparison used the same novel second-line targets and matched source budgets. Coverage from the new first line minus coverage from the old final line was **−0.008639** [−0.019921, +0.002544], against +0.011 required. Preserve `NO_PARAGRAPH_RENEWAL_EVIDENCE`. Discontinuity survives. A state seeded by the first line is unestablished.
- **MU1 · CLOSED-07.** Nearest over farther source advantage on 1,096 targets across 164 pages was +0.017729 in the past (4,738 matched pairs) and +0.022238 in the future (4,227 pairs). Past minus future was **−0.004509** [−0.021418, +0.012233], against +0.020 required. Preserve `NO_CONTROLLED_ED1_MICRO_UPDATE_EVIDENCE`. No reliable reverse preference follows either.

Both primary intervals exclude their stipulated positive magnitude. The tested explanations remain closed. RF, GM1 page-start and MU1 broader transformation extensions supplied no scores. The earlier Stage 8 exact-copy comparison (CLOSED-05) limits a pervasive moderate or strong footprint under its calibration. It leaves weak, selected or differently transformed copying open. November R118 reuses GM1 and MU1.

## MGML1 v0.1 · Could a nested mechanism meet the joint requirements?

**CLOSED-09 · Bounded negative development feasibility.** Phase 0 showed that the interface ran, including after deletion. It demonstrated no payload recovery. Initial scorer discrepancies included 25 ad hoc pairs versus 17 required in Stage 7C. Phase 0.5 restored the baseline procedures, including eventual Stage 7C certification. These checks resolved measurement readiness. They supplied no candidate victory.

Development reused the 3,986-line, 32,052-position scaffold. M2 composed tokens, M3 added block repertoires, M4 a moving window across lines and M5 partial paragraph reorganization. P0 supplied independent hidden categories. P1 added persistence within a line only. No Voynich tokens were imported or mutated. No phrase memory or explicit repetition veto ran.

Four target families covered form and productivity, recurrence, locality and block recognition. Tolerance bands were engineering requirements. Good performance on one could not compensate for another. There were **ten distinct settings** and **468 synthetic corpora**, with 12 replicates per tested cell.

| Development stage | M5 with P1, scalar bands passed | What happened |
|---|---|---|
| Initial · four settings × four models × two payloads, 384 corpora | L1_A 13/15, L2_C 13/15, L3_D 14/15, L4_F 14/15 | At L4_F, M3 overshot exact inventory recognition (0.92383). M4 had almost no previous-line advantage (−0.00039). M5 reached 0.62470 inventory accuracy, +0.03708 previous-line advantage and 1.90820 within/across ratio. |
| Focused grid · 36 corpora | L5_R24 **15/15**, L6_R26 14/15, L7_R28 14/15 | L5 passed the selection block, including direction and monotonicity. |
| Separate development audit · 12 corpora, same selected setting | L5_R24 15/16 with full scorer | Residual adjacency +0.001662 passed [−0.05, +0.02]. Repeat ratio **4.21125** missed [4.5, 7.0]. All other bands passed. |
| Final grid · 36 corpora | L8_T08 14/15, L9_T10 12/15, L10_R27C35 14/15 | L8 missed repeat ratio (4.30373). L9 missed it (4.47642), previous-line advantage (0.05156 vs 0.025–0.050) and within-paragraph coverage (0.19574 vs 0.20–0.30). L10 missed inventory accuracy (0.59366 vs 0.60–0.72). |

**What failed at L5.** The ratio divides adjacent exact repetition within lines by exact recurrence across successive lines on a page. The manuscript benchmark is 5.59228. A retrospective denominator check from `exact_antiverbatim` gives 3,986 lines minus 204 pages = 3,782 joins. The recorded rates correspond to 249/28,066 versus 6/3,782. The narrower Step 4A same-paragraph comparison has 6/3,279. The ratio is separate from the count of repeated five-token types. Calling it “suppression” in the metric does not identify intent.

No setting passed robustly. The historical decision is `STOP_NO_ROBUST_ALL_FAMILY_DEVELOPMENT_CONFIGURATION_EVALUATION_NOT_OPENED_MGML1_PHASE1_CLOSED_UNDER_TESTED_DESIGN`. Component effects within this simulation show how the engineered statistics can move together. They establish neither necessity nor a minimum human-operable mechanism. No sealed evaluation replicates were run. Neither the M6 document-position test nor the M7/P2 structured-payload or reader-recovery test ran. Near matches and unrun arms supply no rescue.

## Source and dependence notes

- Stage 6Z closeout and integrity clarification v0.1.1, Stage 6 complete bundle (6E substantial-demotion and fRos addenda), final synthesis v0.1 and dependency E05. The synthesis supersedes the earlier interim programme status.
- GM1 and MU1 via 1-06 and E08. In `evidence_dependency_graph_v0_21` edges 7–10, Stage 8 informs both tests, which then shape MGML1.
- MGML1 Phase 1 development bundle, tuning closeout JSON and report, selected full-scorer audit and `mgml1_phase1_dev_proto.py`. See also M05, `minimal_goblin_mechanism_ladder_v0_1`, branch review, Phase 0.5 certification and `minimal_goblin_mechanism_status_v5_6`. Targets reuse Step 4 and Stage 7C. Preserve the historical scoring conventions without treating them as fresh manuscript observations.
