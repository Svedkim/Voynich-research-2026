# Layfield and Davis · Arithmetic companion

Independent review, Voynich Research, 26 December 2026. These files let a reader check the arithmetic and the three published orders discussed on pages 2 and 5–10 of the review. All numbers and page IDs needed for the checks are in the script. No manuscript transcription or network access is needed. This package does not recreate the authors’ latent semantic analysis, estimate a new order or conduct a new manuscript experiment.

## Replay

Unpack the archive, open a terminal in the extracted audit directory and run the commands below. Use Python 3.12 with the standard library. The first command rewrites the seven CSV files next to the script. The second verifies byte identity with the distributed files on systems with GNU coreutils.

```sh
python3 check.py
sha256sum -c SHA256SUMS
```

On macOS the verification command is `shasum -a 256 -c SHA256SUMS`. The digest list covers this README, the script and all seven outputs. Source values in the script use thousandths for the printed quire rows and decimals for the sensitivity calculations. Small differences from printed values are expected when reconstructing totals from rounded means.

## Sources

- Colin Layfield and Lisa Fagin Davis, [Singulion Structure and the Voynich Manuscript](https://doi.org/10.4000/16k0a), *Digital Medievalist* 19, 2026. [Article PDF](https://ic.unicamp.br/~stolfi/voynich/docs/2026-layfield-davis-2331.pdf). Tables 3–5 list the sheets, 6–8 the quire means, 10 the overall means, 14–15 the orders and reported gains. Note 8 excludes 116v. The [recorded checksum](../../PAPERS_2026-12-26/SHA256SUMS) for the reviewed copy is SHA-256 `b4ac1e16986e22ae9ab40ba8e5380d7a010defef4a87a1d4d8878a2c5addc2e1`.
- Lisa Fagin Davis, [reply 12 on Cipher Mysteries](https://ciphermysteries.com/2026/12/06/did-davis-and-layfields-singulion-analysis-accidentally-prove-the-voynich-is-enciphered), 7 December 2026. The inside scores 0.62 and 0.72 are approximate. The worst-case bounds work without those scores.

## Reading the files

A quire is a gathering of sheets. In the authors’ proposed arrangements, each folded sheet supplies two leaves and normally four primary pages. For example, the sheet 78 | 81 is read 78r, 78v, 81r, 81v. A leaf has a front (r) and a back (v).

| Output | Meaning |
| --- | --- |
| quires.csv | C compares the two sides of one leaf (confoliate). F compares currently facing pages. J compares the two inner pages of one sheet (conjoint). A positive J minus F favours sheet interiors. For n assumed usable sheets, the weights are 2n, 2n − 1 and n, with one fewer C score for Voynich Quire 20. |
| totals.csv | Weighted averages against Table 10. The exact eligibility list is unavailable. The assumed weights give close but imperfect matches for Aberdeen. |
| centres.csv | Remaining J and F after removing a shared centre, plus lower bounds if the centre was included in both means or only in J. Bounds allow rounding by 0.0005, use the larger Q13 F, and set the centre to 1. They depend on the assumed counts. |
| illustration.csv | Squared components of a unit vector for each example in the review. Use orthogonal features for the section, sheet, interior spread and page. On outside pages the interior share is private as well. This fits the six section averages by construction and makes no prediction of individual scores. |
| denominators.csv | Two possible readings of the reported optimum. If it covers only links between sheets, the all-opening mean includes n fixed interiors. The fixed share divides their contribution to the gain by the total gain. If the reported optimum already covers all openings, the next column gives the implied between-sheet mean. The final column gives the between-sheet mean needed for all openings to tie the current baseline. These calculations assume complete scoring. |
| links.csv | Every consecutive directed pair in each proposed surviving order. A leaf link is recto to verso. An interior link crosses the inside spread. A between link goes to the next sheet. A 1 in also_current means the same transition occurs in present folio order. |
| link_totals.csv | Numbers of retained and changed transitions including recto-to-verso turns. Missing 109 and 110 and the non-primary page 116v are excluded. The code checks that the two Q13 proposals have no directed between-sheet link in common. |

No sheet permutation is scored here. The count of arrangements requiring a rule for 116v is combinatorial. No missing score has been invented. The reported best orders are copied from the published tables.
