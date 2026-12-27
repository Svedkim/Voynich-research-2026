# Passage networks · Structural discovery 01

**20 December 2026 · Descriptive manuscript study for review.** The passage at f103r.53, groups 5–8, has five direct partners when each group can differ by one transcribed character. Among 18,168 eligible four-group starts in prose lines, it is the only start with that many partners under this rule. The original example was already known. This release maps its neighbors and compares them with the rest of the transcription.

| Open | Contents |
|---|---|
| [Five-page illustrated report](Voynich_Passage_Findings.pdf) | Original example, direct links, overlapping sets, group gaps and spacing |
| [Interactive network reader](Voynich_Passage_Networks.html) | Download the raw HTML and open it locally. Choose **Original example** to begin. Select any neighbor to make it the center. |
| [Evidence and replay](Voynich_Passage_Evidence.zip) | Complete tables, transcriptions, coordinates where available, scripts and replay log |
| [SHA-256 checksums](SHA256SUMS) | Integrity checks for these three downloads |

## The original example

| Line and groups | Passage | Edit distance from first row |
|---|---|---|
| f103r.53 · 5–8 | qokeey chedy qokeey qokeey | Reference |
| f112v.16 · 5–8 | qokey chedy qokeey qokeey | 1 edit |
| f111v.5 · 5–8 | qokedy chedy qokeey qokeedy | 2 edits |
| f108v.35 · 5–8 | qokeedy chey qokeey qokeedy | 3 edits |
| f108v.38 · 3–6 | qokeedy chey qokeedy qokedy | 4 edits |
| f82r.17 · 2–5 | qoteey chedy qokeeey qokedy | 3 edits |

The first three passages match one another under the earlier two-edit limit. Rows 1, 3, 4 and 5 form the only four-location set in which all six pairs qualify under the one-edit-per-group rule. The four passages also appear in the IT and RF readings of the same manuscript. Rows 4 and 5 share a page.

## How the search changes the network

The search compares nonoverlapping passages at corresponding group positions. A single edit inserts, deletes or substitutes one transcribed character. Each rule below counts direct pairs within prose lines on all sheets. The columns overlap.

| Groups | Exact | At most two edits total | At most one per group | Wider rule |
|---|---:|---:|---:|---:|
| 3 | 106 | 4,952 | 6,460 | 18,841 |
| 4 | 1 | 83 | 255 | 1,196 |
| 5 | 0 | 5 | 15 | 76 |
| 6 | 0 | 0 | 1 | 7 |

The wider rule allows at most two edits per group and an average of at most one per group. It can admit substantial differences in short forms. Among 1,347 linked four-group starts, 862 have one direct partner and 485 have several. The largest connected set spans 198 starts, but only 325 of the 19,503 possible pairs qualify directly. Treating a chain as a single family would hide these differences.

Two further searches found 165 prose pairs differing by a whole interior group and 325 maximal whole-group pairs across all included material with the same ten or more consecutive characters and different internal spacing. These searches can share passages with each other and with the network above. Spacing here follows transcription conventions. No physical gap measurements were made.

## Scope and provenance

This extends [recurring sequences v0.2](../SEQUENCE_RECOVERY_v0.2/README.md) and [the 88-pair study](../SEQUENCE_RECOVERY_88_PAIRS_v0.1/README.md) using the same project ZL3b-n reading. The prior studies are preserved at [the earlier research revision](../). The earlier atlas already contained some additional pairs in a separate exploratory layer. The archive's pairs.csv identifies those prior rows. Locations and shorter windows may recur. No claim is made about statistical rarity, copying, historical direction or meaning. Option A remains separate. The approved corpus is unchanged.

## Verify and replay

Save the three downloads and SHA256SUMS in a fresh directory. Use Python 3.12 with LZMA support to extract the ZIP. The replay uses GNU C++17 with OpenMP, GNU coreutils, gzip and Node.js. Read Discovery/README.md for table conventions.

```sh
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Passage_Evidence.zip extracted
cd extracted/Discovery
bash replay.sh
```

The GitHub archive uses more compact compression. All 70 extracted members match the original evidence package byte for byte. The report and reader are also available separately above. The search replay and reader logic checks passed. Browser layout was not independently verified.
