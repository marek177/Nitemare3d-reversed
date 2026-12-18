# v0.80 research checkpoint — 19 Dec 2026

This evidence-only checkpoint consolidates historical DOS 2.0 certification passes 8–9 (7 Dec) and the instruction audit (10 Dec). PASS 7 is already present in the [7 Dec checkpoint](../v080-20261207/N3D-cert-pass7.json), with its eight FAR-call provenance records in [CFG_GAME_FAR_PROVENANCE.csv](../v080-20261207/CFG_GAME_FAR_PROVENANCE.csv); it is not duplicated.

All three imported JSON records identify image SHA-256 `e2efde70af9637fb233bcf4a8cb1cec736ffd81fa90998cc47834b3f54f1f297`. The current import parsed the complete text of these saved JSON records and checked instruction/REP audit row counts separately against the saved CSVs. JSON formatting is normalized; byte-identical archival custody and the binary hash itself were not independently verified. These are historical findings, not newly executed original-game tests.

## Historical certification records

| Source | Reported result | Boundary |
|---|---|---|
| [PASS 8](N3D-cert-pass8.json) | 13 instruction checks; 320 and 16 local menu-model cases | 92 and 8 cases reached the 100-step cap; coherent bounds, unchanged records and preserved registers are assumptions; not CPU emulation |
| [PASS 9](N3D-cert-pass9.json) | 7 instruction/text checks; 6 relocated calls; conditional DOS termination classification | Conditional nonreturn only; cleanup callbacks, stack and segment state assumed; other exit modes differ |
| [Instruction audit](metrics.json) | 423 evidence rows, 301 marked new versus the available evidence CSV; 2,583 abstract cases, 0 reported failures | No new L6 verifications; physical USER.SAV not checked |

PASS 8 and PASS 9 do not promote the 24 menu bytes or change the canonical unknown registry. PASS 8's cap-hit cases are not successful termination proofs.

## Cross-check of 10 Dec audit exports

The saved `evidence.csv` (version 10) contains 423 indexed rows: 301 marked True and 122 False in the new-versus-available column. The saved `rep_write_audit.csv` (version 15) contains 71 indexed rows: 58 CONDITIONAL_DISJOINT and 13 UNRESOLVED. These counts match the imported metrics record (version 181). No uniqueness, global reachability or semantic completeness is inferred from row counts. The abstract cases and failure total are historical reported metrics, not rerun by this checkpoint.

### REP-write frontier

| Status | Count |
|---|---:|
| CONDITIONAL_DISJOINT | 58 |
| UNRESOLVED | 13 |
| Total | 71 |

Conditional disjointness is not a proof over all entry paths. The unresolved groups are listed in [REP_OPEN.csv](REP_OPEN.csv), a derived triage register rather than a replacement for the master inventory. The three save/editor-related rows remain dependent on valid initial string and pointer provenance; the other ten lack a complete destination/count/direction/alias argument. Physical save-file provenance and original runtime behavior remain unverified.

## Scope and next work

- Preserve the prior v0.80 checkpoint and its evidence qualifications.
- No production code, original assets, new gameplay, multiplayer or HD features are included.
- No change to claimed reconstruction maturity (v0.78), research version (v0.80), or original-vs-reconstruction parity.
- No Daybreak passes; no new runtime tests performed.
- Next: prove the 13 unresolved REP records with caller/segment/count/direction provenance; reconcile save/editor assumptions with physical USER.SAV evidence before promoting status.

Source files: N3D-cert-pass8.json (saved version 0), N3D-cert-pass9.json (version 1), metrics.json (version 181), evidence.csv (version 10), rep_write_audit.csv (version 15). The full instruction inventory and external game-source archive were not imported or assessed.

## REP follow-up — 19 Dec 2026

[Original-image audit of all 13 frontier entries](REP_REVIEW_20261219.md) · [13-row status delta](REP_REVIEW_13.csv) · [new verification metrics](rep_review_metrics.json). Exact expanded-image hash and every REP opcode checked. Four conditional promotions on enumerated direct-call paths; derived frontier 62 conditional / 9 unresolved out of 71. Historical counts above are intentionally preserved. No new L6 or runtime parity claim.
