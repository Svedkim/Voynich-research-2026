# Inner rings and a separate figure-label check

The project’s ZL3b-n gives five exact `oteos` tokens among 430 dot-delimited units on the 24 inner circular text bands of all 12 zodiac panels. **None of the five falls between 290° and 306°** by either the initial o centre or estimated token midpoint. Splitting the uncertain comma spaces also yields five. The comparison window comes from the original observation. Its use here is descriptive.

| Panel | ZL locus | First o | Midpoint | Adjacent readings with commas joined |
|---|---|---:|---:|---|
| Pisces | f70v2.32 | 221.7° | 227.5° | `oteeos.oteos.aiin` |
| Light Aries | f71r.12 | 312.0° | 316.1° | `oteody.oteos.o{ckhh}y` |
| Dark Taurus | f72r1.18 | 168.2° | 179.0° | `o.oteos.aiin` |
| Cancer | f72r3.14 | 349.9° | 353.3° | `yair.oteos.cheolaiin` |
| Cancer | f72r3.34 | 170.9° | 184.0° | `okeeody.oteos.aiinkoly` |

![The five ZL inner instances in the scans](inner_plate.jpg)

**Figure labels give a different result.** In a separate pass through 299 ZL `Lz` records with 336 dot-delimited units, the single exact `oteos` is the first word of Light Aries f71r.2, `oteos.arar`. Its first o is at about 302° and the midpoint near 305°. The first o of the same panel’s inner running-text occurrence is about 10° farther clockwise. These are two different inscriptions. The figure-label search was prompted by seeing the label in the sector images. It cannot serve as an independent test. Pisces f70v2.28 reads `oteosal`.

**Another comparison for follow-up.** The innermost Dark Taurus and Cancer hits begin near 168° and 171° and appear close to the same horizontal scan level. Both continue with the glyph sequence `aiin`. ZL marks a weak space in Cancer’s `aiin,koly`, so only Taurus forms an exact two-token match with the start of Gemini’s outer ring, `oteos.aiin`, in this pair. Pisces also has that exact pair on its inner ring but starts around 222°. Dark Aries f70v1.12 reads `oteosaiin` as one unit. These variants make word division an important control. They do not establish a shared angular rule. Both Dark Taurus and Cancer sit on the same scanned foldout, with short inner radii. A 10 px transverse shift of the chosen centre changes their bearings by roughly 2° and 3° respectively. The observed separation is comparable to that sensitivity.

## How to read and reproduce this check

- `inventory.csv` includes all eligible inner bands, zeroes included. The first `Cc` line for each panel is the outer ring and is excluded. Band numbers start at 1 on that outer ring. We removed inline angle-bracket notes, used the first listed alternative, joined comma spaces and matched exact dot-separated units. Uncertain and special readings remain in the denominator. `labels.csv` covers the separate `Lz` inventory.
- `locations.csv` gives the five scan locations, centres and manual estimates. Angles run clockwise from straight up in the source TIFF, with no rotation to align the text starts. The primary point is the centre of each initial o in the unrolled crop. The secondary measure bisects visually estimated left and right ink boundaries in angle. Tenths of degrees record arithmetic for reproduction. Hand placement, panel centre and noncircularity limit physical precision.
- [Sector plate 1](sector_1.jpg) and [sector plate 2](sector_2.jpg) show the same angular window on all 24 inner bands. The last strip on plate 2 is the separate figure label. `sectors.csv` gives sampling radii and nearby ZL context. Context labels are approximate guides, sometimes reaching outside the marked sector. These are not word-by-word geometric assignments. A fold obscures part of Leo’s second band, and its third band is faint. Absence counts are based on the transcription. Horizontal magnification increases on smaller rings for this comparison.
- `inner.py` uses Python, Pillow, NumPy, SciPy and DejaVu Sans. Run `python inner.py path/to/voynich_transliteration_corpus_pack_v1.txt path/to/tiff_folder` with the project pack and original Yale Beinecke MS 408 images ending in `1006200.tif` through `1006207.tif`. Outputs are written alongside the script. The script replays the supplied manual marks. It does not identify handwriting automatically.
