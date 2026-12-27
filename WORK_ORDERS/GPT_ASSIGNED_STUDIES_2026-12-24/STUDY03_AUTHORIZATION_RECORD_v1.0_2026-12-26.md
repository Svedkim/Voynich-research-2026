# Study #3 authorization record (v1.0, 26 Dec 2026)

On 26 Dec 2026 at 11:41 Oslo, Kim Svedberg authorized the following for Study #3 only. Study #3 is the design locked at v1.4: commit `9e2f595b6946c98c61da5a9206a74ab8003b6b88`, SHA-256 `1ffad3b2460bf72b3b767405f9529e600eb85532e081845faa40e954cdfc5546`. See `STUDY03_DESIGN_LOCK_NOTE_v1.0_2026-12-26.md`.

| Flag | Value for Study #3 |
|---|---|
| `new_test_authorized` | `true` |
| `wider_spacing_exception` | `true` |
| `olchedy_screen_authorized` | `true`, as a narrow automatic screen only, with no census |

## Scope and limits

- These authorizations apply to Study #3 v1.4 only. They do not extend to Study #1 (parked), to any other study, or to any amended version of Study #3.
- The olchedy screen is the deterministic, fail-closed eligible/ineligible screen defined in v1.4. It does not authorize the separate olchedy census, which stays on hold.
- The other Senior holds, the overlap freeze (f75v, f84r, f108, Quire 20) and the closure of Physical Boundary stay in force.
- Execution follows v1.4 exactly. The first steps are the frozen execution manifest and the two pre-run checks: the row crosswalks (`STOP_ROW_FRAME_UNVERIFIED`) and the literal-sign specifications (`STOP_LINK_SPEC_UNPINNED`). If either fails, the run stops and the failure is reported. No changes are made mid-run.
