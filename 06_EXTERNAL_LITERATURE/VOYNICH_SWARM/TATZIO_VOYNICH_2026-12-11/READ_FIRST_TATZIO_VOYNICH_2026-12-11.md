# READ FIRST — Tatzio / Voynich

Acquisition date: 2026-12-11. **External reference only — not merged, not replicated, major methodological caveats.** Senior v8.8.47 remains paused; Junior retains independence. No scientific execution or change of authority authorized.

## Frozen source and acquisition

- Repository: https://github.com/tatzio/voynich
- Latest listed revision checked 2026-12-11: `0308ff7d48ffe0e07064679f98fae251f383940f` (2026-09-20 08:35:05 UTC; update of test-suite results).
- Archive: https://github.com/tatzio/voynich/archive/0308ff7d48ffe0e07064679f98fae251f383940f.zip
- Destination: `/Voynich Manuscript/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/TATZIO_VOYNICH_2026-12-11/`.
- Preserve original ZIP and this index. Extraction optional. Recommended loose files: README.md, NOTICE.md, voynich/NOTES.md, and voynich/results/d3.md, e1.md, e2.md (retain paths or descriptive filenames). No need to duplicate entire archive. Do not execute unreviewed code.
- Upstream: Daniel Bourdeau's `dbourdeau/cyphersolver`, commit `f602841` according to NOTICE. This is a derivative research project, not an independent replication of that upstream work. AI-agent deployment not verified. MIT licence is asserted for original code and documentation; third-party rights separately apply.
- No archive bytes downloaded, hashed or tested in this review. The repository was inspected through the GitHub connector, including selected source-code passages. No new scientific run performed.

## Source navigation

All paths below are under the frozen commit. SHA identifiers are Git blobs, not file SHA-256 or archive integrity checks.

