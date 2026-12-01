# v0.79 — Vanilla PASS 000–211 — evidence import, 2026-12-01

This is a partial evidence import, not a claim that 212 passes have been verified. The expanded PASS 000–134 library archive contains 135 entries, of which 13 have partial material or a task and 122 lack individual records. The new register preserves that distinction and records later available artifacts.

## SEQDEF and IMG
Historical Win16 1.10 FUN_1010_4B86: object SEQDEF = 0x0800 + (0x100 + objectId)*0x5A. Low bank 0x0800–0x61FF; high bank 0x6200–0xBBFF; end 0xBC00. PASS 136 archive reports 512 synthetic offsets and 46,080 bytes checked; mutation to 0x0008 rejected at selector zero. PASS 137 archive reports synthetic fixture checks; baseline accepts interior directory pointer and SEQDEF/frame overlap, strict candidate rejects both. Both are reconstructions, not production build or original asset parity. Original archives not uploaded in this import.

## VEC / MAP / IMG evidence
Imported Python scripts and CSV results from the library: PASS 184,185,186,187,196. CSV text is recovered from the library reader, not asserted byte-identical to source. Scripts use historical /mnt/data paths and require the original data archive; no execution or parity verification performed during import.

## Open items
PASS 160 and 162 are task descriptions only. Missing individual reports, including PASS 211, remain NOT_RECOVERED, not failed. Do not promote historical reports or synthetic tests to DEEP_VERIFIED for original game behavior. Production code has not been changed.

Sources: Nitemare3D_PASS_000-134_expanded.zip, Nitemare3D_PASS136_SEQDEF.zip, Nitemare3D_PASS137_IMG.zip, and individual library CSV/Python files.
