# L06-XTR1 · Do alternate transcriptions preserve exact echoes?

**Scientific Recovery 1-02 · 13 December 2026 · Author review · v8.8.48, r242**

**STRONG under the frozen rule.** Both primary transcriptions retained the original ZL classification on the same 70 of 76 lines. Three lines changed under both readings and three changed under just one. The Currier A excess of exact echoes persisted, although its size fell by 7.69 to 12.45 percentage points.

The frozen Step4B family contains 29 surface forms with a single parse occupying slots 0, 1, 3, 8 and 10. A line is **EXACT-ECHO** when all its projected family occurrences have identical normalized forms. Any difference makes it **VARIED-MEMBER**. Each line counts once, including lines with more than two occurrences.

## Agreement with ZL

| Reading | Overall | Currier A | Currier B | Exact A | Exact B | D_echo | Change |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZL reference | — | — | — | 9/13 | 11/63 | +0.517705 | — |
| RF1b-er | 71/76 (93.42%) | 12/13 (92.31%) | 59/63 (93.65%) | 8/13 | 11/63 | +0.440781 | −0.076923 |
| IT2a-n | 72/76 (94.74%) | 12/13 (92.31%) | 60/63 (95.24%) | 8/13 | 14/63 | +0.393162 | −0.124542 |
| RF1b-e · sensitivity only | 71/76 (93.42%) | 12/13 (92.31%) | 59/63 (93.65%) | 8/13 | 11/63 | +0.440781 | −0.076923 |

D_echo is the raw exact-echo proportion in A minus that in B. Changes use unrounded proportions. The historical MC1 and POS1 position-controlled results remain unchanged. This comparison measures classification stability only.

**Frozen decision.** STRONG requires both primaries to reach 90% overall and 80% separately in A and B, with positive D_echo. Both passed every requirement. Otherwise PARTIAL requires one primary to meet those cutoffs or both to retain positive D_echo with at least 75% overall agreement. The remaining outcome is TRANSCRIPTION_SENSITIVE, also applicable if mapping failure materially reduces coverage. All 163 occurrences on all 76 lines scored in each source. No line or occurrence was unscorable.

## Transition matrices

Each row starts with a ZL classification. Cells count lines. The [complete matrices](L06-XTR1_transitions.csv) also separate A and B and include sensitivity results.

| Primary | ZL class | Alternate exact | Alternate varied | Unscorable |
|---|---|---:|---:|---:|
| RF1b-er | Exact | 17 | **3** | 0 |
| RF1b-er | Varied | **2** | 54 | 0 |
| IT2a-n | Exact | 19 | **1** | 0 |
| IT2a-n | Varied | **3** | 53 | 0 |

## All six affected lines

Each entry shows the normalized spans in frozen order. Bold indicates a change of class from ZL. RF1b-e reproduces the RF1b-er classifications on all 76 lines.

| Locus | Currier | ZL | RF1b-er | IT2a-n |
|---|:---:|---|---|---|
| f36v.2 | A | qotor · qotor | **qotar · qotor** | **qotar · qotor** |
| f77v.39 | B | qokal · qokal · qotal | **qokal · qokal · qokal** | **qokal · qokal · qokal** |
| f82r.5 | B | qokal · qokal | **qokal · qotal** | qokal · qokal |
| f86v6.5 | B | qokar · qotar | qokar · qotar | **qokar · qokar** |
| f104r.34 | B | qokal · qokal | **qotal · qokal** | qokal · qokal |
| f115r.16 | B | qotar · qotor | **qotor · qotor** | **qotor · qotor** |

**Why the effect shrinks.** Just one A line, f36v.2, lowers the A rate by 1/13. In B, RF1b-er loses two echoes and gains two, leaving 11/63 despite four changed classifications. IT2a-n gains three B echoes and loses none, reducing the contrast by a further 3/63.

**What remains unresolved.** Agreement on a class can conceal spelling changes. At f66v.10, ZL gives qokor · dokal, RF1b-er gives qokys · dokal and IT2a-n gives qokyr · dakar. All three count as varied. These readings cannot determine historical character identity, graphical grouping or token boundaries. They supply no independent manuscript replication, mechanism or generalization to other families.

## Measurement and replay

The unmodified archived executor uses the original ZL tokens as its continuous character reference. It removes the specified markup and separators and retains lowercase alphabetic characters. Unit-cost global edit alignment resolves ties in diagonal, deletion, insertion order. Boundary insertions attach to the following reference character, trailing insertions to the previous one. The normalized whole-line distance divides edit count by the longer normalized length. The gate is ≤0.10. Maximum distances were 0.04444 (RF1b-er), 0.08889 (IT2a-n) and 0.08889 (RF1b-e). No ordinal matching, manual repair, family reselection, significance test or alphabet crosswalk was used. GC2a-n remains deferred.

- [Occurrence crosswalk](L06-XTR1_occurrences.csv) contains 163 rows. Each has all three projections. Offsets are zero-based and end-exclusive within the corresponding normalized line. ZL token positions are one-based locators only.
- [Line classifications](L06-XTR1_lines.csv) contains 76 rows with normalized lines, ordered forms, transitions and edit distances. Blank reason fields mean scorable.
- [Source summaries](L06-XTR1_summary.csv) and [native executor output](L06-XTR1_native.json) give the numerical results and unchanged frozen verdict.
- [Source manifest](source_manifest.json) identifies the inputs, source records and output hashes. The [replay script](run_L06_XTR1.py) verifies the archive, runs its original executor and exports all rows through the same projection functions.

Run with Python 3.10+ and the original bank ZIP and project pack. Optional Step4A and Step4B arguments repeat the direct source checks.

```sh
python run_L06_XTR1.py VOYNICH_L06_TREASURE_CHEST_BANK_v0.1.zip voynich_transliteration_corpus_pack_v1.txt --out replay
```

[Recovery 1-02](../../02_RELEASE_CANDIDATE/v8.8.48/Scientific_Recovery_List.json#L30-L40) · [Question r242](../../02_RELEASE_CANDIDATE/v8.8.48/Voynich_v8.8.48_Question_Register.html#L2003-L2011) · [Reconciliation B07](../../02_RELEASE_CANDIDATE/v8.8.48/Downstream_Conclusions.json#L874-L886)

The L06 lineage and active corpus are unchanged pending author review.
