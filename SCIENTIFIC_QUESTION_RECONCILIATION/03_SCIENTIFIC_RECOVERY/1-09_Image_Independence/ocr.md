# r388 · What the OCR atlas measures

**The atlas localizes readings and records a model's agreement with the assigned Zandbergen–Landini (ZL) passage.** It combines image-derived predictions with reference-assisted alignment. Neither an independent word-boundary accuracy nor an unseen-page recognition rate follows from this score.

## Recovered agreement

| Published population | High ≥0.80 | Partial ≥0.50 and <0.80 | Weak <0.50 | Unlinked | High / all |
|---|---:|---:|---:|---:|---:|
| 6,003 rows, 227 sides or panels | 5,507 | 289 | 103 | 104 | 91.74% |
| 89 ring rows, 21 sides or panels | 40 | 32 | 16 | 1 | 44.94% |

Ring rows are a subset. A record can cover an arc. On f68r3, R24–R26 all link to f68r3.22. All 89 ring directions are labelled manual. This does not independently verify historical reading order. Unlinked rows remain in the totals without an agreement score. The publisher's **94.5% mean per piece** has a different denominator from either row proportion. The release distinguishes 7,064 traced line pieces from 6,003 grouped rows.

## Where the reference enters

1. **Scan and line geometry.** The atlas uses archive.org JPEGs of Yale MS 408. Coordinates refer to those scans. Display coordinates subtract the scan crop origin and multiply by the display scale. Two GPT-5.5 drawings were registered and fitted to ink, clipped to leaf outlines and reconciled with human input. Ryan Allen glyph-map discrepancies prompted review of 108 pages and corrections on 87. Subsequent checks linked pieces to ZL, with further edits. The resulting paths can locate writing. Final path selection was exposed to other annotations. The 3 December assessment's f2r example measures about 153 horizontal scan pixels between traced centreline endpoints. It cannot measure the writer's remaining capacity.
2. **Reading and linkage.** The reader predicts an EVA string for each oriented piece. The publisher reports that the page was withheld from reader training. The pinned methods identify ZL as the reference but do not give a precise ZL file revision or a reproducible training-label and split audit. Direction can use ZL codes, ZL word order, human decisions or reader confidence. Pieces may take a whole ZL line, receive words through alignment or partition against the reading, or receive a reviewer assignment. A silver link can rely on matched neighbors. Ryan and Voynichese word-box hints are documented as nondeciding for this linkage step.
3. **Score.** Compare the reading to the assigned ZL words with spaces removed using one minus edit distance divided by longer string length. A row uses the combined readings and reference text over pieces linked to ZL. Two segmentations with identical unspaced strings receive the same score. Using the reference to orient, match or split the material and then treating agreement as independent evidence for those decisions would be circular. The degree of assistance cannot be subtracted from the published totals.

## Location, linkage and reading

- **f57v.3** · R11 is one manually oriented ring piece, L17. Its silver partition uses zero-based ZL word indices 4–67 inclusive. These 64 fields give 68 unspaced symbols including uncertain readings. The model supplied 81 characters. The 56 edits give **1 − 56/81 = 0.308642**, published as 0.309. This is a segment score. It neither adjudicates the four corresponding positions in earlier work nor supplies a count of historical signs.
- **f102v1.15** · The lower jar's red band has an object box at [486, 2022, 688, 2098] in scan pixels. Keep three readings distinct. ZL records `d?indy`. R18, piece L52, has a gold link and the OCR reading `o` with **zero agreement**. A separate multispectral object record, `#fable4`, proposes `daraiindy` and remains unreviewed. It also notes reverse-side material under the right half. The location is useful for inspection. Neither the link grade nor the object proposal validates the middle signs or provides an independent confirmation of ZL.
- **f102v1.2, .3 and .21** · In the separate 3 December follow-up, R5 and R4 give `okeody` at two illustrated roots. R22 contains that sequence in continuous lower text. The third-group boundary in the paragraph comes from ZL. RF agrees on the labels and Takahashi gives `ykeody` for the first. These are useful locations for inspecting recurrence. Neither a unique referent nor an independent validation of the reading or its division follows. This example concerns different ink from the jar band.

The atlas supports targeted photographic comparison and disagreement review. A claim of independent recognition would need documented holdouts, image-only region and direction decisions, and an independently established reference at the claimed unit and boundary resolution. No such reassessment was undertaken.

## Provenance

The 3 December 2026 Dropbox assessment compared the [28 November atlas](https://github.com/daniilvaino/VoynichManuscriptOCR/tree/b90bd51af3ef5188932f7601a8f18b87f72b1e76) with inspection revision `0d8de7f5223865f5c3fd7ac0a289103722a08b1c` and reported unchanged row, line and object records. The [pinned sources](ocr_sources.csv) include README.md, DATA.md, data/index.json and the named row and mark files. [check_ocr.py](check_ocr.py) sums existing index counters and published ring classifications, checks the named records and recomputes only R11's saved string distance. Run `python3 check_ocr.py ATLAS_DIRECTORY` on that revision. No model or photographic evaluation is involved.
