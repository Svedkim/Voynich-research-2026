# Option B v0.2 · Can a detector recognise edited reuse?

**20 December 2026 · Full synthetic experiment completed · Miss with adequate support**

[Read the five-page report](Voynich_Option_B_Full_Experiment_v0.2.pdf) · [Download the offline explorer](Voynich_Option_B_Explorer_v0.2.html) · [Follow-up design only](../OPTION_B_v0.3/Voynich_Option_B_Design_v0.3.md)

The combined adaptations of T09, Grey Mass and Bouchard’s Round 8 failed the fixed detection target. The blind evaluation used 200 matched sets per suite. There were 200 books per method in each suite. The detector saw one book and its sheet split at a time. Both plain suites met the matching and visibility requirements.

| Method | Outer alerts | Inner alerts | Required per suite |
| --- | ---: | ---: | ---: |
| Retrieved and edited | 40 | 0 | At least 160 |
| Local writing | 2 | 0 | At most 10 |
| Local writing with edits | 2 | 0 | At most 10 |
| Unchanged formulas | 1 | 0 | At most 10 for the additional claim |

The outer suite used single-sign edits to the first or last group. The inner suite used larger edits to the second or third. The local generators and vocabularies differed too. The observed difference therefore cannot isolate edit position.

Spelling was a separate stress test. With preceding-sign spelling, the outer detector flagged six edited-retrieval books and 16 unchanged-formula books. Enough visible examples remained in that condition, but neither variable spelling policy had adequate support across both suites. No manuscript text was tested. No inference about the manuscript's production or alternative source script follows. Option A remains separate.

## Files

- [Report PDF](Voynich_Option_B_Full_Experiment_v0.2.pdf) covers the decision, uncertainty, limitations and examples.
- [Offline explorer](Voynich_Option_B_Explorer_v0.2.html) shows each matched set. Download the raw HTML and open it locally with JavaScript enabled. The example sites were disclosed after scoring.
- [Evidence parts 01–12](parts/) preserve the original full experiment ZIP. [Checksums](SHA256SUMS) list every part, both reader files and the joined ZIP. [Reassembly helper](join_evidence.py) uses only the Python standard library. These parts are consecutive bytes of one file. They cannot be extracted individually.

### Recover the original evidence

Keep the entire folder structure. From this folder run the command below on Windows with Python 3, or use `python3 join_evidence.py` on Linux and macOS. The helper checks each part, preserves existing files, verifies the combined SHA-256 and checks archive members. It does not run the study.

```powershell
py -3 join_evidence.py
```

The result is `Voynich_Option_B_Full_Evidence_v0.2.zip`, 74,486,942 bytes, SHA-256 `82ed9d538dc17ca07d2bfbf4d7ae185e2f30aeee7140416568dfdf05cea1dd68`.

Extract it and start at `FullB/README.md`. The archive contains the frozen designs and scripts, labelled histories, predictions sealed before reveal, model, controls, statistics, independent internal checks and replay instructions. The report and explorer inside are the same files provided above. Count this evidence once. The two earlier pilot archives are needed only to repeat the optional cross-version freshness check, whose saved output is included.

[Research index](../../00_AI_NAVIGATION/RESEARCH_INDEX.md) · [Active corpus](../../01_CANONICAL_CORPUS/CURRENT/README.md)
