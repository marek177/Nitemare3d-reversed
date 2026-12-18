# REP frontier follow-up — DOS 2.0, 19 Dec 2026

## Result
All 13 previously unresolved instruction offsets were checked against the exact expanded, unrelocated image, obtained from the user's saved N3D-UNFU.exe. Four entries have new **conditional** disjointness evidence on enumerated direct-call paths, nine remain unresolved. The derived 71-entry register is now 62 conditional / 9 unresolved, not 62 fully verified. The master registry and the historical metrics.json remain unchanged.

Build: 116606-byte source EXE, SHA-256 `552d250ef773014a7f56ecdd7939559005fa990ebc7a6e435e6a7a49d372f301`; expansion 171360 bytes, SHA-256 `e2efde70af9637fb233bcf4a8cb1cec736ffd81fa90998cc47834b3f54f1f297`. The two hashes and all 13 opcode locations were independently checked in this session. The input file is still packed internally; its raw MZ payload hash differs from the expanded image. The expansion used existing verified RLE reconstruction bounds (verify_v040), with 1670 custom relocation entries parsed. No binary or game assets are published.

## Evidence by group

| REP sites | Finding | Status |
|---|---|---|
| 0E24C, 0E250 | NUL scan and word/tail copy into editor local field | Unresolved; existing 41-byte condition not globally proven |
| 0E2A4 | fixed 40-byte REP plus adjacent one-byte copy from the editor local slot | Unresolved; record destination capacity / other callers |
| 14239, 1423D | NUL-inclusive append; all three relocation-backed direct call candidates enumerated | Conditional on stack/heap and string invariants below |
| 1426C, 14270 | NUL-inclusive copy; nine relocation-backed direct call candidates | Unresolved |
| 142B2 | bounded padding, count 3 at two relocation-backed direct callers | Narrow target-specific result only, unresolved globally |
| 14E84, 14E88 | caller-bounded buffered copy, 12637 | Unresolved; destination ownership |
| 14EB2, 14EB6 | single relocation-backed direct call 12DE9: 32-byte local stack fill | Conditional on valid disjoint stack |
| 18D52 | buffered read, count capped by remaining length | Unresolved; caller destination and offset invariants |

## New conditional evidence
- 14206 append routine: relocation-backed FAR callsites 1255C, 15733, 1575E. No raw near-relative call candidate in the inspected image scan below 1C000h. At 1255C the destination is BP-0C, with a preceding copy at 12540 of DS:2174. Initial common-segment strings at 2174 and 2176 are each a one-character NUL-terminated separator. With unchanged data and DS=SS, the branch to append is bypassed; if changed, this is not a proof of safety. At 15733 and 1575E the destination originates from the successful 104h allocation at 156ED; the component producer 14F1E receives count 103h at 157A1, which bounds its emitted component to 258 non-NUL bytes plus NUL. The one-character separator append fits 260 bytes. The next append is guarded by sum of string lengths <104h at 15752–15758; require the length sum not to wrap and valid NUL termination. Under DF=0, valid disjoint allocated heap, stable separator data, preserved pointers and the enumerated direct-call paths, the word and tail writes stay within the allocated object. Unknown indirect entrants are not excluded.
- 14E90 fill routine: only relocation-backed direct call 12DE9, with explicit destination BP-20, fill byte 0, count 20h. Enclosing caller 12C16 has a frame allocation parameter of 01B0h at 12C19. The alignment lead byte, word part and tail total exactly 32 bytes under DF=0, DS=SS and intact nonaliasing frame. This gives the same kind of valid-stack conditional disjointness used in the existing REP audit; indirect entries remain open.
- 14294 bounded pad: callers 14B10 / 14BCB each pass length 3, using DS:24B4 / 24B6. In the initial image, with DS relative 2771h, these words point to DS:24AC / 24B0, i.e. IMG:29BBC and 29BC0. The respective three-byte ranges avoid all 15 historical UNKNOWN intervals (89 bytes), provided the pointers are unchanged and DF=0. This does not establish a general absence of writes to common static data; the historical broader protected-region criterion and dynamic lifetime are not closed. No canonical promotion.

## Remaining direct-call and local-boundary evidence

14246 copy routine: direct relocated call candidates 12540, 1520C, 1523A, 15291, 152B2, 152C4, 1533A, 155F8, 1562B. The NUL scan is not an allocation-capacity proof. No closure without auditing the nine caller buffer origins.

14E64 copy: relocated FAR calls none in scan; local push-CS/call at 12637 verified, count bounded by unsigned minimum at 12622–1262F. Destination passed from BX and source from buffered pointer, so capacity/alias of the caller buffer is still open.

18D52: local routine begins 18D1E. Source pointer and current offset from CS fields; count capped by remaining length before REP at 18D52. 16 raw near-call candidates were found, not certified as complete CFG edges. Must establish coherent offset <= total length, valid nonwrapping buffer, DF, and ES:DI destination provenance for each reachable entry.

Editor group: use the already established local 41-byte slot model. The disk-input origin and terminator remain open; the save file was not executed or physically checked. A local count is not a proof of disjointness.

## Validation
13 original opcode checks succeeded. An abstract arithmetic check evaluated 131072 count/parity cases (all 16-bit lengths with two alignments), four padding-prefix cases, 90 capped-read cases with coherent offset/length and one fixed-copy count check. All passed. These are arithmetic invariants, not CPU emulation, executable reachability or new L6/DEEP_VERIFIED proofs.

[13-row evidence delta](REP_REVIEW_13.csv) · [metrics](rep_review_metrics.json). Original data and production game code unchanged. No Daybreak, new runtime or physical USER.SAV tests.
