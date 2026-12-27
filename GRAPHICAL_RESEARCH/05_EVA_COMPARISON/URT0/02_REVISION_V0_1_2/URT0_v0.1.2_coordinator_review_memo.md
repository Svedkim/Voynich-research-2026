# URT-0 v0.1.2 implementation-freeze review memo

Status: **outcome-blind infrastructure-only freeze candidate; scientific
execution prohibited pending explicit coordinator approval**.

## Exact candidate identities

- Composite execution-freeze ID:
  `854eeb6f60889ab29f5c33a92a835695bef94b714095166594185d4733b20dbb`
- Execution-freeze-manifest SHA-256:
  `76dfb1529054f60152373d06e9039c9b43cb9a49bdc16e43b9d765f48bd4ecd1`
- Code-tree-manifest SHA-256:
  `be3b5d7d33b24b84bfa5fcb2770719fad0b7e4953cce7bf3d2e0273041ae1fa7`
- Code-tree ordered-entry hash:
  `5ad303a469ff4a28ef5b08ca5b61f5f69be78095347ee0c6fafb403c5ff9966d`
- Deterministic 116-file archive SHA-256:
  `261c4b6e04ab7a9ac50abd3316567f678e968c08bcbe28df9b2ef7ab5446b3af`
- Durable-attempt-custody contract SHA-256:
  `5b433c10168cd2cbb787e35280bf206396f842af1c9109e6d8d97b73be062347`
- Durable-attempt-custody annex SHA-256:
  `420e3a1cd96ef9c36a27786a83b85d17edddaf9d5dc91fda4d0eade251d26e67`
- Frozen v0.1.1 interruption-disposition SHA-256:
  `90f84ec2b35194fe1072a1a1b12e3481b390b7a5d8a0176d96916a426bd876a4`

## Predecessor disposition

URT-0 v0.1.1 attempt `1` is consumed by
`RESOURCE_INTERRUPTION_WITHOUT_CODE_OR_DATA_CHANGE`. Its internal arm,
decision-bearing metric, sealed-container, completion-receipt, and runner-
ledger creation states are `UNKNOWN_NOT_RECOVERED`. No scientific outcome or
value was exposed or recovered. The disposition is governance evidence, not a
fabricated runner abandonment ledger. Attempt `1` cannot be resumed or reused;
the first eligible successor identifier is attempt `2`.

The v0.1.1 scientific authorization raw SHA-256
`6282f02308ac63974307f40509c5fc0eafd6e1a8c73b4cc42c43764ad0bee538`
is retired and non-transferable.

## Scientific-invariant parity

The authenticated 100-entry v0.1.1 archive
`f201a8008821abdadeb602501c0eb3ebf1a50ef9768250806793545feb8db04b`
was the comparison baseline. The transfer audit passed with zero protected
byte mismatches and no deletion. These frozen scientific commitments remain
exact:

- preregistration:
  `f24e8d8a001b3a5e16c5e4b4b839bc28bb8124fa4565eaaccfe0397a4437a17d`;
- approved execution annex:
  `96533e8c3d3f4bef95014cc43d4930a5bfc90d7c628084c1667e2f6e144fa4ee`;
- input manifest:
  `42d7ba41ae9a2fc49c4ccef56d416db50d660913ae3a84ecd410332f79514d7c`;
- random schedule:
  `8367c3b678b67c91e5adfc0ddb22b3addda3b64aea67cf3d327ede987d8ffa31`;
- environment manifest:
  `acf692615ad23894f71e72fbe3593970a78fb11135ffdf1a88dec4a89e45129f`;
- schema manifest:
  `8241fbfa97b6a3cb36c82d9c2cb29e04450e95580a81922ff99d23b43f60b438`;
- fixture manifest:
  `c67512b22f190f64d686f39e41e77913cabba8801c816b1cd2d41b9a1511aa06`;
- reveal-key fingerprint:
  `d73b7f218e59c88397e7ad5ae78d6f7db481fa679e299bde0185fd56a071abd9`.

No population, representation, estimator, seed, schedule, partition,
replicate count, bootstrap, quantile, threshold, arm gate, verdict, fixed
frame, sealing format, reveal rule, or claim ceiling changed.

## Outcome-blind validation

- 210 synthetic tests passed under Python 3.12.13 and the frozen environment
  in 102.060 seconds; failures/errors/skips: 0/0/0.
- Scientific-firewall static audit: PASS.
- Authenticated v0.1.1-to-v0.1.2 invariant-transfer audit: PASS.
- Deterministic archive was rebuilt independently and matched byte-for-byte.
- Real scientific sources were forbidden during the test run.
- Scientific execution performed: false.
- Decision-bearing metrics computed: false.
- Scientific outcome exposed: false.

## Custody guarantee and ceiling

The candidate provides
`DURABLE_ATTEMPT_IDENTIFIER_GOVERNANCE_WITH_COORDINATOR_SINGLE_DISPATCH_AND_CONFLICT_DETECTION`.
The activation ticket must be created, saved as a new external object, read
back by returned identity, hash-verified, materialized mode `0400`, and
dispatched once before the runner can read a scientific source. The exact
materialized inode is held under a nonblocking flock; direct and nested workers
have parent-death signals and private EOF sentinels.

The package does **not** claim server compare-and-set, a global/cross-host
lease, cryptographic proof of remote existence from local xattrs,
programmatic replay prevention after lease release, or durable sealed-
container custody. Coordinator single-dispatch and terminal-conflict review
are mandatory. Duplicate, divergent, conflicting, or uncertain custody state
is `CUSTODY_CORRUPT`: stop, reveal nothing, and do not retry.

## Requested coordinator disposition

Review all 16 `IRB-012-*` bindings in
`governance/URT0_durable_attempt_custody_annex_v0.1.2.json` and either reject
the candidate or approve the exact identities above. Recommended approval
text:

`APPROVED_INFRASTRUCTURE_ONLY_V0.1.2__DURABLE_ATTEMPT_IDENTIFIER_GOVERNANCE_WITH_COORDINATOR_SINGLE_DISPATCH_AND_CONFLICT_DETECTION__SCIENTIFIC_INVARIANTS_UNCHANGED__SCIENTIFIC_EXECUTION_NOT_YET_AUTHORIZED`

Approval of this package alone does not authorize science. A later execution
requires a new external scientific authorization binding the exact composite
ID and execution-manifest hash above, followed by a separately saved exact
attempt-`2` activation ticket. No activation ticket or successor scientific
authorization is bundled here.
