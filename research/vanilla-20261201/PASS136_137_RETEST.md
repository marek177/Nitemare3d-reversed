# v0.79 — PASS 136/137 independent harness rerun (2026-12-01)

Executed extracted archive scripts in a Linux container with g++ C++20, -Wall -Wextra -Werror, plus Python geometry test. All three ZIP CRC checks passed. SHA256SUMS verification completed for the expanded archive.

## Archive SHA-256

- Nitemare3D_PASS136_SEQDEF.zip: b845c936e7068832029a2a5910f87ce0245a121a5e6f0bbdf5e6f5378c49d804
- Nitemare3D_PASS137_IMG.zip: 9d39f8fe4e3a8b21548fc640b3e2538590ff3ecda6d47ebbab9f4239a4cb4e64
- Nitemare3D_PASS_000-134_expanded.zip: 7ba92d07f6af68323a37d10e607fe49833f945b851ccbf664aa72cad43865dae

## Observed stdout

```text
PASS 512 offsets / 46080 bytes (layout harness)
FAIL selector 0 offset 8
Mutation detected as expected
PASS 46080 bytes and 512 rows; physical pixel
short directories: REJECT
truncated pixel: REJECT
truncated header: REJECT
interior directory pointer: ACCEPT seq=1 frames=1
SEQDEF/frame overlap: ACCEPT seq=1 frames=2
PASS 46080 bytes and 512 rows; physical pixel
short directories: REJECT
truncated pixel: REJECT
truncated header: REJECT
interior directory pointer: REJECT
SEQDEF/frame overlap: REJECT
Ran 1 test in 0.000s
OK
```

The mutation failure is expected. Baseline accepts two malformed fixtures; strict variant rejects both. Status: VERIFIED for synthetic harness rerun only; no original executable or original asset parity inferred. No production changes. The ZIP archives themselves are not yet imported.
