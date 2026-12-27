# Study 3 · Amendment 2 · Synthetic identity result

**26 December 2026 · STOP_MAP_CONTROL · Both arms stopped before manuscript access**

The count-and-order rule accepted wrong identities in **every synthetic column with a compensating split and merger**. This occurred in the raster test itself. Directly supplied tracks independently exercise the same matching code on the same base scenes. These paired variants measure failure under a designed fault, not the frequency of that fault in Yale scans.

The [pre-test commit](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-8146931053) contains [the dated amendment](STUDY03_AMENDMENT_02_2026-12-26.md), [input manifest](INPUT.json), its [detached digest](INPUT.sha256), the implementation and frozen thresholds. A wrong usable identity was sufficient for failure. Both executions returned byte-identical stage outputs. The first gate also violates Amendment 1’s zero-wrong-identity condition. No separate Amendment 1 suite was run.

## What the pixel detector returned

Each row of the table is one prespecified cell of 200 columns, each with ten true rows. H is the rendered body height in pixels. Wrong includes partial rows, merged rows and intact rows assigned to the wrong ID. Masked slots are excluded from usable assignments. The two variants with both faults share base draws with the clean and single-fault variants.

| H | Variant | Equal counts | Dropped for count | All slots supported and matched | Wrong / usable assignments | Intact rows displaced |
|---:|---|---:|---:|---:|---:|---:|
| 32 | Clean | 200 | 0 | 200 | 0 / 2,000 | 0 |
| 32 | Split only | 0 | 200 | 0 | 0 / 0 | 0 |
| 32 | Merge only | 0 | 200 | 0 | 0 / 0 | 0 |
| 32 | Split 2, merge 3–4 | 200 | 0 | 75 | 475 / 1,875 | 0 |
| 32 | Split 2, merge 7–8 | 200 | 0 | 74 | 1,274 / 1,874 | 800 |
| 128 | Clean | 200 | 0 | 200 | 0 / 2,000 | 0 |
| 128 | Split only | 0 | 200 | 0 | 0 / 0 | 0 |
| 128 | Merge only | 0 | 200 | 0 | 0 / 0 | 0 |
| 128 | Split 2, merge 3–4 | 200 | 0 | 85 | 485 / 1,885 | 0 |
| 128 | Split 2, merge 7–8 | 200 | 0 | 78 | 1,278 / 1,878 | 800 |

Clean precision and recall were both 100% at each resolution. All 800 single-fault pixel variants were dropped as required. All 800 combined-fault pixel variants matched the expected count and admitted at least one wrong identity. **312 of those 800 columns had every slot supported**. The failure therefore survives even among columns with no unsupported slots. These are 400 base scenes with two combined variants apiece, not 800 independent replicates. The zero denominators in dropped columns denote no matches, never a measured zero error rate.

The direct-track checks also passed the clean and single-fault conditions at both resolutions. For each H, all 200 adjacent combined cases admitted errors (600 wrong of 2,000 usable). All 200 separated cases did too (1,400 wrong of 2,000, including 800 displaced intact lines). Eight of twenty cells failed overall. No pooled percentage determined the stop.

## A fully supported counterexample

In [the recorded examples](examples.json), see `pixels/128/apart`, replicate 3. The detector returned ten supported slots and the documentary list contained ten IDs.

| True source | Assigned ID | Consequence |
|---|---|---|
| Row 1 | 1 | Correct |
| Two fragments of row 2 | 2 and 3 | Neither covers a complete row |
| Intact rows 3, 4, 5 and 6 | 4, 5, 6 and 7 | All four assigned to the following line |
| Combined rows 7 and 8 | 8 | One box covers two source rows |
| Rows 9 and 10 | 9 and 10 | Correct again |

The counter stopped being accurate after the split and returned to the right ordinal after the merger. In both resolutions together, the separated pixel variants displaced 1,600 intact rows. A rule checking only whether the final totals agree cannot tell which intermediate assignments shifted.

## Disposition and evidence

No native TIFFs were opened, no manuscript rows were mapped, no olchedy screen or census occurred, no blocks were selected and neither scientific arm was scored. No downstream validation batches ran. The original v1.4 stop remains on record. All other holds and the overlap freeze remain. This failed configuration is closed. Any change requires a new decision. There is no inference here about the manuscript’s spacing, interpretation or prevalence of localization errors.

- [Machine result](result.json) and [per-column trace](trace.json). For each path, H and variant, entries follow replicates 1–200. The four fields give status (E equal, C count mismatch, X other), detected count, masked bitset and wrong bitset. Bit zero denotes slot 1.
- [Sealed stage receipt](receipt.json) and [access log](access.jsonl). The scorer received truth after both prediction digests agreed.
- [Synthetic archive](synthetic.tar.xz) contains the generated two-tone run rasters, mock inputs, IDs, truth, detected bands, ordered predictions and both sets of stage hashes. Replay payloads are identical and stored once. All scorer outputs are separate files above.
- [Output manifest](OUTPUT.json) and [SHA-256 checksums](SHA256SUMS). Run `sha256sum -c SHA256SUMS` inside this folder for archive verification alone. The historical run command and frozen environment appear in the amendment. No study rerun is authorized by publication.
