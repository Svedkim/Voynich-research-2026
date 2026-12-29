# Voynich line records and token types

These are the two numbered manuscript inputs used in the [Grey Mass study](../../SCIENTIFIC_REASSESSMENT/GREY_MASS_INVESTIGATION_v9.0/Replay.md#project-inputs). The [Boundary and Interior study](../../SCIENTIFIC_REASSESSMENT/BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/Replay.md#source-copies) uses the line records. Both files preserve the original bytes under shorter working names.

| File | Contents | Original filename |
| --- | --- | --- |
| [01-lines.jsonl](01-lines.jsonl) | Step 4A v0.6 · 3,986 lines on 204 page sides · 3,177,722 bytes | `voynich_step4a_line_records_v0.6.jsonl` |
| [02-types.csv](02-types.csv) | Step 4B v0.7 · 8,046 distinct spellings · 672,021 bytes | `voynich_step4b_token_types_v0.7.csv` |

Both tables describe the same 32,052 occurrences. A token is one occurrence under the transcription rules. A type is a distinct spelling. Neither term assumes that a written group is a linguistic word.

## Check the files

Download the raw files or use a checkout. GitHub may limit the preview of a large file. Run the following in this directory, alongside [SHA256SUMS](SHA256SUMS).

```bash
sha256sum -c SHA256SUMS
```

On macOS, use `shasum -a 256 -c SHA256SUMS`. The JSON Lines file uses UTF-8 with LF endings. The CSV uses UTF-8 with a byte order mark and CRLF endings. Read it with `encoding="utf-8-sig", newline=""` in Python. Re-saving a CSV in a spreadsheet can change its bytes. The repository [Git attributes](../../.gitattributes) disable automatic line-ending conversion for these two paths.

For a full study, see the [input preparation commands](../../00_AI_NAVIGATION/REPRODUCTION.md#which-files-do-the-two-v90-studies-require). The transcription pack and parser are already distributed elsewhere in this repository.

## Step 4A · One JSON object per line

The primary reading is Zandbergen–Landini (ZL) 3b, file `ZL3b-n.txt`, dated 13 May 2025. The source segment in the [transcription pack](../../GRAPHICAL_RESEARCH/05_EVA_COMPARISON/00_SOURCE_ARCHIVE/voynich_transliteration_corpus_pack_v1.txt) has SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.

The running-text selection includes P0, P1, Pc and Pr. It excludes captions, circular text and separate right-justified titles. A period or drawing interruption divides groups. A comma leaves the adjoining signs together. Normalisation takes the first alternative, removes editorial annotation and ligature delimiters, and represents rare or unreadable signs with `x`. The resulting tokens retain transcription choices and cannot restore the original markup.

| Fields | How to read them |
| --- | --- |
| `page_id`, `locus_id`, `locus_type` | Transcribed page, line identifier with locator and text class, and the class alone. Use the full locus ID for joins across tables. |
| `tokens`, `tokens_text`, `token_count` | Ordered spellings, the same spellings joined with spaces, and their count. |
| `drawing_boundaries`, `drawing_boundary_count` | Each entry stores the marker and the zero-based index of the first token after the break. There are 746 `<->` and six `<~>` markers. The latter also indicate misalignment. |
| `paragraph_start`, `paragraph_end`, `paragraph_last`, `right_title_follows` | Paragraph and adjacent-title flags. The two end flags agree throughout this release. |
| `paragraph_index`, `line_in_paragraph`, `line_index_on_page` | Paragraph and within-paragraph indices start at zero. Page line numbering starts at one. |
| `quire_code`, `physical_bifolio`, `illustration_code` | Gathering, folded sheet and illustration class. |
| `currier_language`, `lfd_hand`, `rz_page_code`, `rz_group` | Currier variety, scribal-hand code, extended page classification and its grouping into A, B, Ce or C-other. Preserve nulls and the literal hand code `@`. These classifications answer different questions. |
| `first_token`, `last_token`, `first_token_length`, `last_token_length`, `penultimate_token_length`, `mean_token_length` | Edge spellings and character lengths in this representation. A line with one token has no penultimate length. |

## Step 4B · One CSV row per spelling

| Fields | How to read them |
| --- | --- |
| `token`, `count`, `pages` | Spelling, total occurrences and distinct page IDs containing it. |
| `first_count`, `middle_count`, `last_count` | Position in the line. The five single-token lines contribute only to first position. The columns total 3,986, 24,085 and 3,981 respectively. |
| `a_count`, `ce_count`, `c_other_count`, `b_count` | Occurrences by Step 4A `rz_group`. These four counts sum to `count`. |
| `three_layer_profile`, `three_layer_valid` | Simplified Stolfi layer sequence and ordering result. Read the profile as text. The labels 1, 2 and 3 denote crust, mantle and core. |
| `soft_hard_pattern`, `soft_hard_valid`, `prefix`, `midfix`, `suffix`, `unifix` | Pattern of soft and hard runs, model fit and assigned parts. Empty fields are meaningful. |
| `slot_parse_count`, `slot_parses` | Number of accepted analyses under the twelve-slot model and their zero-based slot assignments. A vertical bar separates alternatives. A spelling can have several analyses. |
| `example_page`, `example_locus` | One occurrence in Step 4A. A locus can illustrate multiple types. |

The grammar columns report model outputs. A successful parse alone does not establish grammatical function, pronunciation or meaning.

## Sources and reuse

- The manuscript is Beinecke MS 408, Yale University Library. Credit René Zandbergen and Gabriel Landini for [the ZL transcription](https://www.voynich.nu/transcr.html). The [source site](https://www.voynich.nu/roadmap.html) makes the designated transliterations available under [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Credit Prescott Currier for textual varieties, Lisa Fagin Davis for the scribal-hand attributions and René Zandbergen for the [extended page classification](https://www.voynich.nu/extra/rz_lang.html).
- The project computed the classifications using simplified versions of Jorge Stolfi’s [three-layer](https://www.voynich.nu/hist/stolfi/grammar.html) and [soft–hard](https://www.voynich.nu/hist/stolfi/prefix-midfix-suffix.html) analyses and Massimiliano Zattera’s [twelve-slot model](https://www.voynich.nu/a3_para.html).
- Cite [Voynich Manuscript Research](../../CITATION.cff), the input versions, the public revision used and any changes. The [project licence](../../LICENSE.md) applies CC BY 4.0 to original project contributions to the extent of the rights held. Underlying CC0 material remains CC0. Other third-party material retains its own terms.

[Reproduction guide](../../00_AI_NAVIGATION/REPRODUCTION.md) · [Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Glossary](../../00_AI_NAVIGATION/GLOSSARY.md) · [Home](../../README.md)
