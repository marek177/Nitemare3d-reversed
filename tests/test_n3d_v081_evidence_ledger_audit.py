import importlib.util
from pathlib import Path
import tempfile
import json
import subprocess
import sys
import unittest

TOOL = Path(__file__).resolve().parents[1] / "tools" / "n3d_v081_evidence_ledger_audit.py"
spec = importlib.util.spec_from_file_location("n3d_v081_audit", TOOL)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class V081AuditTests(unittest.TestCase):
    def template(self, rows):
        return {"image_bytes": 16, "image_sha256": "a" * 64, "intervals": rows}

    def row(self, a, b, status="PARTIAL", **kw):
        return {"start": a, "end": b, "kind": "DATA", "status": status, **kw}

    def test_partition_and_gaps(self):
        r = module.audit(self.template([self.row(0, 4), self.row(8, 12)]))
        self.assertEqual(r["unique_covered_bytes"], 8)
        self.assertEqual(r["uncovered_bytes"], 8)
        self.assertEqual(r["gaps"], [{"start": 4, "end": 8}, {"start": 12, "end": 16}])
        self.assertEqual(r["status_bytes"]["PARTIAL"], 8)
        self.assertFalse(r["errors"])

    def test_overlap_fails_closed(self):
        r = module.audit(self.template([self.row(0, 5), self.row(4, 7)]))
        self.assertTrue(any("overlap" in x for x in r["errors"]))

    def test_deep_requires_proof(self):
        r = module.audit(self.template([self.row(0, 4, "DEEP_VERIFIED")]))
        self.assertTrue(r["errors"])
        ok = module.audit(self.template([self.row(0, 4, "DEEP_VERIFIED",
                                          evidence=["sha256:example"],
                                          blockers=[], checks={"layout": True, "semantics": True})]))
        self.assertFalse(ok["errors"])
        self.assertIsNone(ok["deep_verified_independently_certified_bytes"])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "ledger.json"
            path.write_text(json.dumps(self.template([self.row(0, 16)])), encoding="utf-8")
            cmd = [sys.executable, str(TOOL), str(path)]
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            path.write_text(json.dumps(self.template([self.row(0, 18)])), encoding="utf-8")
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 1)

if __name__ == "__main__":
    unittest.main()
