# URT-0 v0.1.3 coordinator review handoff

This is a construction-only, minimal durability successor. It does not create
or authorize attempt 3 and contains no scientific-execution authorization or
activation ticket.

## Freeze identities

- Composite execution-freeze ID: `c82bb9e7b82018483838dfcb1e783ceee1bf0de84dea5625eb2d9a6255f60fe7`
- Execution-freeze-manifest SHA-256: `a14ef4eaed9ac9e8e388939345832cc8f84110ef89659619b345172b36719e3d`
- Code-tree-manifest SHA-256: `2e1fc9124c4c0ad3ecc4482fdd15169ec28dd46858f7d2ba4efc495498d44e32`
- Deterministic archive SHA-256: `34c588a365721e99235ba0d7c07579a17630042059c5481507cd7a18d2b16bbe`

## Compact old to new delta

| Control | v0.1.2 | v0.1.3 |
|---|---|---|
| Completed encrypted arm | Volatile until whole attempt finished | Immediately committed to ChatGPT Library and considered durable only after exact identity/version readback plus byte-count/SHA equality |
| Host interruption | Volatile arm progress lost | Same attempt continues from the authenticated contiguous encrypted-arm prefix |
| Rerun boundary | No recoverable completed-arm prefix | Completed arms never rerun or reseal; only the first unfinished arm, then later unfinished arms, execute |
| Mid-arm checkpoint | None | None; unchanged |
| Receipts and reveal | Three delayed receipts, then atomic joint reveal | Byte-for-byte unchanged |
| Custody architecture | ChatGPT Library ticket custody | Same backend also stores encrypted arm objects; no new custody layer or durable prefix index |

## Validation

- `30/30` bounded synthetic infrastructure tests passed; full suite not rerun.
- Authenticated v0.1.2 archive SHA-256: `261c4b6e04ab7a9ac50abd3316567f678e968c08bcbe28df9b2ef7ab5446b3af`.
- `98` protected scientific/package entries are byte-identical; zero mismatch.
- Frozen runner flow outside six named durability interfaces is semantically identical.
- Scientific firewall, freeze verification, deterministic archive reproduction,
  archive extraction, and extracted-package reverification all passed.
- Accepted ChatGPT Library preflight reused: `241172480` bytes, SHA-256
  `aea8cc120e6a0dec4d376cfbedf4948622eb1fd9d2d9846a784ed7b5c637f63b`.

Attempt 2 remains frozen as consumed with no outcome exposed or recovered.
Attempt 3 is neither activated nor executed. No scientific source was opened,
no decision-bearing metric was computed, and no U1/U2/U3 result was exposed.
