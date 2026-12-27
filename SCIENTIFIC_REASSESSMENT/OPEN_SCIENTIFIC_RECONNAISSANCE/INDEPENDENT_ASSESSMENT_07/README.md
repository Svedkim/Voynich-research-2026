# Work Order 8 · Independent scientific assessment

15 December 2026 · Voynich v8.8.50 · [Pinned research revision](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-7c7de66c05)

[Read the 15-page assessment](Voynich_Work_Order_8_Independent_Assessment.pdf) of [Continuation 07](../CONTINUATION_07/README.md) and [Astra’s assessment of 04–06](../INDEPENDENT_ASSESSMENT_04_06/Voynich_Independent_Assessment_04_06.pdf). The reviewer recommends pausing Continuation 08 pending new evidence. This folder archives the review for the author. It changes no corpus decision.

## Evidence and replay

The original ZIP is stored as two consecutive byte ranges to fit the upload limit. Download both raw files into one directory, or use this folder in a repository checkout.

- [Part 1](Voynich_Work_Order_8_Evidence.zip.001)
- [Part 2](Voynich_Work_Order_8_Evidence.zip.002)

Run the following Python code in that directory. It checks the original archive digest before writing a new file.

```python
from pathlib import Path
from hashlib import sha256

name = "Voynich_Work_Order_8_Evidence.zip"
data = b"".join(Path(name + suffix).read_bytes() for suffix in (".001", ".002"))
if sha256(data).hexdigest() != "1c30182dbc31936c4cc0e4fe7267e0d7be3d33837359c9dabeba0375182db518":
    raise ValueError("Check both part downloads")
with Path(name).open("xb") as output:
    output.write(data)
```

Extract the archive and follow its README for offline replay and optional photographic measurements. The report source, work order, independent checks, provisional judgments, claims ledger and image manifests are inside. Original TIFFs are external.

## Original file identities

| File | Bytes | SHA-256 |
|---|---:|---|
| Voynich_Work_Order_8_Independent_Assessment.pdf | 7,573,912 | `a190587e3a9ce5f8f3b9aae32e8f966d8c508b0b111f87675675d60e308de493` |
| Voynich_Work_Order_8_Evidence.zip | 18,749,855 | `1c30182dbc31936c4cc0e4fe7267e0d7be3d33837359c9dabeba0375182db518` |
