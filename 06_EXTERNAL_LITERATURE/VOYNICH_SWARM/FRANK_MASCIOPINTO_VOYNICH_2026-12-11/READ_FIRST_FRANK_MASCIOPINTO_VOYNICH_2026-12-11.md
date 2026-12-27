# READ FIRST — Frank Masciopinto / Voynich Manuscript Decipher

Acquisition review: 2026-12-11. **EXTERNAL REFERENCE ONLY — NOT MERGED — NOT INDEPENDENTLY REPLICATED.** Senior v8.8.47 remains paused; Junior independent. No experiment or change of scientific authority authorized.

Destination: `/Voynich Manuscript/06_EXTERNAL_LITERATURE/VOYNICH_SWARM/FRANK_MASCIOPINTO_VOYNICH_2026-12-11/`.

## Frozen acquisition

- Repository: https://github.com/Frank-Masciopinto/voynich-manuscript-decipher
- Latest listed commit checked 2026-12-11: `6fc45e8b041d6b1ccf1f254576d54e92b9318037` (2026-10-24 13:32:33 UTC; h54 research-log linkage).
- Original ZIP: https://github.com/Frank-Masciopinto/voynich-manuscript-decipher/archive/6fc45e8b041d6b1ccf1f254576d54e92b9318037.zip
- Preserve ZIP, extracted repository, and this index. Do not run unreviewed code. Archive bytes and extraction not verified at acquisition preparation; user downloads manually as before.
- README states MIT code license; third-party EVA transcriptions are not redistributed, and control texts and rendered images are separately fetched/generated. The Yale PDF is split into two parts under `source/`. Retain original filenames, manifests and source terms. Do not substitute our own transcription without checking versions, parser policies, and alignment. Primary ZL3b; IT2a and RF1b replication, GC2a parse-only per README.

## Source navigation

All links pinned to the frozen revision. Git blob SHA values below are identifiers, not archive SHA-256 checksums. The README was read from default branch; latest commit was independently listed; other files were read at the frozen revision.

