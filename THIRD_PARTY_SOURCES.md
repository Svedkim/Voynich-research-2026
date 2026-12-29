# Third-party sources and replay instructions

[Reproduction guide](00_AI_NAVIGATION/REPRODUCTION.md) · [Findings](SCIENTIFIC_REASSESSMENT/FINAL_SYNTHESIS/README.md) · [Archive guide](00_AI_NAVIGATION/PUBLIC_ARCHIVE.md) · [Project licences](LICENSE.md) · [Acknowledgements](README.md#acknowledgements)

Start with the study report for the question and results. Use the table below if you want to repeat a calculation or inspect an original image. Some experiments used a larger working collection than this public edition distributes. The public edition preserves the scientific conclusions, including negative and inconclusive results.

## Included manuscript tables

The [Step 4A line records and Step 4B token types](03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/README.md) are available with [checksums](03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/SHA256SUMS). The [credits and reuse notes](03_MANUSCRIPT_SOURCE_DATA/REPRODUCTION_INPUTS/README.md#sources-and-reuse) distinguish the CC0 transcription from the project’s derived data and the underlying classification methods.

## What to obtain separately

| Study | Original source and what to compare |
| --- | --- |
| [Herbal sequence](EXPLORATORY/2026-12-26_HERBAL_98/README.md) and [Spigonarda](EXPLORATORY/2026-12-26_HERBAL_98/Follow_up/README.md) | Use the folio references in the figures and study notes for the omitted images. See [Vatican Library, Pal. lat. 1078](https://digi.vatlib.it/view/MSS_Pal.lat.1078). Consult each supplying institution before republishing images. |
| [ASTRA comparison](SCIENTIFIC_REASSESSMENT/ASTRA_COMPARISON_01/README.md) | The [original Valery35 revision](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839) contains the upstream material. Our [source guide](06_EXTERNAL_LITERATURE/VOYNICH_SWARM/VALERY35_ASTRA_2026-12-20/README.md) covers all 1,271 files and the checksums of the 14 former packages. Our comparison replay works without those packages. |
| [Bystroushaak / RemoteFox](06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/READ_FIRST.md) | The [manifest](06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/SOURCE_MANIFEST.json) identifies the 13 files studied. The README and change log are linked upstream. The 11 reproduced files carry the [author’s MIT notice](06_EXTERNAL_LITERATURE/VOYNICH_SWARM/BYSTROUSHAAK_VOYNICH_2026-12-13/SOURCE_SNAPSHOT/LICENSE). |
| [Pattern Atlas](SCIENTIFIC_REASSESSMENT/PATTERN_ATLAS_v9.0/README.md) | Join the two parts and open `PUBLIC_REPLAY.md` inside the ZIP. Follow the instructions for the original text editions, derived controls and verification. The public tables retain scores while omitting text that could reconstruct source passages. |
| [Studies 2 and 4](WORK_ORDERS/GROKBOT_ASSIGNED_STUDIES_2026-12-24/study02/addendum/inputs/README.md) | Obtain Goethe’s [Faust, eBook 2229](https://www.gutenberg.org/ebooks/2229) and use the local preparation script. The same guide credits the CREMMA Medieval Latin project and describes the transformations applied to its characters. |
| [Three December papers](06_EXTERNAL_LITERATURE/PAPERS_2026-12-26/README.md) | The reading list links to the authors’ editions and records the PDF checksums. The project includes reviews and research, with source and change notices for two cropped figures in the Kummervold review. |

## Reusing the material

- **Manuscript photographs.** Credit Beinecke Rare Book and Manuscript Library, Yale University, MS 408, with the folio, original image ID and any crop or enhancement. See the [catalogue](https://collections.library.yale.edu/catalog/2002046) and [credit instructions](https://beinecke.library.yale.edu/beinecke/beinecke-library-copyright-information).
- **Paris herbal plates.** Source gallica.bnf.fr / BnF. Retained illustrations are provided here for noncommercial research. Consult [Gallica’s terms](https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica) for commercial use and [Mandragore](https://mandragore.bnf.fr/cgu) for catalogue terms. The project’s CC BY grant excludes these images.
- **Transliterations.** Credit the transcribers named in the [acknowledgements](README.md#acknowledgements). René Zandbergen’s [CC0 statement](https://www.voynich.nu/roadmap.html) covers the designated readings. Preserve the separate credits and terms for software, rules, manuals and the IVTFF specification.
- **Other data.** Keep the Voynichese XML data with their Apache 2.0 terms and copyright credit. Retain the [CantusCorpus conditions](LICENSE.md#third-party-material) on the source data and designated adaptations. Keep font licences with the files they cover.

## How to check a match

The [prior file inventory](00_AI_NAVIGATION/SOURCE_VERSIONS.tsv) gives the path, byte count and SHA-256 of replaced or omitted material. The [current manifest](00_AI_NAVIGATION/PUBLIC_EDITION.sha256) identifies the distributed files. A new upstream ZIP can have a different hash even when its contents match. Where available, compare the individual file hashes. If the editions differ, record the difference before comparing results. Keep restored inputs in a separate working directory.

Historical scripts and records can refer to original machine paths or private storage. The guide describes the available public routes. Some historical inputs remain unavailable. Access to a copy does not by itself establish permission to redistribute it.
