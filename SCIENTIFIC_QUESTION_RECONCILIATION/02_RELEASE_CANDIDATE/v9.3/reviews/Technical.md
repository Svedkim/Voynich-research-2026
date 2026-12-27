# Senior v9.3 · Technical review

**PASS for candidate integrity.** No technical blocker found in these bytes. Senior v9.2 remains active under authority v2.2. This review grants no approval, installation right or research authority.

| Object | Pinned identity |
| --- | --- |
| Scientific source revision | `d0c63c6713ed9441f9643a6dbae8650b55a1f6ed` |
| ZIP · 7,924,496 bytes | SHA-256 `9b83c2852ac0e8452f36925eb85473d494b3049660095732b9983665c428654d` |
| Sole member | `voynich_project_compendium_v9.3_CANDIDATE.json` |
| JSON · 53,068,794 bytes | SHA-256 `680bac8a6d00cb8eaf0921c19c1862eb4d74d1043f9ef9c5dd5bf62cb8e40e79` |
| Recovered v9.2 JSON · 48,568,762 bytes | SHA-256 `ac9a194331fba24a95d0d48c6a21b279e01954d68cf8ff47155f7185e395d52e` |

## Independent checks

- The archive passed CRC, member-name and size checks. Strict UTF-8 decoding and duplicate-key checks passed. Re-encoding the parsed member reproduced its bytes. A separate local rebuild using the supplied builder reproduced the ZIP and five generated JSON files byte for byte.
- All 693 parent roots remain in order. Only `project_metadata` changed. Removing the eleven additions and restoring the saved metadata recovered the active parent byte for byte. I also reconstructed that parent from its seven Git-verified parts.
- Registry 1.56 covers each of 704 roots once. All 68 live pointers resolve to 65 roots. Six release-control pointers changed. Every primary successor agrees with its declared set. The 257 declared edges are acyclic. Only registry 1.55 → 1.56 was added.
- All 398 questions and 56 claims retain their parent records, dispositions and interpretations. The 17 finding cards link reciprocally to the historical records and eleven studies. Bounded updates affect 24 questions and five claims. These are editorial links.
- All 116 study paths and Git object IDs match the supplied source tree. The eleven study entries match its register. Local copies of all 53 archive files or parts matched their Git IDs. The eleven complete archives matched their stated SHA-256 digests. I checked 28 crosswalk members and 76 photographic or limiting-result members byte for byte, plus the expanded hashes of all 30 evidence series.
- The 1,572 photographic observations and 17 limiting results have unique IDs and valid source row references. I recomputed group intersections and reference-edge membership for all 58,615 records. The 1,897 exact, 2,647 covered and 322,710 touching record–edge associations match the stored sets. These nested counts include repeat use.

## Qualifications

The inherited navigation and pause, old validation profile and dated candidate labels have historical scope. The v9.3 proposal preserves the four-view order, eight holds, Physical Boundary closure and Junior independence. The archive alone cannot establish current authority. Use the detached authority and receipt, and retain the external evidence tables for address-level lookup.

Finding F13 concerns M-1–f108. Its prior-counts file is held in the IPR-1 archive. The source index distinguishes the study under discussion from the archive owner. The three historical crosswalk inputs also match their later Git objects at the scientific source revision.

This is an AI technical review of local artifacts against supplied reference objects. It does not verify a future publication or installation, repeat the studies, assess every historical semantic rule or supply independent manuscript evidence.

## Reproduce the checks

From the candidate directory run `python3 -B reviews/Technical.py .` with Python 3.10 or newer. The companion `Technical.sha256` pins 33 reviewed files relative to this directory. The package-wide checksum list has a separate scope. The test reconstructs the parent against its pinned digest and recalculates the overlap relations. For direct comparisons with source archives, pass a clean checkout of the scientific source revision as the second argument. The review used the supplied tree, indexed parent slices and matching local archive parts. The optional checkout interface was not exercised here.
