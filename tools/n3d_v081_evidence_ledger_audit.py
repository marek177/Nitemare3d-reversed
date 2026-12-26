#!/usr/bin/env python3
"""Evidence-bounded interval audit for Nitemare 3D research v0.81.

This tool validates claims and partitions, not the original game's semantics.
Input: JSON with image_sha256, image_bytes, intervals list.
Each interval has start (inclusive), end (exclusive), status, kind,
evidence (list), blockers (list). Byte ranges cannot overlap.
"""
import argparse
import json
import re
import sys
from pathlib import Path

STATUSES = {"UNASSESSED", "CLASSIFIED", "PARTIAL", "DEEP_VERIFIED", "UNKNOWN", "BLOCKED"}
KINDS = {"CODE", "DATA", "TABLE", "POINTER", "CONSTANT", "FILL", "LIBRARY", "MIXED", "UNKNOWN"}
HASH = re.compile(r"^[0-9a-f]{64}$")

def address(value):
    if isinstance(value, bool):
        raise ValueError("boolean address")
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        return int(value, 0)
    raise ValueError("invalid address")

def audit(data):
    errors = []
    size = data.get("image_bytes")
    fingerprint = data.get("image_sha256")
    if not isinstance(size, int) or isinstance(size, bool) or size <= 0:
        errors.append("image_bytes must be a positive integer")
        size = 0
    if not isinstance(fingerprint, str) or HASH.fullmatch(fingerprint.lower()) is None:
        errors.append("image_sha256 must be 64 hex digits")
    entries = []
    for i, item in enumerate(data.get("intervals", [])):
        try:
            start, end = address(item["start"]), address(item["end"])
            status, kind = item["status"], item["kind"]
            evidence, blockers = item.get("evidence", []), item.get("blockers", [])
            if not (0 <= start < end <= size):
                raise ValueError("outside image or empty")
            if status not in STATUSES or kind not in KINDS:
                raise ValueError("invalid status or kind")
            if not isinstance(evidence, list) or not all(isinstance(v, str) and v.strip() for v in evidence):
                raise ValueError("evidence must be a list of nonempty references")
            if not isinstance(blockers, list) or not all(isinstance(v, str) and v.strip() for v in blockers):
                raise ValueError("blockers must be a list of nonempty references")
            if status == "DEEP_VERIFIED":
                if not evidence or blockers:
                    raise ValueError("DEEP_VERIFIED needs evidence and no blockers")
                checks = item.get("checks", {})
                if not isinstance(checks, dict) or not checks or any(v is not True for v in checks.values()):
                    raise ValueError("DEEP_VERIFIED requires explicit successful applicable checks")
                # Even a complete record is only a candidate, pending independent proof review.
            entries.append((start, end, status, kind))
        except (KeyError, TypeError, ValueError, AttributeError) as exc:
            errors.append(f"interval[{i}]: {exc}")
    entries.sort()
    for prev, cur in zip(entries, entries[1:]):
        if cur[0] < prev[1]:
            errors.append(f"overlap: [{prev[0]},{prev[1]}) and [{cur[0]},{cur[1]})")
    totals = {status: 0 for status in sorted(STATUSES)}
    for start, end, status, _ in entries:
        totals[status] += end - start
    union = 0
    for start, end, _, _ in entries:
        union += max(0, end - max(start, union))
        # Ranges are sorted but not necessarily contiguous. Track actual merged end separately below.
    cursor = 0
    gaps = []
    for start, end, _, _ in entries:
        if start > cursor:
            gaps.append({"start": cursor, "end": start})
        cursor = max(cursor, end)
    if cursor < size:
        gaps.append({"start": cursor, "end": size})
    unique_bytes = size - sum(g["end"] - g["start"] for g in gaps)
    return {
        "schema": "n3d-evidence-ledger-audit-v081",
        "image_bytes": size,
        "unique_covered_bytes": unique_bytes,
        "uncovered_bytes": size - unique_bytes,
        "status_bytes": totals,
        "deep_verified_claimed_bytes": totals["DEEP_VERIFIED"],
        "deep_verified_independently_certified_bytes": None,
        "gaps": gaps,
        "errors": errors,
        "note": "The validator checks claim structure, never certifies semantics, source authenticity, reachability, or runtime parity."
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.ledger.read_text(encoding="utf-8"))
        report = audit(data)
        rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
        if args.out:
            args.out.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
        return 1 if report["errors"] else 0
    except (OSError, ValueError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
