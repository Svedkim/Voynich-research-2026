# Valery35 · ASTRA source guide

[Our comparison and results](../../../SCIENTIFIC_REASSESSMENT/ASTRA_COMPARISON_01/README.md) · [Original project](https://github.com/Valery35/voynich-structure-research) · [Exact source revision](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839) · [File inventory](FILES.tsv)

On 20 December 2026 the project acquired 1,271 tracked files from Valery35’s ASTRA project at revision `859b7628fd3a70f2fdd58f93f8be50a6e297b839`. The original study divided them among 14 ZIPs. This public edition links to the source instead of distributing those ZIPs. Some illustrations and other media have separate reuse terms.

## Find the source

Look up the original path in [FILES.tsv](FILES.tsv), then follow the appropriate upstream link. The archive column identifies the package used during the original study.

| Material | Files | Upstream location at the study revision |
| --- | ---: | --- |
| Code, experiments, documentation and results | 988 | [Repository root](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839) · [Experiments](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/experiments) · [Results](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/results) |
| Website and associated assets | 233 | [Website directory](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs) |
| Field studies 538–570 | 33 | [Study pages](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/studies) |
| Atlases, illustrated edition and films | 17 | [Atlas](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/atlas.html) · [Study 537](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/537) · [Illustrated edition](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/378.html) · [Films](https://github.com/Valery35/voynich-structure-research/tree/859b7628fd3a70f2fdd58f93f8be50a6e297b839/docs/film) |

## Verify the records

- The [current checksums](SHA256SUMS) cover the files distributed here. Run `sha256sum -c SHA256SUMS` from this directory.
- Run `python verify.py` to check the inventory, its 175,110,918 recorded bytes and the Git tree identifier reconstructed from the listed paths, modes and blob IDs. This checks metadata alone.
- To check actual content, use `python verify.py --source PATH`, where PATH contains the upstream files from the pinned revision. The [verifier](verify.py) checks all 1,271 file bodies without running any upstream code. Extra paths and filesystem modes in this directory are ignored.
- The [original acquisition checksums](ACQUISITION_SHA256SUMS.txt) describe the 14 original ZIPs and the supporting files as they were at capture. They are historical records. The verifier also accepts `--archives PATH` for anyone who already holds those exact study packages. A fresh GitHub download uses different packaging.

## Credit and rights

Copyright © 2026 Valery35. The [MIT licence](LICENSE) and [original notice](NOTICE.txt) cover ASTRA’s original code, documentation, figures and aggregate results as specified by the author. Third-party material retains its own terms. See [source terms](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/NOTICE.md), [data and credits](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/data/README.md) and [authorship](https://github.com/Valery35/voynich-structure-research/blob/859b7628fd3a70f2fdd58f93f8be50a6e297b839/AUTHORS.md). The comparison is the work of the Voynich Manuscript Research project. It implies no endorsement from Valery35.
