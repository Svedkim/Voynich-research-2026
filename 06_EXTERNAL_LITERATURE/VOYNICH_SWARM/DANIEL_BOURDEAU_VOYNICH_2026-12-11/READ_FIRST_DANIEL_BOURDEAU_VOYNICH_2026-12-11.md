# READ FIRST — Daniel Bourdeau / Cyphersolver: Voynich research

Acquisition review: 2026-12-11. External reference only; not merged or independently replicated. Senior v8.8.47 remains paused pending new evidence; Junior independent. No experiment or authority change authorized.

## Frozen source and scope

- Repository: https://github.com/dbourdeau/cyphersolver
- Latest listed commit checked: `163e395adaaee0e641f106354d1dec3c743f5710`, 2026-12-11 15:51:20 UTC (merge of origin/main). This is a repository-wide revision, not necessarily the latest Voynich-specific change.
- Voynich directory: https://github.com/dbourdeau/cyphersolver/tree/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich
- Site: https://cyphersolver.com/voynich.html (mutable).
- Destination: `/Voynich Manuscript/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/DANIEL_BOURDEAU_VOYNICH_2026-12-11/`.
- GitHub metadata reports size 4,633,645 KB; this is repository storage, not a verified ZIP size. Prefer targeted acquisition over a multi-gigabyte full repository. A frozen commit remains the source locator; local acquisition of the selected reports is not a complete offline snapshot. No verified directory-only ZIP available. Do not run unreviewed code or acquisition scripts. Check third-party data rights before any redistribution.
- README describes Claude Opus 5/5.5 and some Fable 5.1, with outside contributions using other models. The repository reports 965 reading rows (not 965 independently solved ciphers), 1048 write-up pages and 5221 open catalogue targets. The overall historical cipher benchmark is a useful secondary comparator source, not automatically Voynich evidence.
- Tatzio/voynich explicitly derives from this project's September baseline (f602841 per Tatzio NOTICE). Treat the two as related, not independent corroboration. Later Bourdeau research has corrected the parser and narrowed several September conclusions. Do not replace either snapshot with the other.

## Key source navigation

All file links use the frozen commit. Git blob IDs identify file content in Git, not archive SHA-256 checksums.