| Original file | Git blob SHA / status |
|---|---|
| [README.md](https://github.com/Frank-Masciopinto/voynich-manuscript-decipher/blob/6fc45e8b041d6b1ccf1f254576d54e92b9318037/README.md) | `72aeb6358094cd4f8ef7dd8e495806e2628407ed` (default-branch read) |
| [FINDINGS.md](https://github.com/Frank-Masciopinto/voynich-manuscript-decipher/blob/6fc45e8b041d6b1ccf1f254576d54e92b9318037/FINDINGS.md) | `545409d3ceb0e37ca0b72034bbf4d6d67d5052f5` |
| [h47 README](https://github.com/Frank-Masciopinto/voynich-manuscript-decipher/blob/6fc45e8b041d6b1ccf1f254576d54e92b9318037/hypotheses/h47_page_line_generator/README.md) | `d736702c3a45d2f34b29450609dfeb9e3456d81c` |
| [h48 README](https://github.com/Frank-Masciopinto/voynich-manuscript-decipher/blob/6fc45e8b041d6b1ccf1f254576d54e92b9318037/hypotheses/h48_within_folio_drift/README.md) | `ce2fa9d1636f49cd1f3fb1265938318751ba3720` |
| [h54 README](https://github.com/Frank-Masciopinto/voynich-manuscript-decipher/blob/6fc45e8b041d6b1ccf1f254576d54e92b9318037/hypotheses/h54_picture_order_with_sky_sections/README.md) | `73a2009e911d2bacc4502cb18f0d9f55c7b11247` |

Additional reading routes identified in README/FINDINGS (not separately audited): `RESEARCH_LOG.md`, `docs/STATS_NOTE.md`, `docs/MECHANISMS.md`, `docs/CONTROLS.md`, `data/quires.csv`, `data/transcriptions/README.md`, `data/transcriptions/MANIFEST.json`, `hypotheses/` and corresponding PREREG.md, code, test and result files. `src/msdecipher/` contains parser, statistical methods and generators. Preserve all versions and negative results. No claim of swarm orchestration established.

## Priority 1 — h47: a competing generative model

Source-reported result, not our replication: `page_line_copier` adds line-edge slot conditioning, a junction rule reset at line breaks and partial folio lookback-buffer reset (`rho_keep=0.15`, `W_buf=90`) to an existing non-semantic copier. The model reports passes on six benchmark families for hands 1A and 2B and nominally 3B (5/6 if the unscored d=80 test is counted strictly; d=160 passed). Earlier h39 comparators pass 1/6 and 2/6. B1 is itself a five-metric likelihood fingerprint; the other families cover space/junction structure, line framing, page-boundary drop, page burstiness and near-repeat decay. B2 requires junction MI >=0.060 bits rather than exact matching of the empirical junction magnitude. B3 rewards line framing that the mechanism explicitly builds in. This is a strong existence demonstration on their selected benchmark criteria, not a historical explanation or full match to all corpus properties.

Important: the generator is developed from Voynich statistics over many rounds. Held-out metric evaluation is not independent discovery of the whole mechanism. h47 reports Python 3.12.3, NumPy 2.5.4 and seed 47; inspect preregistration, run code, data splits, parameter fitting and seed sensitivity before any replay. Do not conflate their model with the narrower recency-to-uniform family tested in sunkencity999 W3b/W3c or the published generators challenged in epilectrik. Different operator families and pass rules can produce apparently conflicting conclusions. Compare full source estimands, including within-token residuals, boundary classes, positional profiles, repetition, and sheet-held-out predictive organization; do not simply combine p-values or tally passes. Senior's paused state remains unchanged.

## Priority 2 — h48: local state versus page palette

Reported one-edit decay slopes (+0.008568/+0.009348/+0.005960 in 1A/2B/3B; z=5.21/11.47/7.81) survive 200 within-folio line-order permutations. Stationary synthetic palette does not show the same decay. The source decomposes short-lag excess into palette/drift shares 63/37%, 37/63%, and 60/40%. Two prose controls show little one-edit decay but do show trigram-cosine drift; two copying generators show decay on both measures. These quantities are conditional on the chosen null, not direct estimates of medieval copying events. Compare to Senior predictive-structure forensics (page spelling profiles and local state), not as automatic novelty.

## Priority 3 — supplementary leads and negatives

- h46: short-lag one-edit chains weaken across folio boundaries, but opening lines are less connected to their own folio than interior lines; no clear open-spread advantage. Distinguish physical sheet, page/folio-side, facing pages and quire; their 'folio' grouping must be checked against ours.
- h49: removal of exact/one-edit echoes leaves negative held-out word-order gain under their extraction rules; no hidden syntax recovered. h50: selected vertical header/acrostic streams also yield negative gain. Not general exclusion of hidden messages.
- h51: 428 labels on 30 folios; one-edit label-to-de-padded-seed hit 33.6% vs 32.2% within-quire null, Holm p=.46; same-plant comparisons also null. Complementary to Senior label-grounding negatives, not identical tests.
- h10/h11: hand x language is a strong factor; residual section effect vanishes after quire adjustment. h14-h16: line-edge effects vary by hand; distributional spelling correspondences are not lexical equivalences. h40: widened space-predictability band across transcription variants, important correction to earlier generator targets.
- h53/h54: picture-program interpretation is only a hypothesis. h54 full-book mean order herbal -> sky_mid -> biological -> pharmaceutical -> stars (rho=1, p=.008), but quire bootstrap fifth percentile rho=.40 and leave-Q20-out rho=.40. Not quire-robust, no translation. Do not adopt their narrative.

## Acquisition verification / disposition

Preserve raw ZIP and extracted directory; record byte size and SHA-256 if feasible. Compare key text files to pinned GitHub blobs after sync. No external code executed, no independent scientific reruns, no exhaustive novelty comparison, no Dropbox writes by this review. Priority is preserving the competing model and its complete test record. No corpus merge or automatic evidence promotion.

