# Independent scientific assessment of Continuations 02 and 03

15 December 2026 · Voynich v8.8.50 · [Continuation 02](../CONTINUATION_02/) · [Continuation 03](../CONTINUATION_03/)

[Read the 21-page assessment](Assessment_02_03_reading_copy.pdf) · [Inspect the supporting evidence](evidence/README.md) · [Browse native photographic crops](evidence/native_crops/)

The reading copy is compressed for convenient viewing. Use the original PDF for archival comparison and the native images for photographic work. The evidence directory contains all 70 files extracted from the supplied ZIP. The assessment covers the work through Continuation 03. It predates review of Continuation 04.

## Original files

The [originals directory](originals/) preserves the exact PDF in two parts and the ZIP in four parts to accommodate the upload size limit. To recover both after downloading this directory, run the following from this folder in a POSIX shell. The final command checks both SHA-256 digests.

```sh
cd originals
cat Voynich_Independent_Assessment_02_03.pdf.part0? > Voynich_Independent_Assessment_02_03.pdf
cat Voynich_Evidence_02_03.zip.part0? > Voynich_Evidence_02_03.zip
sha256sum -c SHA256SUMS
```

The PDF and evidence are preserved for review. This addition leaves the active corpus and prior reports unchanged.