| File | Blob ID | Purpose |
|---|---|---|
| [NOTES.md](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/NOTES.md) | e83f0292f4f21431690a517b2bba26fb0a27d18f | Controlling chronological corrections and scientific synthesis |
| [SOURCES.md](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/SOURCES.md) | 8112ee0809f847fbf0fe7f86dbebe48549649f61 | September literature sweep; not independently read in full |
| [results/b5.md](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/results/b5.md) | 5ce3940ae8fe4db20652ed52f5254f65e41608f7 | October generator fit/held-out diagnostic split |
| [results/b6.md](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/results/b6.md) | 8cf4cbaa02aa8cf138839c33feaf7679371fd1be | November generator repairs and residual failures |
| [results/d1.md](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/results/d1.md) | a8c524e9d7a097543bef234c00b1c08a599fc13c | Word-class MI and lag profile |
| [b5_PREREG.md](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/b5_PREREG.md) | 8da5afc14971a2e4b3abfe1235dc0bd2b79c367b | Design, constraints, declared deviations |
| [d1_linebreak.py](https://github.com/dbourdeau/cyphersolver/blob/163e395adaaee0e641f106354d1dec3c743f5710/targets/voynich/d1_linebreak.py) | d5d6ed8f15d9ddb8db959698a7f6de28281567e9 | December edge-glyph check |

Preserve NOTES.md first, then b5/b6/d1 reports and SOURCES.md if convenient. Retain original paths or give reports descriptive names. For later reproduction inspect matching JSON, generator scripts, preregistrations, frozen parameters, corpus files and their licences. No independent run was performed in this acquisition.

## Findings and caveats, newest corrections first

### December 10: parser restores missing label loci

NOTES section 0-- records contributor Youngwoo Yoon's discovery that the parser omitted valid IVTFF locus position codes `&`, `~`, `/`. The corrected expression includes them; `!` remains skipped. Contributor-reported addition: 336 loci (5049 to 5385), 428 tokens (38592 to 39020), L loci 693 to 1029, including 270 zodiac label loci. P loci (4130) unchanged. The contributor's raw-data replay was not reproduced by Bourdeau because of access failure; the committed TSV remains the older pinned input for the bridge. Reported no effect on P-only analyses. The a/e zodiac split is post-inspection and unverified. Check our own parser independently before attributing a defect or a correction to our corpus. Potentially relevant to label-based comparisons and circular text; no Senior changes authorized.

### December 8–10: native verse as a line-break control

Andreas Jäger's contribution compares last/first glyph MI excess within lines and across breaks within paragraphs. Reported ZL3b: 0.193 bits within vs -0.002 across, 3387 break pairs; retained ratio -0.010, IT -0.011. Native-line Old Occitan verse (TrovaCor) retains 0.139 versus 0.647 when re-cut to Voynich line/paragraph layout, so strong line-break attenuation need not imply a nonlinguistic generator. Bourdeau's simpler own raw-EVA Currier-matched null obtains 0.186 within and 0.002 across (30645 and 3386 pairs). This reproduces the direction of the manuscript result, not the verse comparison. NOTES records an archive checksum check but not a bridge rerun; the archive is not copied in this repository. External paper/data: https://doi.org/10.5281/zenodo.24963905 (not directly inspected here). The parser revision pinned by the bridge predates the label fix. Compare representations and nulls, not just effect sizes. Line-break effect does not establish verse or meaninglessness. This is a high-priority comparator lead, not a novel independent manuscript observation.

### November 29: b6 model repair fails its full gate

G6 extends the drifting autocopist with prior-page copying, source persistence and language habits; C6 extends the verbose slot cipher with recent-word pool, sticky homophones and slot rotation. Five seeds; old b5 parameters frozen, new ones tuned on four targets. G6 reaches 2 of 4 targets in all five seeds (adjacent-page Jaccard and halves drift); guard mean falls from 5.2 to 3.4 of 17. C6 reaches one target in >=3 seeds (adjacent-page overlap); mean 1.6 of 4; guard falls 15.2 to 14.2. Neither passes the full target gate. H6 class and lag MI remain poorly reproduced; G6 overshoots exact and edit-near repeats. Preregistration hash-checked per author, not committed before scoring. Limited trial budget and frozen older parameters; cannot generalize failure to all cipher or copy families. Reusing manuscript diagnostic targets is not physical-sheet holdout.

### November 29: d1 class structure

Top 300 types, PPMI contexts, SVD 20, k-means, first-half fit and second-half score. At k=12, class MI excess in bits: Voynich .0396 (A .0148, B .0466), Latin .0581, Italian .2366, English .4319; order-3 character chain and global shuffle about .0005, within-page shuffle .004. Removing adjacent identical tokens retains .039. Autocopist .034 and b5 verbose cipher .030 also approach observed class structure; b5 drifting autocopist .003 does not. Coverage 57% of Voynich tokens in main table. Word MI excess at lag 1 .151; lag 5 .035; lag 20 .029; within-page shuffle .028 and .035 at lag 5/20. Class effect is not absent, but does not establish POS, language or semantics. Natural text corpora, order and estimator matching matter; one split, inspected data, and two families matching this metric prevent strong inference. Author corrects previous claim of no function-word/POS-like structure.

### October 28: b5 fit and diagnostic holdout

Corrected ZL P parse 34774 tokens (previously 34116). `<->` marks now break words; brace groups retained. Reported earlier defects glued 655 false compounds and removed 394 brace groups. Raw no-space h2 2.319; space h2 2.107. b5 uses 17 fit and 20 held-out statistics of the 37-item battery, five seeds, five free parameters each, with a declared preregistration and parameter freeze. Currier A calibration 15/20. C verbose slot cipher of Pliny scores mean 10.8/20 (9–13), G drifting autocopist 8.4/20 (6–11). Neither passes; both miss exact and near adjacent repeats, adjacent-page overlap and first/second-half bigram drift. C better on character and vocabulary targets. Diagnostic holdout does not make the manuscript itself unseen. This is not an exhaustive test of all mechanisms, nor comparable directly to Tatzio's 37/37 fit. Preserve b5 and b6 for a common future benchmark.

### October 11: corrections and historical comparators

NOTES narrows earlier claims about hapax rates, positional rigidity, long-range signals and natural language entropy. Some low-alphabet natural-language controls reach or fall below merged Voynich h2 under specified conventions. Hawaii 1868 no-space 2.850 vs merged ZL 2.870, v101 2.897 (reported pre-October 28 parse); don't mix space conventions. Unenciphered controls still fail other statistics. b2: apparent illustration MI largely associated with gathering/hand; matched compilation is better than a single book. b3 battery was not preregistered (same commit for battery and scores), contrary to earlier wording. c3: 17 historical cipher datasets, 18604 signs, dates 1400–1490; >=250-sign samples reported .85–2.2 bits above Voynich no-space h2; one reconstructed control excluded. These constrain sampled chancery cipher representations; no universal exclusion. Historical corpus inventory and source licences require separate inspection. Five literature sweeps used abstracts and secondary summaries for paywalled works.

## Priority and disposition

1. Very high: native verse line-boundary control and IVTFF label-locus omission (methodological relevance; check our implementation before interpreting novelty).
2. Very high: later b5/b6 diagnostic-holdout failures, compare to Tatzio's earlier fitted generator without pooling related evidence.
3. High: d1 word-class signal and limits of class/lag MI as semantic discriminator.
4. High: 1400–1490 historical cipher comparator resources for eventual VQCS-style external controls. Separate provenance and sampling audit required.

No decipherment accepted; no broad hypothesis eliminated by this review. This acquisition inspected main README, NOTES excerpts, report tables and selected source text. No full archive, independent reproduction, complete code audit, original image inspection or novelty adjudication against the whole Senior corpus. Source limitations and author corrections preserved. No Dropbox mutation or upload executed by assistant. Keep Senior paused; Junior independent.

