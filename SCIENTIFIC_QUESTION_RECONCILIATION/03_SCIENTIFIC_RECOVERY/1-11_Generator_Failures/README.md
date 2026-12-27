# 1-11 · What the failed generators still tell us

**Scientific recovery for author review · 14 December 2026 · Senior v8.8.49**

**None of the eleven generators reproduced both the vocabulary profile and the way related spellings cluster around lines and paragraphs.** Seven failed outright on both. The other four failed one and either matched or partly matched the other. This holds even when the disputed internal grammar requirement is left aside.

The result narrows the explanations that work **as implemented**. It gives no evidential preference to a meaningful manual, a hybrid system or a nonsemantic process. The July preference remains part of the historical record. Its November withdrawal stands.

![Original Step 4D ratings for all eleven implementations. Each row has a failure in at least one of the first two columns. The final column counts saved simulations with no repeated five-token type.](matrix.svg)

The eight colored columns show the original family decisions. The last column reports a single component of the phrase test. See the [full definitions and model procedures](tournament.md) and [176 numerical comparisons](comparisons.csv).

## Three results that change the interpretation

**The models received much of the organization they appear to reproduce.** Each filled the same 32,052 positions on 3,986 lines. Page, line and paragraph structure came from the manuscript. The boundary kernel learned from the observed word-edge transitions and closely matched their mutual information. Yet it produced only 8.82 repeated trigram types per 10,000 windows against 39.44 observed. The hierarchical local model matched nearby resemblance and the paragraph contrast while missing the edge dependence. These are informative limitations of the two implementations.

**Long verbatim phrases are scarce, but the five-token zero is easy to reproduce.** None of 16,383 within-line windows repeated. Nine generators produced that result in all 30 draws, including both token bags. Even the plain copy-and-modify model produced it 29 times. The deficit in identical tokens immediately across line breaks remains a separate finding.

**Stronger claims sometimes survived.** Terminal-form scores transferred to several interruption settings. Other proposed transfers failed or remained uncertain. The 41 selected nonpromotions and 17 illustrative rows were never a complete sample of stronger claims. They cannot establish a general failure rate or a single cause.

## Reading guide

| Question | Evidence and decision |
|---|---|
| r350 · What failed? | [Tournament](tournament.md) · [Exact recurrence](phrases.md) · [Follow-up mechanisms](mechanisms.md) |
| r41 · What did July infer? | [Ten historical proposals and the November correction](history.md) |
| r167 · Is there a general pattern? | [All 17 illustrations and denominator limits](topology.md) · [63 historical outcome records](outcome_index.csv) |
| What survives across the work? | [Scientific constraints](constraints.md) · [Question dispositions and proposed updates](dispositions.md) |
| How can the results be checked? | [Sources and retrospective extraction](sources.md) |

This completes the final existing-evidence recovery in the current programme. The original decisions and source records stand. No generator was rerun, no sealed evaluation was opened and no corpus reconciliation or independent integrated reassessment was started.
