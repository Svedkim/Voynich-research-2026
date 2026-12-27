# Transcription source archive — Stage 5A

Prepared 12 December 2026. **Import checkpoint: nine published STA-named files, 16 extracted conversion-rule files, two reference PDFs and bitrans C source present. Native project pack and parser now present; both verified against local project copies.**

Purpose: preserve the exact versions of native transcriptions, published STA conversions, and conversion tools used in the representation audit. Keep original bytes unchanged and distinguish third-party sources from locally derived products.

## Published STA1 files (IVTFF 2.0)

Source: René Zandbergen, [STA definition and file table](https://www.voynich.nu/extra/sta.html) (page states last updated 19 May 2025).

| Origin | Version | Level | Original filename | Source |
|---|---|---|---|---|
| Currier / D'Imperio | CD2a | 0 | CD2a_0.txt | [Download](https://www.voynich.nu/data/sta/CD2a_0.txt) |
| Currier / D'Imperio | CD2a | 1 | CD2a_1.txt | [Download](https://www.voynich.nu/data/sta/CD2a_1.txt) |
| FSG | FG2a | 0 = 1 | FG2a.txt | [Download](https://www.voynich.nu/data/sta/FG2a.txt) |
| Takahashi | IT2a | 0 = 1 | IT2a.txt | [Download](https://www.voynich.nu/data/sta/IT2a.txt) |
| voynichese.com | VT0e | 0 = 1 | VT0e.txt | [Download](https://www.voynich.nu/data/sta/VT0e.txt) |
| Zandbergen–Landini | ZL3b | 0 = 1 | ZL3b.txt | [Download](https://www.voynich.nu/data/sta/ZL3b.txt) |
| Claston | GC2a | 0 | GC2a_0.txt | [Download](https://www.voynich.nu/data/sta/GC2a_0.txt) |
| Claston | GC2a | 1 | GC2a_1.txt | [Download](https://www.voynich.nu/data/sta/GC2a_1.txt) |
| Reference (derived) | RF1b | 0 = 1 | RF1b.txt | [Download](https://www.voynich.nu/data/sta/RF1b.txt) |

Retain level 0 as the main STA input and level 1 as a regularization comparator. The published STA files omit full-line and inline comments while retaining paragraph and drawing-interruption markers and bracketed uncertain readings. Preserve the native files alongside them. RF is a derived reference, and alternate levels/alphabets of a transcription are not independent readings.

## Native project references

Import the exact existing `voynich_transliteration_corpus_pack_v1.txt` and `parse_ivtff(1).py` as used in our existing project; do not silently replace them with newer downloads. Preserve native source identifiers, alphabet, versions, annotations and encoding. The project pack contains EVA, v101 and reference variants; compare coverage against published sources before claiming completeness.

## Conversion definitions and software

- [Native transliteration documentation](https://www.voynich.nu/transcr.html)
- [STA1 definition PDF](https://www.voynich.nu/data/sta/STA1_def.pdf)
- [aaa and reduced STA specification](https://www.voynich.nu/extra/sta-aaa.html)
- [IVTFF format specification](https://voynich.nu/software/ivtt/IVTFF_format.pdf)
- [bitrans documentation and software page](https://www.voynich.nu/extra/sp_transcr.html)
- [Bitrans manual](https://www.voynich.nu/software/bitrans/Bitrans_manual.pdf)
- [bitrans C source](https://www.voynich.nu/software/bitrans/bitrans.c)
- [Published rules archive](https://www.voynich.nu/software/bitrans/bitfiles.zip)
- [STA1R.bit](https://www.voynich.nu/software/bitrans/STA1R.bit)
- [STA-aaa.bit](https://www.voynich.nu/software/bitrans/STA-aaa.bit)
- [STAR-aaa.bit](https://www.voynich.nu/software/bitrans/STAR-aaa.bit)

The aaa documentation states that ready-made aaa/VDBTF files are not available on the site. Generate them only from pinned source files and official rules, with documented format conversion, tool version, command, logs, and source/output hashes. Keep original and reduced STA separate. Conversion to aaa is irreversible; do not interpret a missing distinction in aaa as a missing distinction in the native transcription. RF1b is already based on reduced STA. Verify the actual acquired files rather than relying on names alone.

## Import checklist

For each acquired file record its original name, source URL, retrieval date, version, byte count and SHA-256. Retain author attribution and any applicable terms. This archive is part of the public 2026 research release. Public download availability alone does not establish permission to republish third-party sources. Preserve original byte streams (including newline conventions); place derived files in a separately named output directory. Do not overwrite original sources.

Stage 5A scientific execution and sample selection are separate from this archival preparation. Stages 1–4 remain frozen. No change to Senior or Junior.

## Import checkpoint — 12 December 2026

Repository source snapshot: `1112a25cc644ceb83e48600d91262e88a881dba6`. All 28 uploaded source files are retained in their existing paths. Git blob SHA-1 and byte count below identify the exact repository contents, not an independent comparison with publisher bytes or an upstream SHA-256. All nine text files were read in full and their headers are IVTFF STA1 2.0. The two conversion levels of each of CD2a and GC2a are distinct. All seven non-CD files include headers for all twelve investigated folios; both CD2a files lack f103r, f104r and f106r and end at f84v. This is a coverage limitation, not a failed upload. Folio-header presence does not guarantee complete locus coverage.

| Filename | Bytes | Git blob SHA-1 |
|---|---:|---|
| Bitrans_manual.pdf | 1162524 | `7ee44633657e5830e9da830b369bdc97bcc881a3` |
| CD2a_0.txt | 195359 | `764dc060ce3d0c68957e86ac639935810793eae3` |
| CD2a_1.txt | 195359 | `a215bd903c211a94929e1b198924d6759fb6da3a` |
| Curr-Eva_def.bit | 308 | `148a207d1fc32bc247438c8c03926fbf573863b4` |
| Eva-Cuva.bit | 311 | `72a7a99b768ade5398e4c39d3567b059240e7f04` |
| EvaT.bit | 354 | `2fea4c9be6140d9066329471f9f2523a2f9efb94` |
| FG2a.txt | 393038 | `0878c01cdc52819ad14034231ebefbce4264d132` |
| FSG-Eva_def.bit | 239 | `467db383e6585209ac599adef15f72aa5b482eea` |
| GC2a_0.txt | 468252 | `e2fcf9f48ae4d16813d59a9d97bad9139fecab04` |
| GC2a_1.txt | 468252 | `49f4ae65ae0e1a465a264d04bf2710dc76a9303a` |
| IT2a.txt | 460923 | `5efbac876c9307484254f7eb932bc67d83858235` |
| RF1b.txt | 463638 | `6ab35b1f03b383aa3c99f1b91311c13c3e8bcabb` |
| STA-Curr_def.bit | 337 | `fc4fba3d5719513921ebb296daeec95ca2ff00d0` |
| STA-EvaT_def.bit | 466 | `ab92e1da2b9458f2988d39384d1db0955e2436eb` |
| STA-Eva_Bint.bit | 2188 | `d89b27e6cb06bdd63acd04502f5c08f0382351d1` |
| STA-Eva_Eint.bit | 2845 | `2e9cec4a34a63fc55ae20b258149dde34af847f9` |
| STA-Eva_def.bit | 2452 | `cfa3051b506a46ec9fe76af16da00446d2e6d5d2` |
| STA-FSG_def.bit | 301 | `07fcd687661a04d04b7626ee468c79a8a1705059` |
| STA-aaa.bit | 3746 | `611e203b9a21587e4fc6c11fc39acdd828263d1b` |
| STA-v101_def.bit | 1636 | `e7608d683873417ad4359f7dd31c23f6bc759e77` |
| STA1R.bit | 814 | `d82fd9b562bbae8f73c3183e187471566eecaae9` |
| STA1_def.pdf | 1159908 | `e1ffbc97d940c88d3fd33e0b9e6aa4ec47cf1f18` |
| STAR-aaa.bit | 2558 | `5948d5c28d66abc73b3b94df518ad0f98e48bae5` |
| STA_L0-1.bit | 80 | `19136c8005c9a2ac0e3601c6cd670e8a33ecfbff` |
| STA_L0-2.bit | 157 | `611e2c5d687346e1437be7e153e58a021ebbe899` |
| VT0e.txt | 453846 | `3024bc80dfadbdd607236ceefc11e52af21cfe08` |
| ZL3b.txt | 472861 | `972691f051f6293e5fa0374e957bfc6c5d4a50e3` |
| bitrans.c | 43334 | `c9fe334ebd662016ce16336bb152187d952dfd59` |

The three primary conversion-rule headers and the beginning of bitrans.c were inspected. Conversion behavior has not yet been executed or validated. Reference PDFs and remaining rule files were checked for presence, not fully audited. The original bitfiles.zip was not uploaded as an archive; 16 extracted .bit files are present, but completeness against the publisher's original ZIP has not been verified. Preserve that ZIP as well if available. Native `voynich_transliteration_corpus_pack_v1.txt` and `parse_ivtff(1).py` were absent from this initial snapshot; the subsequent native-import checkpoint below supersedes that status. No generated aaa outputs, new scientific tests or conclusions have been created. Upstream byte verification, full source SHA-256 manifests and conversion preflight remain outstanding; native import is completed in the checkpoint below.

## Native project import checkpoint — 12 December 2026

Upload snapshot: `6fb20567f362a297be6fd7f02ef9e9e37297d0cb`. Both native project files are in this source archive; their Git blob SHA-1 hashes and byte counts match the corresponding local project copies exactly. Local SHA-256 values are recorded below. The parser's actual repository filename contains literal percent-encoded parentheses; the filename has not been changed.

| Repository filename | Bytes | Git blob SHA-1 | SHA-256 (verified local bytes) |
|---|---:|---|---|
| voynich_transliteration_corpus_pack_v1.txt | 1838689 | `57bbe5dc6dd957c3c53d3d3c65a166d4a82ce24a` | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |
| parse_ivtff%281%29.py | 4812 | `b2119f5846eac97346d7ce575cbb3884eb0cc4d9` | `c06aa81fa1a41c8d716e5da0653013b568a00ca9ae17a4be4e7f1bfac612fe85` |

**Initial Stage 5A source handoff:** 30 source files plus this README are present. The native transcription pack and parser are byte-matched; nine STA text files were previously read and their headers and pilot-folio coverage checked. No source files have been altered or moved. Upstream STA byte identity, conversion tool execution/aaa generation, parser behavior and photographic alignment still require preflight. Large Stage 3–4 photographic evidence archives must be accessible to the investigators for the chosen locations. The original bitfiles.zip is not present; the extracted rules are retained. No additional manual transcription-source download is presently required for the bounded pilot, subject to preflight. All earlier scientific results remain frozen; no new experiment has been executed.