| Path | Inspection / Git blob |
|---|---|
| [README.md](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/README.md) | Read default-branch overview; e0df07ca2f27a73930542a8598449aa158d9d785 |
| [NOTICE.md](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/NOTICE.md) | f7f21a3dd1314d00d5aa8a857d33f19978b62eb5 |
| [d3 report](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/voynich/results/d3.md) | f0b9f8f9e645bf483e65f542a1b0a219419b9be6 |
| [e1 report](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/voynich/results/e1.md) | d1d7f691b9785524df23c76e332c94338c3cf285 |
| [e2 report](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/voynich/results/e2.md) | 277108adda52ebbaafcf363a7130bd93d0435e8a |
| [d3 code](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/voynich/d3_quires.py) | c10330948b0c354b1d63c71a2288788ed7e7005c; selected passages inspected |
| [e1 code](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/voynich/e1_codicology.py) | 46227abca01820ed953b9eec88d13c8c3ef504c8; selected passages inspected |
| [e2 code](https://github.com/tatzio/voynich/blob/0308ff7d48ffe0e07064679f98fae251f383940f/voynich/e2_multimodal.py) | 5610e6406bb17785d0640cc46ae2226b671d7dc6; selected passages inspected |
| voynich/NOTES.md; voynich/SOURCES.md; voynich/results/{b3,d3,e1,e2}.json | Further reading; not inspected in this acquisition review |

## Reported findings (not independently verified)

- Phase D3 hierarchical generator: sectional slot automata, hand-specific transitions, local mutation/repetition, quire vocabulary reinforcement and conjugate-leaf reuse. Reports 37/37 metrics within its own tolerance bands. ZL target 34,116 tokens. MZ peak magnitude 0.2593 vs target 0.2873 ± 0.0287; adjacent Jaccard excess 0.0392 vs 0.0365 ± 0.0037. The former narrowly passes. Reports use deterministic seed 20260919. This is a fitted descriptive benchmark, not independent generative closure.
- E1 compares five transliterations, but battery scores differ: ZL 37/37, RF and IT 36/37, GC and CD 17/37. Different alphabets/coverage limit direct comparisons; same manuscript is not independent replication.
- E1 reports a preferred scribal-campaign order and alternative Q13 nesting; the scores require verification of sheet mapping, order candidates, normalization and selection nulls. They do not establish chronology.
- E1 claims a residual capacity of 1.7842 bits/token, total 7.42 KB and a mathematical refutation of word-for-word encoding. This headline is unsupported by the inspected implementation (see below).
- E2 reports hand/quire-conditioned macro-image excess MI +0.00153 bits/token, p=0.1891. Claims steganography and semantic content are excluded. These are not established by its tested associations or positive controls.

## Directly observed code-level problems

1. **Entropy/capacity value hard-coded.** `voynich/e1_codicology.py` L506–527 sets `h_residual = 1.7842` at L510, without estimating it in this function or supplying a derivation. Latin and Italian entropy comparator values are also literals. Its 6x headline compares conditional residual with Latin unigram entropy, not matched conditional rates. A conditional entropy with potentially message-dependent side information is not a general channel-capacity bound on all encoded content. In-sample sparse bigram plug-in entropy is subject to downward bias. The headline proof cannot be accepted. This is not a claim that no other derivation could exist; none was verified here.
2. **Pseudo-annotations in botanical test.** `voynich/e2_multimodal.py` L220–228 uses MD5 of the folio identifier to assign root, leaf and flower types when the folio is missing from hard-coded maps. These are not observed botanical traits. Count affected cases, remove them, audit actual image annotations and rerun before drawing botanical conclusions. Positive controls using the assigned features cannot fix their invalid provenance. Null results do not establish total text-image independence.
3. **Physical pairing inferred by reversing observed leaf lists.** `voynich/d3_quires.py` L127–146 takes unique observed leaves in each quire and pairs first with last etc. This is not a verified codicological collation. The D3 report explicitly contains self-pairs f13/f13 and fRos/fRos. Missing folios/foldouts can produce wrong pairings. Verify against authoritative physical sheet map before using any bifolio conclusions. Distinguish leaf, page side and panel.
4. **Fitting and scoring the same manuscript.** D3 L1249–1305 fits section automata and hand information using `zl_pages`, generates with those same pages and compares against reference metrics in b3.json. The internal prediction metric uses alternating pages within each generated/observed corpus, not a sealed physical-sheet holdout of the generator fit. No independent sheet-held-out fit is demonstrated by this path. The 37 selected metrics and tolerance widths are not a guarantee of historical uniqueness or absence of semantics. The generator is still useful as a candidate null.
5. **Report prose not reliably bound to computed results.** D3 L1375–1379 contains fixed headline numerical strings; E1 and E2 have analogous fixed summary prose. E2 L703 claims one-bit control z=14.02 and MI excess .0558, whereas the stored table reports z=6.58 and .02196. Use computed JSON and verify scripts against actual output, not headline prose. Reports themselves include an unvalidated-output warning.

## Future comparison priorities (not authorized execution)

- P0: preserve as a candidate comparator, quarantine its broad conclusions; do not treat 37/37 as a successful independent scientific test.
- P1: independently reconstruct true physical sheet map; audit corpus, positional annotations, fallback labels, and generated report/JSON consistency. If later authorized, run in isolated environment using frozen sources.
- P2: compare D3 against Masciopinto page_line_copier, Seeton Strong C v6/Q2 and other generators on common held-out physical sheets and separately defined diagnostics. Ensure no target-derived metadata leaks or claims of reproducing conditioned layout. Calibrate tolerance and multiplicity on controls; keep all failed results.
- P3: conditional entropy estimates with held-out predictive scoring and like-for-like external controls. Test alternative encodings, not a universal semantic impossibility claim.
- P4: use our actual image annotations and verified Yale facsimiles for independent text-image association tests, with power checks and appropriate grouping. Check whether conditioning variables remove the very signal of interest.

## Disposition

ACQUISITION ONLY. Preserve the candidate generator, results and failures; do not promote the closure claim. Neither the existence of a fitted nonsemantic generator nor a null association proves the historical manuscript meaningless. No archive installation verified yet; no change to Senior or Junior. Seeton archive was separately observed in Dropbox at archive level (40,938,425 bytes plus navigation and PDF); not fully checked in this pass.

