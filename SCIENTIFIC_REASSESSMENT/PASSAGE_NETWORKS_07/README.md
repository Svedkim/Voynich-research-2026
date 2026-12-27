# Passage networks 07 · Does f103r preview Quire 20? A comparison with f108v and f111v

20 December 2026 · Structural research for review. Senior v9.1 remains the approved corpus. Option A remains on hold.

[Illustrated report](Voynich_Quire20_Study_07.pdf) · [Offline explorer](Voynich_Quire20_Explorer_07.html) · [Evidence and code](Voynich_Quire20_Evidence_07.zip) · [Checksums](SHA256SUMS)

## Findings

Of 165 four-group links across 23 text pages in Quire 20, 37 touch f103r. Only seven of its 18 recorded paragraphs participate. Lines 19, 36 and 50 together reach all 13 other pages linked to f103r. The same five paragraphs can select a sequence of five pages in either direction. Among 5,040 orders of the seven linked paragraphs, 4,509 still allow a forward chain of five or more. The surviving order gives little support to a sequential overview. An unordered overview remains possible.

f108v and f111v reach 16 and 14 other pages. Both need at least seven lines to reach them all. The best three lines on each focal page reach five pages when no group can be reused. Partner paragraphs tend to be longer for f103r, but accounting for available space predicts nearly the observed count.

The [earlier page study](../PASSAGE_NETWORKS_06/README.md) counted all 93 links on f103r across the manuscript. The restriction to Quire 20 explains the difference here. All three pages were selected using previously known breadth. Paragraphs follow transcription flags. No missing folios or star divisions are inferred. A five-group match and a six-group match overlap at f111v.38–39, including one approved line turn. See page 7 and line38.csv in the archive.

## Reproduce

Download all three files and SHA256SUMS together. Open the HTML locally with JavaScript enabled. The explorer passed automated interaction checks in a simulated browser. Live browser layout was not verified. The report and explorer are also in the ZIP.

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Quire20_Evidence_07.zip extracted
cd extracted/S07
bash replay.sh
```

The archive contains inputs, results, methods notes, replay scripts and checksums. Use Linux with Bash, Python 3.10+, Node 18+ and GNU coreutils. A C++17 compiler speeds the optional acceleration in 06. Both studies reuse the same transcription and matching catalogue. They do not provide independent confirmations.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
