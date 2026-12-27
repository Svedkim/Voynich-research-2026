# A narrowing fork and two very different scores

The most informative contrast in this pass is **f26r.8 against f26r.9**. The historical and exploratory searches arrived here for different reasons. One started from the same eight controls producing different results. The other saw three consecutive ZL lines with a single s just before the first break and one group between the first two breaks. Both searches used the same underlying textual evidence. The independent contribution from the photograph is the change in the space between the stems.

![Yale 1006124. Three consecutive groups between the converging stems.](Yale_1006124.png)

The central groups from top to bottom read aiin, ok and dy in ZL. Read each across the stems. The line below ends at the left stem. This image is a direct excerpt. See [photo locations and TIFF checksums](photos.csv).

| Line | ZL near the fork | Stem separation in pixels, median (range) | OPEN wins | STOP wins | Both against the same control |
| --- | --- | ---: | ---: | ---: | ---: |
| f26r.7 | s → aiin → shapchedyfchy | 150.5 (146.5–155.5) | — | — | — |
| f26r.8 | s → ok → ol | 101.5 (98.5–102.5) | 5/8 | 1/8 | 0/8 |
| f26r.9 | s → dy → dy | 75 (71–77.5) | 7/8 | 8/8 | 7/8 |

Arrows here represent recorded drawing breaks. The score belongs to the middle group alone. The photograph shows a narrowing of about 26% between .8 and .9, even though both groups have two EVA characters. Both occupy position six of ten in the Step 4A reading and face identical historical controls. The right edge of the central dy approaches the stem very closely. The left-hand s shapes have visibly separate bodies even where the stem nearly meets the sign. The upper flourish of the previous group on .7 makes its exact gap less clear.

**What this adds.** Matching the group count, ordinal, sheet and controls left a conspicuous physical difference uncontrolled. There is a concrete reason to investigate whether the available span influences which shapes occur in these small compartments. Counting one group in each compartment cannot measure this difference.

**What resists that interpretation.** The stems converge as the rows descend. Position within the paragraph, nearby text, possible repetition of dy and the next leaf edge all change too. In extended RF the second dy differs from the first. IT splits the opening on .9, so position six is reading-dependent. Surface-form scorers respond to spelling by design. The historical 0/8 versus 7/8 joint counts are almost forced by the marginal counts, with possible overlaps 0–1 and exactly 7. No evidence of an extra interaction follows. Row .7 starts a paragraph and has nine groups in Step 4A. It is absent from the recovered roster. No outcome has been imputed. The original BND6 precedence test remains failed.

A discriminating comparison would use a fork opening **wider** down the page. Select adjacent singleton intervals from stem geometry while the groups are concealed. A simple width account predicts the more STOP-like form at the narrower, upper position, whereas a simple downward-position account predicts it below. A simultaneous change in the following repeated form would leave local recurrence as a rival. This is a new question prompted by these rows.

## What counts as an interruption?

![Yale 1006239. Several red branches interrupt the fifth row.](Yale_1006239.png)

On f93v.5 ZL gives **s &lt;–&gt; olo.oteo[?:s].chodaiindy**. IT gives **s &lt;–&gt; olo &lt;–&gt; oteoc &lt;–&gt; chodaiindy**. The photograph shows the red fruit, the middle stem and another fruit-bearing branch between those runs. This changes whether a singleton between interruptions even exists in the recorded structure. No claim of historical scoring eligibility follows. On .6 the separated s follows cthody. The next line instead ends the left run with the more closely spaced ctheos.

![Yale 1006233. The two short entries before a hole on f89r1.](Yale_1006233.png)

The first obstacle on f89r1.9–10 appears to be a hole in the support. ZL marks both interruptions and reads s before each. IT omits the upper s. The photographed mark is distinguishable immediately after the preceding body, though its exact identity is a reading judgment. This is a candidate contrast for a material obstacle versus an illustration. The photograph does not settle when the hole acquired its present shape.

The text-selected check on f93v.5–6 and f89r1.9–10 found separated bodies at local obstacles. It did not establish uniformly larger spacing than ordinary gaps. On f36r.5–6 the same broad arrangement occurs around a flower. On f26r.10 another complication arises. The final otal reaches the stem from the left. ZL marks a break before otal, IT a dot. Inspect physical geometry before treating such markers as identical. I also inspected the facing f22v and f23r overviews for isolated s cases, without scoring them.

## Audit trail

- [Earlier note](prior.md) documents prior knowledge and the timing of the roster disclosure. The lead was exploratory. Selection used Step 4A v0.6, the older BND1/BND6 questions, aggregate verdicts and prior awareness of reconnaissance. I saw that .8 and .9 were targets after viewing the photograph, before recording numerical intervals.
- Use [spans.csv](spans.csv), [scale.csv](scale.csv) and [measure.py](measure.py) with Pillow and the six original TIFFs under Dropbox `/Voynich 2/30_SOURCE_MATERIAL/YALE_MS408_HIGHRES/02_EXTRACTED_IMAGES`. Pixel origin is upper left. Crop right and bottom bounds are exclusive. Three horizontal levels were chosen manually per row near the bodies. The script locates the center of the inward-facing stroke of each stem within manually assigned seven-pixel windows. These spans measure ink center to ink center, not unused white space. Ranges are sensitivity to height, not error bars. With a two-pixel error at each endpoint the .8 and .9 ranges remain separate.
- For a local scale check, the o on .8 gives 20–22 px and the left portion of the lower d loop on .9 gives 20–21 px at grayscale thresholds 145 and 160. The median corridors span about 4.6–5.1 versus 3.6–3.8 such heights. These different letter parts are imperfect rulers. Using the preceding s instead gives the same direction, 45–46 versus 51–52 px for the two signs. No causal or population estimate is warranted.
- Historical source is [Recovery 1-01](../../../../SCIENTIFIC_QUESTION_RECONCILIATION/03_SCIENTIFIC_RECOVERY/1-01_BND6_Joint_Regime_Recovery/), BND6_1-01_targets.csv rows 6–7, and the v9.0 BND6 root. Readings use the project transliteration pack v1, ZL3b-n, RF1b-e, RF1b-er and IT2a-n. The RF versions are related. These are cross-checks on the same ink.
