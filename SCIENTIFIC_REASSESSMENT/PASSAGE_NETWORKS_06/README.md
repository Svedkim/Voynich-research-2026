# Passage networks 06 · The 37, 57 and 43 passages and the structure of f103r

20 December 2026 · Structural research for review. Senior v9.1 remains the approved corpus. Option A remains on hold.

[Illustrated report](Voynich_Passage_Networks_06.pdf) · [Offline explorer](Voynich_Passage_Explorer_06.html) · [Evidence and code](Voynich_Passage_Evidence_06.zip) · [Checksums](SHA256SUMS)

## Findings

The 37 starts belong to the original [198](../PASSAGE_NETWORKS_02/README.md). The 57 and 43 are complete networks at the four-group rule. One position shifts the comparison between f103r.19 and f103v.6 from a bridge in the 57 to a bridge in the 43. Both surviving five-group gradual chains touch f80r.35. See the [paired return observation and pending investigation](RETURN_WINDOWS/README.md).

Of 319 possible four-group starts on f103r, 41 have 93 links across 31 pages. Line 45 completes the [16-form inventory](../PASSAGE_NETWORKS_05/README.md). The busiest lines and the rarest form occur in different places. See the [Quire 20 comparison](../PASSAGE_NETWORKS_07/README.md) for the section-only figures.

This is an author-requested follow-up after v9.1 activation. The earlier hold on this comparison applied at activation. The scope uses recorded forms and positions with the same inputs as the earlier networks. The alternate readings concern the same manuscript. No historical or semantic interpretation follows from the connections.

## Reproduce

Download all three files and SHA256SUMS together. Open the HTML locally with JavaScript enabled. The explorer passed automated interaction checks in a simulated browser. Live browser layout was not verified. The report and explorer are also in the ZIP.

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Passage_Evidence_06.zip extracted
cd extracted/P06
bash replay.sh
```

The archive contains inputs, results, methods notes, replay scripts and checksums. Use Linux with Bash, Python 3.10+, Node 18+ and GNU coreutils. A C++17 compiler speeds the optional acceleration in 06. Both studies reuse the same transcription and matching catalogue. They do not provide independent confirmations.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
