# Sources and reproducibility

[GitHub source manifest](repository.csv) · [Original Dropbox files](archives.csv) · [Pointers to unrecovered separate files](referenced_files.csv)

## Source identity

The starting [GitHub revision](../../../00_AI_NAVIGATION/PUBLIC_ARCHIVE.md#revision-b13d23401f) includes accepted work through Recovery 1-07. Senior navigation and authority v1.8 identify v8.8.49 as active. Its SHA-256 is `3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b`. The live Git blob was checked before use. The dated Batch I updates, recovery list and prior reports provide context. This package proposes no change to that authority.

All five original forensic JSONs and both execution ZIPs match their recorded v8.8.49 SHA-256 values. The [archive table](archives.csv) gives file aliases, full paths, revisions, byte counts, SHA-256, verified Dropbox hashes and the corresponding corpus keys. No original was edited.

| Input | Evidence used |
|---|---|
| concord.json | Page structure, block counts, upper/lower and L1/L2 intersections, original limits |
| bench.json | 82 adjacent comparisons, paragraph comparator results and benchmarks |
| diffusion.json | All eight global location lists, line 35 example, f111v comparison, construction fields and sensitivities |
| specific.json | 115 candidate registers, exact L1 trace, shared and exclusive sets, original reciprocal table |
| mix.json | 709→732 correction, distribution, eleven omission rows including baseline, external leaders, five-line trajectory, archived permutation results, three transitions |
| RRT1.zip | Protocol, exposure and correction, corrected f80r windows, cross-transcription checks and closeout |
| RRT2.zip | Closeout and sensitivities, source repetition census, immediate and later comparison rosters |

Additional supplied inputs were read at their original versions. Use the aliases below with the scripts.

| Alias | Original input | SHA-256 |
|---|---|---|
| Step4A.jsonl | voynich_step4a_line_records_v0.6.jsonl | `1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b` |
| Pack.txt | voynich_transliteration_corpus_pack_v1.txt | `8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52` |
| Historical Step 4B input | voynich_step4b_token_types_v0.7 (1).csv | `d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a` |

Step 4B is identified for provenance. Feature comparisons were taken from the saved results. Only the named passages of Step 4A and the ZL star and paragraph records were needed. No scorer, image review or candidate selection was repeated.

### Relevant corpus locations

- `scientific_question_reconciliation_v1_1` → recovery route 1-08, records r155–159 and dependency notes L04 and M03. `active_research_state_v1_78` → OBS-RS0, f116r notes, working theory and housekeeping. `evidence_dependency_graph_v0_21` → edges 37–41 and F116R nodes. `positional_step4a_v0_6.inventory.primary.within_line_adjacent_pairs` → 28,066.
- `rs0_recipe_stars_visible_entry_paragraph_crosswalk_v0_1` and `f116r_register_to_running_text_forensic_synthesis_v0_1` → structural crosswalk, fixed comparisons, provenance and discovery status.
- `post_RS_f116r_document_role_repertoire_synthesis_v0_1` and `rrt1_rrt2_f116r_integrative_discourse_synthesis_v0_1` → limits on interpretation and historical ranking.
- `rrt1_f80r_label_register_to_prose_broader_analogue_v0_2` and `rrt2_f116r_narrow_local_packet_adversary_v0_1` → decisions, input hashes and qualification of the competing explanations.

## Recovery limits

The [ten auxiliary pointers](referenced_files.csv) are original reported digests. Separate files were not located in the named directories or targeted searches. The narrative JSONs preserve the transition rows, selected external scores, full five-line trajectory, pair trace against the composite rival and summary ranks. They do not supply all competitors, executable scoring code, full weighting and tie rules for the composite rankings or a complete external line profile for L2. We preserve those ranks as reported and mark absent comparisons blank. The CSVs in this folder are retrospective extracts, without a claim to be the missing original files.

## Replay

Use Python 3.10 or later with assertions enabled. From this folder set the shell variable `S` to a read-only directory with the seven aliased files plus Step4A.jsonl and Pack.txt. The following commands send derived outputs to a temporary folder.

```sh
set -eu
D=$(mktemp -d)
python3 check_bridges.py "$S/concord.json" "$S/diffusion.json" "$S/specific.json" "$S/Step4A.jsonl" "$S/Pack.txt" > "$D/bridges.csv"
python3 check_bench.py "$S"
python3 check_transitions.py "$S/mix.json" "$S/Step4A.jsonl" "$S/Pack.txt"
python3 check_rrt.py "$S/RRT1.zip" "$S/RRT2.zip" "$S/diffusion.json"
python3 profile.py "$S" "$D"
for f in bridges.csv profile.csv occurrences.csv windows.csv profile.svg
do
    cmp "$D/$f" "$f"
done
```

[check_bridges.py](check_bridges.py) verifies per-passage inventories and bridge locations. [check_bench.py](check_bench.py) recovers score identities, leave-one-entry arithmetic and recorded benchmark comparisons. [check_transitions.py](check_transitions.py) counts opportunities for the saved three- and five-line windows. [check_rrt.py](check_rrt.py) checks the corrected label coverage and RRT2 rosters. [profile.py](profile.py) joins only the named references to saved lines, checks the two weighted positions, exports the [occurrences](occurrences.csv), [counts](profile.csv), [five-line records](windows.csv) and draws the [figure](profile.svg). No new test, change-point fit, optimized split, photograph or manuscript-wide search enters this recovery.
