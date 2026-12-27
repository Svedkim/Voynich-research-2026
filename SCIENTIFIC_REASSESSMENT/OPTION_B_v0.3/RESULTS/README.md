# Option B v0.3 · How much of a repeated passage can change before we miss it?

**20 December 2026 · Completed synthetic experiment · For author review**

[Five-page report](Voynich_Option_B_Full_Experiment_v0.3.pdf) · [Offline explorer](Voynich_Option_B_Explorer_v0.3.html) · [Evidence in 12 parts](parts/) · [Original design](../Voynich_Option_B_Design_v0.3.md) · [Earlier experiment](../../OPTION_B_v0.2/README.md)

The same detector ranked a book containing edited reuse higher than a locally edited book from another background about **78% of the time for one sign change and 52% for two**. Spelling was constant in this comparison. The detector failed the fixed alert requirements in all four conditions.

## What changed?

We generated 200 independent backgrounds and 2,000 synthetic books. Each repeated passage had four groups. We changed either an outer group (first or fourth) or an inner group (second or third). Within that group, we changed sign two alone or signs two and four together. The producer, 512-form vocabulary, editing schedule and v0.2 detector stayed fixed. Locally composed controls received the same edits without retrieval.

| Plain spelling | Reuse ranked higher | Reuse alerts out of 200 | Local edit false alarms out of 200 |
| --- | ---: | ---: | ---: |
| Outer, one sign | 77.5% | 142 | 67 |
| Inner, one sign | 77.9% | 148 | 66 |
| Outer, two signs | 52.3% | 69 | 67 |
| Inner, two signs | 52.3% | 64 | 66 |

Each ranking uses 39,800 comparisons across different backgrounds. Ties count half. The independent units are the 200 backgrounds. The same 422 pairs were visible in all four conditions. The one-sign advantage was **25.42 percentage points** with an adjusted 98⅓% interval from +22.39 to +28.64. Position and its interaction with size remain unresolved. Reliable use required at least 160 detections and at most ten false alarms in each local control. The shared unedited local and unchanged-formula books produced 65 and 63 alerts respectively.

The detector combines adaptations of T09, Grey Mass and Round 8. Local writing already produced many near-matches with larger differences. The model also gave a one-sign match more weight. This helps explain why the extra sign mattered here. The finding cannot isolate the entire cause of the earlier v0.2 difference or establish historical reuse.

## Could spelling hide a real pattern?

A separate stress test changed only how the same books were spelled. A rule based on the preceding sign reduced one-sign reuse alerts to 43 out of 200 at each position. Rankings still reached about 72%. The rule also made 104 of 422 unchanged formula pairs across the split look edited. That count describes individual pairs. At book level 16 formula books gained an alert and 36 lost one. A second rule based on column left too few visible examples for a supported comparison.

Spelling can obscure reuse or create an apparent edit in this simulation. We have no evidence here that spelling explains a particular Voynich pattern. No manuscript text or Option A pairs were tested. Senior v9.0 remains unchanged.

## Evidence and verification

Download the raw HTML and open it locally with JavaScript enabled to compare the four interventions and controls in each background. The explorer shows post-scoring locations. Reviewers used separate implementations in a shared environment. They verified 6,400 interventions, 209,040 measurements and 141 estimates with 282 interval endpoints.

An independent calculation caught a subtraction error in the first export of the inner one-sign versus two-sign comparison. We corrected three descriptive rows from the same sealed scores, one per spelling. All primary comparisons and decisions stand. The archive preserves the initial error, original tables and correction record.

Keep all [12 parts](parts/), the [checksums](SHA256SUMS) and the [reassembly helper](join_evidence.py) together with the original folder structure. Run the following command in this folder on Windows, or use `python3 join_evidence.py` on Linux or macOS.

```powershell
py -3 join_evidence.py
```

The helper checks each part, joins the original ZIP, verifies its SHA-256 and checks every member. It preserves existing files and runs no experiment. The parts are consecutive bytes of a single ZIP.

**Voynich_Option_B_Full_Evidence_v0.3.zip** · 73,877,764 bytes  
SHA-256 `90d0f29fd184b5a7227c4ec736f107328ac9e9691d69e38e501bf2b8a15c87b4`

Extract and read `B03/README.md` and `B03/correction/README.md`. The archive includes histories, anonymous and revealed scores, controls, corrected tables, verification logs, code and replay instructions. The report and explorer inside are identical to the two linked files. Earlier batches are needed only to repeat the optional cross-version freshness check.

[Research index](../../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Active corpus](../../../01_CANONICAL_CORPUS/CURRENT/README.md)
