# Review coverage and replay

**Senior · 16 December 2026.** The author’s GO released the [preparation plan](../README.md). The review used [main at launch](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-ff1921608f), with the [v9.0 authority](../../../00_AI_NAVIGATION/CURRENT_AUTHORITY/CURRENT_AUTHORITY_v2.0_2026-12-16.json) and the previously verified [approved archive](../../../01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.0.json.zip). The local uncompressed JSON matched the current SHA-256, 8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979.

## Separation and limits

The two joint leads submitted separate registers before seeing the other’s choices. The 41 historical entries and 28 photographic entries include repeated observations and contrasts. No exact same-site discovery arose automatically from intersecting the two initial lists. The leads’ initial f104r cases were different rows. Most productive joins arose from following one pass into the other’s material after exchange. Specialist work on the fork used the older question and Step 4A before learning the exact score roster. The coordinator had seen the previous synthesis. Readers are AI investigators, with shared training and common photographs. These are not independent human palaeographic judgments.

| First record | SHA-256 |
|---|---|
| [Historical](history/Historical.csv) | dfd5236944f92e7278607bb7bc4d94a518e28273e4772998b6c053094bb3aeea |
| [Photographic](photography/Photographic.csv) | 6c5fb2263b5545caa4ede3d0e6b0f3b8c5cc9f5f221dfc579e579c5c268d9969 |
| [Pre-receipt width prediction](Prediction.md) | 8b2b864df6565653c7eddb9f28ac6adadd8694bc8dbdfb853759c648c3ddd2e8 |

The width forecast was logged locally before the coordinator received the image measurement. The reader was tasked separately without the expected direction. There was no external timestamp or complete isolation. One counting correction applies throughout. The original note calls okeeody six letters. It has seven EVA characters. The correction leaves both order predictions unchanged.

## What was examined

- [Root index screen](RootScreen.csv), [questions](QuestionScreen.csv), [all claim witnesses](ClaimScreen.csv). These cover 675 roots, 398 questions and 56 claim IDs checked against the independent assessment. The literal searches were retrospective navigation checks on selected focal strings. A blank field can miss a different spelling, a grouped reference or a roster stored outside the JSON. None of these screens means that all original files were read. No exact f90v1.3–5 reference was found by that search in the JSON, although those loci occur in the native evidence.
- The leads traced selected content through the earlier v8.8.50 corpus, the inactive registry, Step 4A–C, Step 5A–B, BND, MECH, L06, the December recoveries, the star studies, and the v9.0 synthesis. Principal scientific view sections were CV-03, 06, 07 and 13–15. The [claim links](ClaimScreen.csv) and review relate especially to H01, T06, R01 and the limits on T07. Z07 concerns a different zodiac population. A recipe star and a zodiac star contribute no mutual replication merely by both being stars.
- [Selected dependency edges](Dependencies.csv) come from the 97-node, 134-edge historical graph. BND6 reuses OPEN and STOP scores. MECH1-T1 reuses BND3 and BND4-O. RS1 uses the assignment framework of RS0. Compare these routes once per observation. The old records supply controls and effect sizes. The images add physical placement.
- [Historical coverage](history/History.md), [archival leads](edges/Archival.md), [photo coverage](photography/Images.md), [joint decisions](Connections.csv), [first critique](critique/Critique.md), [second critique](critique/Stem_check.md). The final [RS1 verification](photography/Roster.md) supersedes the provisional matching arithmetic in the exchange and critique. The [scaled measurements](stems/Exploration.md) supplement the first distance check. The original adverse and inconclusive decisions are retained.
- [Native plate manifest](plates/Manifest.csv) gives source identity, pixel bounds, and hashes. The plate files were compared to the corresponding decoded source pixels. Coordinates start at upper left. Width and height exclude the far edge. Numerical names refer to Yale image IDs. Original TIFFs are held under Dropbox /Voynich 2/30_SOURCE_MATERIAL/YALE_MS408_HIGHRES/02_EXTRACTED_IMAGES. Pages K and L are the source uploads linked in [Images.md](photography/Images.md). They contain JPEG data. Further [fork images](stems/photos.csv) and [width details](stems/Width.md) retain their own manifests. Views of the same ink share provenance.

No new model was trained. No whole-manuscript photographic census, comprehensive priority claim, comparison of model generations, new semantic reading or relabeling of primary evidence is implied. The f1v chain, aggregate-only plant associations and the unexecuted normalized-phrase replication remain leads or limits, not corroborations.

## Replay

Use Python 3.10 or later. The text scripts run on the supplied project 01 Step 4A lines v0.6, 02 Step 4B types v0.7 and 04 transliteration corpus pack v1. Preserve original file bytes. For edges.py use the numbered names specified in the script. Step 5B v1.3 coordinates are a separate derived proxy. Only the physical source images supplied the new widths.

```sh
python Scope.py "$V9_JSON" "$OUT"
python Resumptions.py "$STEP4A" "$PACK" "$OUT"
python edges/edges.py "$PROJECT_SOURCES" "$OUT"
python photography/check_roster.py "$RS1_ZIP" "$STEP4A" "$STEP4B" "$PACK"
```

For stem measurement use [measure.py](stems/measure.py) with Pillow and the source directory, in an empty output folder. Its hand-set windows are disclosed. For BND records use the [native source manifest](history/archives.csv), [recovery targets](history/targets.csv), [paired ranks](history/same_line.csv), and exact archive row citations in [Stem.md](history/Stem.md) and [Exchange.md](history/Exchange.md). For RS1 see [Roster.md](photography/Roster.md) and the [replay output](photography/Verification.txt). The original archives remain at their source locations.
