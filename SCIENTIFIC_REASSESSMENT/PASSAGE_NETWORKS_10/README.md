# Passage networks 10 · Four lines under magnification

20 December 2026 · Structural photographic review. Senior v9.1 remains active. Option A remains held.

[Photographic report](Voynich_Photographic_Review_10.pdf) · [Offline viewer](Voynich_Photo_Explorer_10.html) · [Evidence part 1](Voynich_Photo_Evidence_10.zip.001) · [Evidence part 2](Voynich_Photo_Evidence_10.zip.002) · [Join script](assemble.py) · [Checksums](SHA256SUMS)

## What the photographs show

[Study 09](../PASSAGE_NETWORKS_09/README.md) showed that one additional i in the reading of f80r.35 changes direct matches. Study 10 compares f80r.35, f77r.15, f103r.19 and f79r.7 in four Yale scans. Three AI readers separately reviewed 24 anonymous crops. The evidence favours qokain at groups 7 and 10 on f80r.35. The open bowl makes group 7 less certain. Preserve both alternatives. At two other disputed positions the readers favour the shorter IT reading. These selected comparisons cannot estimate manuscript-wide error rates.

The opposite returns on f80r.35 and f103r.19 persist in all four combinations at these two positions. Only two short readings retain the six-group match to f79r.7. The two direct four-group links to f103r.19 require the longer reading at group 7. No changes to the transcription.

Yale University Library, Beinecke MS 408, scans 1006218, 1006212, 1006254 and 1006216. The evidence archive contains lossless excerpts, the source checksums, location records and reader notes. Full TIFFs remain in the project archive. The author subsequently requested a separate manuscript-wide comparison of transcription disagreements.

## Reproduce

The GitHub connector limits request size. Download both evidence parts, assemble.py, the report, viewer and SHA256SUMS into one folder. The script reconstructs and verifies the exact original ZIP on Windows, macOS or Linux. Open the HTML locally with JavaScript enabled. Interaction tests used a simulated browser. The evidence archive includes inputs, methods, scripts and tables. Use Linux, Bash, Python 3.10+, Pillow, Node 18+, GNU coreutils and a C++17 compiler (g++ or clang++).

```bash
python3 assemble.py
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Photo_Evidence_10.zip extracted
cd extracted/Photo10
bash replay.sh
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
