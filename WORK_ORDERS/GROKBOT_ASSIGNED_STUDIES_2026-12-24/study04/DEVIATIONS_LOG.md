# Study #4 deviations log

**Date:** 24 December 2026  
**Source:** Voynich Checker's final review of Study #4 preregistration v3 and addendum v2  
**Scope:** filing record only. This log does not edit any hashed preregistration, addendum or code file. It authorizes no scoring. `new_test_authorized` remains `false`.

Hashed files this log leaves unchanged:

- `STUDY_04_PREREGISTRATION_v3_2026-12-24.md` · SHA-256 `08438f291f3a83c01a4d3e5c365ceca22de2ce977cdc24d6ce2aefe4eba134b8`
- `addendum/STUDY_04_ADDENDUM_v2_2026-12-24.md` · SHA-256 `96f611014214781b3ec5fb4da80e1c325d73476e49b67a02123ee556a1036ab0`
- `addendum/SHA256SUMS` · SHA-256 `33e3efdde2336e7d503a9a52569f5664a4dd9d103d5f974d14f45e408a049a10`

## 1. Short generator corpus stops the whole run

**Preregistration §11.3:** a generator corpus with fewer than the compared stratum's bifolio count in blocks is not used and is reported.

**Filed runner:** if a generator corpus is short, the pre-scoring check fails and the whole run stops (`STOPPED_PRESCORING_CHECK`) before anything is scored or interpreted.

**Classification:** conservative deviation. Stopping is stricter than dropping and reporting the short corpus. The hashed preregistration and code are left as filed.

## 2. `--skip-controls` cannot yield PASS

**Filed runner:** `--skip-controls` bypasses the pre-scoring check and skips specificity. Specificity is then recorded as `UNDERPOWERED` with reason `controls skipped`. The gate requires specificity `SPECIFIC` for `PASS`, so a run with that flag can never yield `PASS`.

**Reporting rule:** a run with `--skip-controls` must never be reported as a study result.

The hashed runner is left as filed.
