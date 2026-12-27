# Sources and use

[Report](README.md) · [Review register](REGISTER.md) · [Question crosswalk](ROUTES.md)

**Scope.** The comparison starts with the original report and reviews as reconciled in the [synthesis through 07](../CONSOLIDATION_THROUGH_07/README.md) and [living register](../LIVING_DISCOVERY_REGISTER/README.md). It incorporates the [08 inventory](../CONTINUATION_08/INVENTORY.md), [08 decisions](../CONTINUATION_08/DECISIONS.md), [09 report](../CONTINUATION_09/README.md), [09 decisions](../CONTINUATION_09/DECISIONS.md) and [roadmap](../CONTINUATION_09/ROADMAP.md). The source revision is [d4740b9](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-d4740b95bb). The original evidence packages remain separate.

The scope covers the 56 discovery entries, their extensions in 08 and 09, the official question register and recovery routes. All Senior rows are included for reference. We reviewed the 28 routes for possible overlap and linked 54 individual Senior rows to related discovery entries. A link can show a contrast, a methodological boundary or the use of the same case. Absence of a link is not proof of independence. No study was rerun for this consolidation. External monitoring, the independent graphical programme, the full evidence archives and other unincorporated side studies have no new scientific status here.

## Which question am I reading?

1. **Discovery IDs** such as H05 and R01 come from the living register. Read the precise claim before using its assessment. Established means supported in the stated comparison. Rejected names the specific rule or prediction that failed. Exhausted applies to a comparison unable to discriminate. Awaiting evidence names a missing witness. Partially resolved preserves an answered component and an open one. Open and actionable would apply to an entirely open entry with a feasible comparison. Also inspect the separate actionable flag on partial entries.
2. **Senior IDs** such as r1, r31 and r223 are different. Consult the [scientific view](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Candidate_Scientific_View.json), then the dated recovery, current reading and relevant post-recovery notes in the [question register](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Question_Register.json). Original measurements and verdicts retain their historical scope. Keep the [reconciliation notes](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Reconciliation.md) beside the dated results.
3. **Routes** such as 3-02 group related questions in the [recovery register](../../../SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v8.8.50/Recovery_Register.json). A completed procedure can leave a question unanswered. Follow the [Priority 1](../../PRIORITY_1_PARAGRAPH_INTERIORS/README.md) and [Priority 2](../../PRIORITY_2_PHYSICAL_RESUMPTION/README.md) closeouts separately.

The historical audit counted 249 answered at scope, 51 partly answered, 44 inconclusive and 54 untested here. The 149 historically routed rows include conditional and subsequently answered items. Fourteen completed procedures touched 49 rows, two photographic pilots still lack the intended answers and nine category 3 routes remain unstarted. There are 52 explicit current readings. In addition to the 49 recovery rows, r31 corrects denominators, r209 removes evidential weight from a placeholder and r226 points to the later bounded answer in r289. This review preserves those corrections. It supplies no combined total of unsolved historical questions.

## Reading copies

| File | Contents |
|---|---|
| [Evidence_Index.html](Evidence_Index.html) | Offline search across four collections. Download and open locally with JavaScript enabled. Select the relevant tab before searching. Exact IDs take precedence over mentions. Source links require repository access. |
| [CONSOLIDATION.json](CONSOLIDATION.json) | Structured reading copy containing the original 398 question objects, 41 dependency notes, 16 scientific-view topics, reading order and two new editorial collections. It contains no replacement compendium or activation metadata. |
| [CLAIMS.csv](CLAIMS.csv) | 56 specific assessments with inherited judgments, evidence, alternatives, reopening criteria, feasibility flags and source paths relative to Open Scientific Reconnaissance. |
| [SENIOR.csv](SENIOR.csv) | 398-row index with original verdict, current reading where supplied, otherwise the earlier bounded answer, recovery status and reverse links. The JSON retains the full fields. |
| [ROUTES.csv](ROUTES.csv) | 28 route-level comparisons, each with its actual Senior row IDs. Import IDs as text to preserve leading zeros and hyphens. |
| [DEPENDENCIES.md](DEPENDENCIES.md) | Reused evidence, newer extensions and limits on downstream conclusions. |
| [CHALLENGE.md](CHALLENGE.md) | Independent internal critique. The formal Elder Goblin review remains outstanding. |

## Verification

Use Python 3.10 or later. Run `python verify.py` in this directory for consistency and [checksum](SHA256SUMS) checks. Provide a checkout of the source revision as the optional argument to [verify.py](verify.py) to compare the embedded Senior records, notes, topics, route membership and 56 inherited titles and judgments directly against the source files.

The reading copy preserves the original source terminology, including build-stage labels. Authority remains with [Senior navigation](../../../00_AI_NAVIGATION/README_FIRST.md). All new dispositions and residual tests are editorial proposals. No changes to original verdicts, formal approvals, release status or reserved tests follow from this file.
