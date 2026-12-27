# f26r · What the historical scores actually measured

**Joint review after the independent records were frozen.** The s survey and the collision search meet on adjacent groups of the same lines. Their selections share Step 4A and prior knowledge of boundary studies. The detached s is #5. The scored collision is #6. No independent photographic replication follows. The separate B register contains 28 observations on f103r, f104r and f106r. Its f104r observations are visual rows 1, 2, 12 and 15–17. None establishes a position match to A’s f104r.34, and none concerns f26r.

## Four rows on Yale 1006124

- **.7** has s, aiin and two recorded interruptions. The isolated aiin satisfies the visual arrangement but this line starts a paragraph. BND3 excludes paragraph openings. All 22 BND6 cases reused BND3 and BND4-S targets. Among uninterrupted nine-group P0 lines on D-2, only f31v.2 and .9 are available and neither starts a paragraph. Thus .7 also lacks the required same-start controls for BND1, BND2 and BND4-S. No target on .7 occurs in the six checked boundary studies.
- **.8 and .9** both place #6 in the narrowing fork and #7 between the right stem and green foliage. The visual forecast about available space has limited support. In the 930 × 410 crop beginning at (840, 815), the inner outline spacing is about 100 px on .8 and 72 px on .9. For each row use the darkest gray pixel within ±5 px of each manually located inner stroke, then take the median horizontal difference over 13 scanlines. Centers (473,573) at y=200 and (485,557) at y=267 give ranges 97–103 and 68–75 px. These scanlines are repeated measurements of two sites. The forecast specified local body-height normalization. The direction survives if the .9/.8 body-height ratio exceeds .72. That ratio remains unverified. The fork narrows mechanically down the page, so the contrast cannot show form selection caused by space.
- **.10** ends the paragraph. The otal group sits left of the stem. A green leaf tip rises into the interval after cheody and before otal. ZL and RF may be marking that leaf. IT uses a period and GC supplies no interruption there. A claim that otal resumes *across the stem* is unsafe. The crop does not establish a false transcription. Step 4A includes the marker in its descriptive population. Neither .10 nor .7 appears in the checked boundary rosters. Phase B does list .10 at @0 under ZL FAM2, which refers to the beginning of the line, far from otal.

## Archived matched superiority

All positions below are one-based strict ZL. Values compare a target’s model score with position-matched controls. They are not probabilities of a historical function.

| Group | Archived comparison | f26r.8 | f26r.9 |
|---|---|---:|---:|
| #5 s / s | BND1 STOP before first gap | 1 | 1 |
| #6 ok / dy | BND2 paragraph START | .250 | .250 |
| #6 ok / dy | BND3 ordinary OPEN | .625 | .875 |
| #6 ok / dy | BND4-S STOP before second gap | .125 | 1 |
| #6 ok / dy | BND6 STOP minus OPEN | −.500 | +.125 |
| #7 ol / dy | BND4-O OPEN after second gap | .500 | .500 |
| #7 ol / dy | BND4-S STOP before third gap | .625 | 1 |
| #8 ytedy / ykeechy | BND4-O OPEN after third gap | .714 | 1 |

On .9 the two dy groups have **identical raw OPEN scores** (.352550) and **identical raw STOP scores** (.862870). OPEN falls from .875 to .500 solely because the same eight comparison lines supply different control tokens at #6 and #7. Only #6 enters BND6. The second dy is a second physical singleton on the far side of the stem. Extended RF reads dy then @152;y, GC reads 89 then 79. ZL, reduced RF and IT preserve the equality. These are related readings of one pair.

The pair accounts for **one of four** exact repeats across the 752 strict Step 5A interruptions. The complete set, reconstructed from Step 4A JSONL, is f26r.9 #6–7 dy (row 607), f45v.6 #6–7 dy (1096), f75r.13 #3–4 qokedy (1599, inside a fourfold run), and f93v.4 #6–7 chol (2674). The other three retain within-reading equality in extended RF and GC too. These four also count toward the 249 within-row repeats in A3. Step 5A separates them from the 245/27,314 ordinary adjacencies. Neither the two new positions nor the four repeats represent independent replications of their parent totals.

## What this changes

The original **BND6** sign gate failed with 7 positive, 2 negative and 1 tied bifolio. D-2 is one negative (−.1875), comprising .8 and .9 alone. Both have the first two interruptions the collision definition required. The apparent .10 discrepancy cannot explain this sign. In **BND4-O**, D-2 was positive (.59694). Even replacing that entire bifolio’s value by 1 while keeping the other ten fixed would raise .47992 only to .51656, short of .60. This is a bound, not an altered analysis.

**MECH1-T1** included both lines among 19 primary cases. It compared realized remaining groups, averaging the second and third resumptions. The first count is 0 and later mean is 1 for each. The corresponding later-minus-first OPEN rank differences are −.01786 and −.125. On .9 the mean raw score difference relative to controls actually rises by .07338. **MECH1-T2** reused #5 s on both lines with the same .619650 STOP score against preceding character mass 25 vs 24. Neither study independently measured the space within the fork. A narrow pocket followed by a longer open stretch is one reason a later mean can obscure the local geometry. This does not resolve either study.

**Earlier coverage.** Step 4A visual audit and Step 5B manual overlay audit mention f26r at page scale. Step 5B coordinate row 609 counts one logical break and one visual candidate on .10 with line confidence 1.0. Its separate registration check failed to recover token position better than shuffled on 695 events (r46). The 1-05 recovery explicitly preserved the .8/.9 ranks and warned that identical control lines supply different ordinal positions. I found no earlier identification of the leaf-versus-stem question in the sources checked.

## Trace

The GitHub v9.0 revision 58457fb8bc81d07dc5e380004c70bd2b0c7d1585 contains the recovery under SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-05_Boundary_Robustness. See archives.csv, same_line.csv rows 7–10 and 45–48, overlap.md, r111.md. I verified the five BND and Phase B archive hashes against archives.csv and BND6 against its v9 root. Replayed check_overlap.py against the original tables. The native v0.1 target files use header row 1.

| Archive | Table and rows |
|---|---|
| BND1 / BND2 | respective target_scores 58–59 / 57–58 |
| BND3 | LO1_target_results 28–29 |
| BND4O / BND4S | respective target_scores 7–10 / 11–14 |
| BND6 | joint target_precedence_scores 2–3, bifolio_precedence_scores D-2, feasibility closeout reused-data audit |
| MECH1 | T1_line_results 7–8 and T2_event_scores 115–116 in MECH1_T1 and T2 complete execution bundles v0.1, Dropbox 02_CORE_RESEARCH_LINEAGES/04_NOTATION_AND_MECHANISM/MECH/MECH1 |
| Project sources | Step 4A v0.6 JSONL 605–608, Step 5B v1.3 coordinates 606–609, transcription pack v1 ZL 1106–1109, RF 9197–9200 and 14819–14822, GC 20488–20491, IT 26271–26274 |

No rematching, model fitting, score substitution or historical verdict change was performed.
