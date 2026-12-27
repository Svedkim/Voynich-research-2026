# Freeze and Consolidate memo · status and erratum · 25 December 2026

This note sits beside the archived memo [`VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_2026-12-24.md`](VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_2026-12-24.md). The memo file is unchanged.

## Status

The memo header still reads “Draft for Kim Svedberg's review.” That label is historical.

On 24 December 2026 Kim Svedberg adopted sections 2, 3, 4 and 5 as working rules for Senior. Section 6, choosing a future direction, remains advisory until Kim picks one. That adoption is recorded in [PR #6](VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_2026-12-24.md) and in [`AGENTS.md`](../../AGENTS.md).

## Erratum · Section 2 conflates two tests

Section 2 of the archived memo places “the signal drops to ~51% across line turns” immediately after the Quire 20 within-line swap figures (71.88% facing characters versus 54.94% whole adjacent groups). Those figures come from two different tests. [PR #8](VOYNICH_FREEZE_AND_CONSOLIDATE_MEMO_STATUS_AND_ERRATUM_2026-12-25.md) separated them in [`README_FIRST.md`](../../00_AI_NAVIGATION/README_FIRST.md) and [`START_HERE.json`](../../00_AI_NAVIGATION/START_HERE.json). The memo text was left as filed.

Keep the two tests separate:

1. **Q20 within-line swap test** ([Grey Mass](../GREY_MASS_INVESTIGATION_v9.0/README.md)). Facing characters identify recorded order 71.88% of the time versus 54.94% for whole adjacent groups, on 4,901 within-line exchanges. These are two scoring methods on the same within-line choices, not a within-line versus across-line contrast. A four-state shared boundary condition captures 71.66%. Grey Mass §3 records that *The Forme of Cury* scores 75.88% and *The Accomplisht Cook* 71.09%, and alternative-label controls reverse the ranking in two recipe texts, so 54.94% is the unusual Q20 figure.

2. **Two-join boundary test** ([Boundaries.md](../BOUNDARY_AND_INTERIOR_INVESTIGATION_v9.0/detail/Boundaries.md)). Facing-character pairing scores 62.29% at ordinary within-line spaces, 51.78% at drawing markers, and 51.07% across same-paragraph line turns manuscript-wide. On Quire 20 alone the same test scores 64.72% at ordinary spaces versus 50.08% at line turns. On a like-for-like basis, immediate pairing loses most of its advantage at line turns. A small residual is possible. A line turn is a physical break, not a compositional boundary.

This note changes no adopted baseline figure, retired branch, freeze, hold, or preregistration rule.
