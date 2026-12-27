# Passage networks 14 · The architecture of spacing

**21 December 2026 · Structural census complete for review after [Senior v9.2](../../01_CANONICAL_CORPUS/CURRENT/README.md).** The published census uses recorded divisions. The author separately authorized subsequent photographic work. No change to Senior v9.2, the transcriptions or the networks.

[Six-page report](Voynich_The_Architecture_of_Spacing_14.pdf) · [Offline explorer](Voynich_Spacing_Explorer_14.html) · [Original digests](SHA256SUMS) · [Part digests](PARTS.sha256) · [Join and verify](join.py)

Evidence archive in five consecutive parts · [001](Voynich_Spacing_Evidence_14.zip.001) · [002](Voynich_Spacing_Evidence_14.zip.002) · [003](Voynich_Spacing_Evidence_14.zip.003) · [004](Voynich_Spacing_Evidence_14.zip.004) · [005](Voynich_Spacing_Evidence_14.zip.005)

## What the census found

The [Study 12](../PASSAGE_NETWORKS_12/README.md) frame covers 3,986 retained prose lines on 204 page identifiers. The four treatments describe one manuscript. [Study 13](../PASSAGE_NETWORKS_13/README.md) supplied the motivating observations. Search windows, longer runs and networks reuse material.

- In main, 93,706 of 1,194,223 maximal pairs with identical strings of seven or more characters differ in recorded divisions. In 88,681 every extra division is on one side. Among 981 same-line pairs, 70 differ. The opening of f20v.7 reads `shocthy sho cthy` in every treatment.
- Among 69,077 intervals meeting the stricter complete-group and four-reading criteria, 19 have a single unmatched division on each side. The two longest are f83r.6 with f83v.7 and f104r.33 with f107r.26. They cover twelve characters per side. In the first pair the division falls before or after ol.
- Of 16,730 edited main representatives, 4,063 differ under every optimal alignment. Of those, 637 retain division counts. Matching within two alignment columns works in 510, including 318 with unique placement and persistent recovery across readings. In the substitution-only subset already conditioned on one unmatched division each, 216 adjacent differences compare with an expected 215.5 from surrounding characters on other pages. Exact-pair results depend on whether controls account for neighboring cuts. No general compensation rule follows.
- Of 93,632 exact main pairs involving a turn at seven characters or more, 1,015 have one unmatched break each if turns count as ordinary breaks. Masking the turn on both sides leaves 107 under that rule, including 53 in common. The matching procedure changes what can be counted.
- Main has two seven-character strings with complete outer boundaries and all four cut combinations after positions two and three. The eight selected sites in `Study14/types/four.csv` are olsaiin on f2r.11, f50v.4, f82r.16 and f55v.10 and olraiin on f77v.41, f105v.17, f77r.45 and f105r.15. Neither complete set persists through all four treatments. Four observed patterns do not establish independent variation.

The authorized photographic follow-up covers five same-line contrasts, 19 complete-group pairs, a systematic sample of the 318, matched controls, disputed readings and these eight sites. Keep Option A, Experiment 01 and the 25,140-pair design held. Physical Boundary remains closed.

## Verify and reproduce

Download all five parts, PARTS.sha256 and join.py into one directory. Run `py join.py` on Windows or `python3 join.py` on Linux. The parts avoid the connector's 16 MiB per-request ceiling. Joining restores the original 57,517,847-byte ZIP. With the standalone PDF, HTML and SHA256SUMS also present, run the following in a fresh directory on Linux with Python 3.11+, GNU C++17 and Bash.

```sh
python3 join.py
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Spacing_Evidence_14.zip extracted
cd extracted
sha256sum -c SHA256SUMS
python3 -m zipfile -e Voynich_Character_Evidence_12.zip .
bash Study14/replay.sh
```

A separate reconstruction reproduced all 49 numerical tables. The explorer passed simulated controls and 670 detail renders. Open it locally with JavaScript. Live browser rendering was unverified. The saved PDF has SHA-256 `0c1551460c1999fb1042c2d4ff981bc9ea74de99ca40eeef454a163cfd550ee0`. The original build inside the ZIP has SHA-256 `96969500f54b50f8c2360b6ed13071231c2e830d06bcc9726704c28d008f268c`. Their six pages match at 150 dpi. The supplied HTML matches both copies byte for byte.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Machine register](../../00_AI_NAVIGATION/RESEARCH_REGISTER.json)
