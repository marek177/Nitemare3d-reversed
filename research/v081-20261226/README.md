# Nitemare 3D research v0.81 — evidence closure checkpoint
**Date:** 2026-12-26  
**Scope:** research, provenance, certifiable byte intervals, unresolved DOS/Win16 behavior. **No production gameplay changes.**

## Version boundary
The executable reconstruction continues to identify as **v0.78**; this is a **research v0.81** checkpoint. The intent is preservation and verification of original DOS 2.0 and Win16 behavior. The DOS/Win16-to-PE32 ports remain paused; no HD, multiplayer, replacement gameplay or Daybreak-dependent tasks are included.

## Reconciled evidence (verified from repository as of this checkpoint)
| Source | Result | Limitation |
| --- | --- | --- |
| [v0.80 December 19 report](../v080-20261219/REP_REVIEW_20261219.md) | 71 REP writes; 62 **conditional** disjointness cases and 9 unresolved, previously 58/13 | No new L6/DEEP VERIFIED; conditionally safe does not mean all paths verified |
| [v0.80 record](../v080-20261219/README.md) | 423 evidence rows (301 marked new); 2,583 historical abstract cases | Not a fresh original-game trace; do not treat row counts as distinct functions or bytes |
| Historical unknown registry (v573–v579, external materials) | 159 OPEN / 23 PARTIAL / 4 UNKNOWN / 4 BLOCKED = 190 (last reported) | Not recomputed from a canonical v580 registry here |
| Historical NON-CODE classification | 57,206 classified / 57,295 candidate NON-CODE bytes; 89 not classified in 15 intervals | Classification is distinct from full semantic DEEP verification |
| New Dec 24 U73/U74 investigations (ChatGPT Library) | Possible GUARD axis-order and object scan omissions under modeled transitions and assumed bounds | These are *conditional / synthetic counterexamples*, not proven original gameplay divergences |
| v580 candidate and D008–D010 claims | Mentioned in project workstream | Not imported or hash-validated in this GitHub checkpoint; do not silently certify changes |

## New v0.81 code
- [Evidence interval validator](../../tools/n3d_v081_evidence_ledger_audit.py) consumes a JSON ledger and checks: reference image metadata, interval bounds, status/kind vocabulary, duplicate/overlap intervals, gaps, nonempty evidence references and explicit DEEP prerequisite check claims.
- [Unit tests](../../tests/test_n3d_v081_evidence_ledger_audit.py) cover gap metrics, overlapping ranges, DEEP prerequisites, command-line success and failure.
- Validator **does not independently certify** a single byte. It deliberately reports `deep_verified_independently_certified_bytes: null`; proof review requires the original image, provenance, complete CFG/dataflow, and valid evidence.
- A zero error count is a **valid ledger shape only**, not a 1:1 parity or verified-code measurement.

## Reproduce
```bash
python3 -m unittest discover -s tests -p 'test_n3d_v081_evidence_ledger_audit.py' -v
python3 tools/n3d_v081_evidence_ledger_audit.py research/v081-20261226/example_ledger.json
```
Exit code: 0 valid structure, 1 ledger errors, 2 unreadable or malformed file. The example uses a **synthetic 16-byte image**, never the original executable.

## Priority order (no Daybreak)
1. **B092 original runtime T0–T6:** acquire authenticated *unpatched* DOS 2.0 captures; without captures, preserve BLOCKED and move to independent static work.
2. **89 candidate UNKNOWN NON-CODE bytes / B002:** re-evaluate interval ownership, BSS/padding and all reads/writes; no promotions on historical labels alone.
3. **9 REP writes:** complete missing DF, segment, destination capacity, pointer aliases, caller entry provenance and actual reachable paths. The current 62 remain conditional.
4. **PARTIAL / UNKNOWN registry:** attack demonstrably resolvable dependencies first; avoid repeated negative tests and already statically certified facts.
5. **Renderer:** real 320×200 indexed framebuffer and 768 DAC matched capture, first divergence, no equivalence claim from synthetic comparisons.
6. **SAVE/LOAD / DEMO / OBJECT / GUARD:** reproducible first-frame state after LOAD, clock and RNG order, dynamic object order and projectile/damage provenance. Treat modeled GUARD/Object scan failures as hypotheses until original runtime evidence.
7. **Win16 1.10:** FAR, WinG, DISPDIB and MFC dependencies only where they clarify original behavior; do not resume PE32 implementation.

## Acceptance and change control
A closure must identify an exact build SHA-256, address base and interval; distinguish CODE/DATA and actual executable semantics; identify upstream producers and downstream consumers and all reachable paths; record edge cases and side effects; attach reproducible scripts/trace/expected-vs-actual. For synthetic tests, say **synthetic**.

Do not increment overall percentage from historical 99%-style estimates, count overlapping bytes twice, or treat conditional REP evidence as L6/DEEP VERIFIED. Publish new unique byte counts only after source-consistent deduplicated reconciliation.

## External references
Independent analyses such as `vs-sr-dev/pc-nitemare3d-doc` and `rubymatrix/nitemare3d-hd` may help cross-check hypotheses. Their reported results are not authoritative proof of DOS 2.0 code without local reproduction.
