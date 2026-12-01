# v0.79 — Vanilla reconstruction scope

Target: original DOS 2.0 and Windows 1.10 behavior, separately by platform and version. No multiplayer, HD rendering, HD assets, new mechanics, modern graphics effects or imported HD runtime features. Nitemare3D HD is a research reference only; confirm each recovered algorithm against the corresponding original executable/data before claiming parity. Preserve original observable behavior, including bugs. Host-side diagnostics, synthetic tests and malformed-input validation must be distinguished from original game behavior; do not silently make strict validation a vanilla compatibility requirement.

## SEQDEF candidate
Historical PASS 134 evidence cites Win16 1010:4B86 and object offset 0x0800 + (0x100 + objectId)*0x5A. PASS 136 tests synthetic geometry only; PASS 137 tests synthetic malformed inputs only. Original executable instructions and original IMG files are not independently inspected in this checkpoint. The v0.79-img-seqdef-candidate branch remains a candidate; do not merge on synthetic evidence alone. No HD feature code imported.
