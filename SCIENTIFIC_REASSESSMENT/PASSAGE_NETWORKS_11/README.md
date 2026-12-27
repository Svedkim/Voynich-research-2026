# Passage networks 11 · When two networks meet

20 December 2026 · Manuscript-wide structural comparison of transcription disagreements, complete for review. The author paused this investigation after publication. Senior v9.1 remains active. Option A stays separate and held.

[Illustrated report](Voynich_Reading_Sensitivity_11.pdf) · [Offline explorer](Voynich_Network_Explorer_11.html) · [Evidence and code](Voynich_Reading_Evidence_11.zip) · [Checksums](SHA256SUMS)

## What survives across readings

Of 1,196 direct four-group matches in the main reading, 839 qualify across all four readings. Of these, 716 retain the same recorded groups and 123 survive changes. Another 173 can be compared everywhere and fail somewhere. For the remaining 184 at least one placement is unresolved. The readings describe one manuscript and share evidence.

Adding just one group division at f75v.41 connects all 198 starts in one network to all 43 in another through a new four-group window. An alternative division at f75v.44 also joins members of those networks. These were the only two such individual divisions among 2,435 tested. Both expose an immediate repetition of two groups, an observation made after seeing the mergers. The local photographs leave the divisions open. Many pairs depend on the same intermediate passages.

The evidence includes 2,005 individual group replacements, longer matches, the f75v and f78v photographic checks, and separate results for unchanged passages. See [09 · Opposite returns](../PASSAGE_NETWORKS_09/README.md) and [10 · Photographic review](../PASSAGE_NETWORKS_10/README.md) for the preceding investigations. No transcription or approved corpus was altered. The proposed search across presumed group boundaries has not started.

## Reproduce

Open the downloaded HTML locally with JavaScript enabled. The explorer was tested in a simulated browser environment. Live browser rendering was not verified. Download all three files and SHA256SUMS together for verification. The archive includes the inputs, original report, explorer, analysis code, methods and tables. Replay uses Linux, Bash, Python 3.10+, Pillow, Node.js 18+, GNU coreutils and a C++17 compiler (g++ or clang++).

```bash
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Reading_Evidence_11.zip extracted
cd extracted/T11
bash replay.sh
```

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
