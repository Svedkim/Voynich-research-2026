# Study #3 design lock note (v1.0, 26 Dec 2026)

Status: DESIGN LOCKED. Execution NOT authorized.

## Sign-off

On 26 Dec 2026 at 11:40 Oslo, Kim Svedberg signed off the written design of:

- File: `WORK_ORDERS/GPT_ASSIGNED_STUDIES_2026-12-24/study03/Voynich_Study_03_Preregistration_v1.4_2026-12-26.md`
- Source commit: `9e2f595b6946c98c61da5a9206a74ab8003b6b88` (PR #19 head `92f5e87238938277978098057cba709456aacd49`)
- SHA-256: `1ffad3b2460bf72b3b767405f9529e600eb85532e081845faa40e954cdfc5546`

Any change to this file after this point needs a new, dated amendment. The locked text is not edited in place.

Review trail: PR #20 (combined review of v1.0), followed by Grok Bot reviews of v1.1, v1.2, v1.3 and v1.4. v1.4 met all four fixes requested on v1.3. Kim agreed that v1.4 was the final revision round, and remaining minor points are recorded here rather than in a v1.5.

## What this lock does NOT do

- `new_test_authorized` stays `false`. Running the study needs a separate, explicit authorization from Kim.
- `wider_spacing_exception` stays `false`. An exception to the wider spacing design hold is a separate decision for Kim.
- `olchedy_screen_authorized` stays `false`. Any olchedy screen needs Kim's separate, narrow authority, and no census is authorized.
- All eight Senior holds, the overlap freeze (f75v, f84r, f108, Quire 20) and the closure of Physical Boundary stay in force.

## Recorded conditions (dated notes, not revisions)

1. **Row crosswalks.** Before any execution lock, the three row crosswalks (v1.4 L80–84) must each be listed with path, version, SHA-256, schema, keys, coordinate convention and provenance, and must pass machine verification. Otherwise `STOP_ROW_FRAME_UNVERIFIED` applies.
2. **Literal-sign specifications.** Before any execution lock, the per-reading literal-sign specifications for ZL3b-n, IT2a-n and RF1b (v1.4 L257) must be frozen and hashed. Otherwise `STOP_LINK_SPEC_UNPINNED` applies.
3. **Reading of L119.** v1.4 L119 says "An excluded or geometrically missing row ends the §3.3 continuation chain". Read together with L212, where a missing edge censors the turn there, this means a missing row never leaves a turn intact.
4. **L151.** The reviewer's simulation probabilities quoted at v1.4 L151 are context only. GPT did not reproduce them, and they are not part of any rule.
5. **Design only.** This sign-off approves the design alone. The execution manifest and any author decisions are separate approvals.
