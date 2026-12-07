# v0.80 — Vanilla evidence consolidation (2026-12-07)

This research checkpoint preserves original DOS 2.0 and Win16 1.10 behavior as the target; no HD features, multiplayer, new mechanics or production-engine changes. See [Vanilla policy](../vanilla-20261201/VANILLA_POLICY.md).

## Imported evidence
30 historical research artifacts: three Python certification scripts, three JSON results, four DEMO.1 CSV trace exports and twenty Markdown reports. Imported as text via the library reader, not asserted byte-identical to source. No original executable or game asset is distributed. Scripts require original local inputs and verify_v040; they have not been independently executed during this import.

## Evidence distinctions
- Certification passes 2, 4 and 5 record EXEPACK/image and relocation evidence. PASS 6 script separates all-offset opcode candidates from linear decoded candidates; neither is global CFG reachability nor a proof of function count.
- B004: MAP.2 class 2Eh hit changes the wall record, but player collision still consults the raw map ID and DS:D00C bit 04h. The connection to map-clearing routine IMG:104BE is unproven.
- The [route conflict](Nitemare3D-B004-MAP2-class2E-route-conflict.md) supersedes the earlier 32-step reachability claim in the hit-route report: Manhattan lower bound is 47, and the reproduced restricted BFS does not reach the key. Original gameplay reachability remains OPEN.
- DEMO.1 trace excerpts, DEMO.2/3 input checks are bounded historical evidence, not full replay parity.
- SEQDEF candidate remains on v0.79-img-seqdef-candidate, not merged; original asset validation outstanding.
- Large certification JSON exports (pass 3 and 6) and other unavailable reports are not included. No new DEEP_VERIFIED coverage percentage or full-game parity claimed.

## Original behavior only
Static models and diagnostic checks must not silently change original collision, animation, timing, malformed input handling or renderer behavior.
