# Option B and sequence recovery · Five control studies

**Historical methods · 20 December 2026.** These pilots and the internal blind check tested artificial books and known texts. They add no manuscript observations. The original decisions stand. Later reports supersede the prospective language in the earlier studies.

[Reports, designs and tables](Recovery_methods.zip) · [Original archive inventory](Sources.csv) · [Checksums](SHA256SUMS)

Download and extract the ZIP. Open each report in the order below. The folder names identify which experiment produced each table.

| Report in the ZIP | Decision and scope |
| --- | --- |
| `Bpilot/Report.pdf` | Option B v0.1 stopped before fitting. All three implementations failed matching. Repeating unchanged formulas produced too many repeated triples. |
| `Bpilot02/Report.pdf` | Option B v0.2 reduced paired placements from twelve to four. The plain books passed feasibility. Neither spelling rule had adequate support in both specialist panels. Detection remained untested at this stage. |
| `SRP/Voynich_Sequence_Recovery_Pilot_v0.1.pdf` | A query could have 41 equally close partners. Retain every qualifying location. The development controls needed revision. Read `SRP/Corrections.md` alongside the report. |
| `SR2/Voynich_Sequence_Recovery_Pilot_v0.2.pdf` | All 15,718 eligible original links were recovered in development. Isolate changes and keep direct matches separate from chains. Layouts reuse the same works. |
| `Blind/Voynich_Blind_Validation_v0.2.pdf` | Both implementations returned all 12,612 known links within the rule. Of 48 ranking comparisons, 18 had adequate support and passed. The remaining 30 stayed unresolved. |

The blind check used internal procedural masking. It tested whether the programs missed qualifying pairs. It cannot tell us how often historical variation would exceed the allowance, whether any passage was copied, or how unusual a match is.

## What is preserved

The ZIP copies the original PDF, Markdown and CSV members byte for byte from five local research archives, retaining each internal path. It includes the design and correction records. Source readmes describe the original packages. Interactive readers, raw input collections, complete replay environments and other file types are omitted. Use this collection to review decisions and tables. Reproducing the full runs requires the original archives.

`Sources.csv` identifies each original ZIP by size and SHA-256. Inside the collection, `Members.csv` gives source, path, size, SHA-256 and inclusion status for each original file. The internal `SHA256SUMS` covers the extracts and both inventories. Run `sha256sum -c SHA256SUMS` beside each checksum file to verify its own directory.

## Subsequent work

[Option B full v0.2](../../OPTION_B_v0.2/README.md) · [Fixed producer v0.3](../../OPTION_B_v0.3/RESULTS/README.md) · [Manuscript catalogue](../../SEQUENCE_RECOVERY_v0.2/README.md) · [88-pair follow-up](../../SEQUENCE_RECOVERY_88_PAIRS_v0.1/README.md)
