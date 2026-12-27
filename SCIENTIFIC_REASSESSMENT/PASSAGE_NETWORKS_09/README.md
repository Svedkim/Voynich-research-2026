# Passage networks 09 · Opposite returns on f80r.35 and f103r.19

20 December 2026 · Structural findings for review. Senior v9.1 remains active. Option A remains held.

[Illustrated report](Voynich_Opposite_Returns_09.pdf) · [Offline explorer](Voynich_Return_Explorer_09.html) · [Evidence and code](Voynich_Return_Evidence_09.zip) · [Checksums](SHA256SUMS)

## Results

[Study 06 recorded the two sequences](../PASSAGE_NETWORKS_06/RETURN_WINDOWS/README.md). [Study 08](../PASSAGE_NETWORKS_08/README.md) examined overlapping passages. Study 09 slides four-group windows across all uninterrupted lines of retained prose. Only 143 of 11,019 six-group stretches have all three windows linked. Five leave a network and return on the next shift. Only f80r.35 and f103r.19 exchange the roles of the same two networks in the main reading. Both survive in three alternative readings, which also add other examples with opposite orders. The pattern depends on the edit limits and window width.

With a one-group offset, two overlapping four-group comparisons cost five edits each. Changing only f80r.35 group 7 from qokain to the IT reading qokaiin brings both to four. The five together still cost six. The same substitution adds a return on f77r.15 and removes a six-group match with f79r.7. No transcription was changed. The author requested a separate photographic check of these four lines after 09. The graph cannot decide between readings.

## Reproduce

Download the three files and SHA256SUMS. Open the HTML locally with JavaScript enabled. Interaction tests used a simulated browser. The evidence archive includes inputs, methods, scripts and tables. Use Linux, Bash, Python 3.10+, Node 18+, GNU coreutils and a C++17 compiler (g++ or clang++).

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Return_Evidence_09.zip extracted
cd extracted/R09
bash replay.sh
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
