# v0.80 — Vanilla evidence consolidation (2026-12-07)

This research checkpoint preserves original DOS 2.0 and Win16 1.10 behavior as the target; no HD features, multiplayer, new mechanics or production-engine changes. See [Vanilla policy](../vanilla-20261201/VANILLA_POLICY.md).

## Imported evidence
32 historical research artifacts: three Python certification scripts, five JSON results, four DEMO.1 CSV trace exports and twenty Markdown reports. Imported as text via the library reader, not asserted byte-identical to source. No original executable or game asset is distributed. Scripts require original local inputs and verify_v040; they have not been independently executed during this import.

## Evidence distinctions
- Certification passes 2, 4 and 5 record EXEPACK/image and relocation evidence. PASS 6 script separates all-offset opcode candidates from linear decoded candidates; neither is global CFG reachability nor a proof of function count.
- B004: MAP.2 class 2Eh hit changes the wall record, but player collision still consults the raw map ID and DS:D00C bit 04h. The connection to map-clearing routine IMG:104BE is unproven.
- The [route conflict](Nitemare3D-B004-MAP2-class2E-route-conflict.md) supersedes the earlier 32-step reachability claim in the hit-route report: Manhattan lower bound is 47, and the reproduced restricted BFS does not reach the key. Original gameplay reachability remains OPEN.
- DEMO.1 trace excerpts, DEMO.2/3 input checks are bounded historical evidence, not full replay parity.
- SEQDEF candidate remains on v0.79-img-seqdef-candidate, not merged; original asset validation outstanding.
- Complete certification JSON exports (passes 3 and 6) are now included; both were retrieved in contiguous line ranges and parsed successfully. Other unavailable reports remain excluded. No new DEEP_VERIFIED coverage percentage or full-game parity claimed.

## Original behavior only
Static models and diagnostic checks must not silently change original collision, animation, timing, malformed input handling or renderer behavior.

## Certification census addendum

PASS 3: 10,900 raw opcode candidates, 11 segment-impossible hits reported; not a decoded CFG. PASS 6: 100 raw indirect FAR CALL candidates, 39 linearly decoded; 90 raw indirect FAR JMP candidates, 3 linearly decoded. These are candidate counts, not verified reachability or function counts. Original analyses were not rerun in this import.

## Derived registers — certification passes 2–6

All five source JSONs share image SHA-256 e2efde70af9637fb233bcf4a8cb1cec736ffd81fa90998cc47834b3f54f1f297. Derived CSVs: [42 indirect FAR candidates](CFG_FAR_CANDIDATES.csv), [15 unknown intervals / 89 bytes](NONCODE_UNKNOWN_INTERVALS.csv), [five branch candidate reconciliations](CFG_BRANCH_RECONCILIATION.csv), and [27 band/opcode count rows](OPCODE_CENSUS_BY_BAND.csv). All preserve source limitations. PASS 5 disproves the wrap target from the known direct FAR entry at IMG:4C7E, not all possible computed entries. No original runtime, global CFG, function-boundary or semantic coverage claims added. These are local derived registers, not replacements for the master knowledge base.
