# 1-09 · What can the images tell us independently?

**Scientific recovery for author review · 14 December 2026 · Senior v8.8.49**

The images add information about **what the ink looks like at a given place**. Whether the investigator could have found that place, divided the ink or named its parts without a transcription is a separate question. The best supported uses are locating passages, comparing visible shapes and measuring selected features with a documented scale. None of the recovered products establishes a historical alphabet or reading accuracy on unseen sheets.

| Question | Recovered answer | Limit |
|---|---|---|
| [r8 · Ductus provenance](pipeline.md) | All 37,601 exported word records trace to the annotations. Word selection constrains the ink examined. Within those regions the geometric fit can use information absent from the spelling. | EVA influences initial cuts and later names. Direct control of every final cluster by literal EVA was never established. |
| [r9 · Coordinates and field validity](coordinates.md) | Fixed rules reproduce 5,670 line boxes. Fitted transforms reproduce 99 more. Even reversed boxes can be reproduced exactly. | Neither route establishes a transform to Yale pixels. The 176 simple sides are a prospective comparison frame only. |
| [r388 · OCR atlas](ocr.md) | 5,507/6,003 rows and 40/89 ring rows reach 0.80 similarity to assigned ZL text. One f57v arc scores 0.309. | References help align the material and spaces disappear before scoring. A gold location link on f102v1 accompanies zero reading agreement. |
| [r391 · Templates](templates.md) | The early model could reuse shapes within a preset inventory of 32. The later release has separate geometric, neural and gesture catalogues. | Neither reconstruction fidelity nor shared class numbers identify the writer's units or movements. |

All four remain **partly answered**. VDI-1 passed archive integrity and retained partial measurement validity. All original stops stand. No new image readings, evaluations or training were performed.

## How the observations depend on their inputs

Arrows trace information flow. Dashed arrows show where a reference can affect selection, orientation or naming. Each image input has its own coordinate frame. A common folio name does not align their pixels.

```mermaid
flowchart TD
  A["Voynichese word boxes and EVA"] --> B["Selected words and line crops"]
  I["Ductus scan and ink processing"] --> B
  A -.-> K["Initial cuts guided by symbol count"]
  B --> K
  B --> G["Rebuild from word masks"]
  G --> F["Shape features and clusters"]
  F --> N["Geometric class and reference name"]
  A -.-> N
  B --> S["Neural strips and sprite placements"]
  S --> H["Assigned host word or null"]
  A -.-> H
```

The full rebuild clears the earlier glyphs. The annotated words survive, although the crop edges can move. Positional labels enter naming even where the clustering features are visual. The diagram describes the traced paths, with incomplete processing history for individual pages.

```mermaid
flowchart TD
  I["Atlas scan and traced paths"] --> O["Oriented piece and OCR reading"]
  Z["ZL and prior annotations"] -.-> O
  Z -.-> L["Assigned ZL passage"]
  O --> L
  O --> A["Unspaced similarity"]
  L --> A
  P["Study photographs"] --> M["Local feature judgments"]
  Z -.-> T["Sites selected using text in some studies"]
  T -.-> M
  M --> C["Comparison with readings"]
  Z --> C
```

In Stage 5A and 3-01 selected visual judgments preceded the comparison with text. In BGT-1 and 3-02 the text helped determine what entered the sample. These differences matter even when the reader making a local judgment cannot see a transcription.

## What this changes

**A location error can masquerade as a physical effect.** At f35r.8 the reported 242-pixel gap belonged to another row. On the intended row the uncertain gap averaged 14 pixels. Conversely, two Stage 5A sites with identical local readings show different horizontal steps. The first case requires correction of a correspondence. The second preserves a difference worth describing without attributing it to meaning.

**Loss is demonstrated locally.** Stage 5A found five lost distinctions at one conversion step, all outside its 84 clear targets. Some native distinctions also escaped the visual rubric. Whether earlier analyses would improve by retaining the missing detail remains unknown.

Use the [measurement matrix](matrix.md) to choose a channel, the [photographic comparison](graphical.md) for study decisions and the [dispositions](dispositions.md) for proposed wording. The [source manifest and bounded checks](sources.md) distinguish earlier observations from retrospective arithmetic and code tracing. This package leaves the corpus and original evidence unchanged.
