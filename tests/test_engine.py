import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["K8S_INVESTIGATOR_DB"] = str(Path(tempfile.mkdtemp()) / "test.db")

import engine  # noqa: E402
import app  # noqa: E402


class DiagnosisTests(unittest.TestCase):
    def test_three_incidents_exist(self):
        self.assertEqual([i["id"] for i in engine.INCIDENTS],
                         ["crashloopbackoff", "oomkilled", "imagepullbackoff"])

    def test_crashloop_diagnosis_with_evidence(self):
        r = engine.investigate("crashloopbackoff")
        self.assertTrue(r["matched"])
        self.assertIn("PAYMENT_GATEWAY_URL", r["root_cause"])
        self.assertTrue(any("FATAL" in e for e in r["evidence"]))
        self.assertEqual([s["step"] for s in r["steps"]],
                         ["read_pods", "read_events", "read_logs",
                          "match_runbook_skill", "conclude"])

    def test_oomkilled_diagnosis_with_evidence(self):
        r = engine.investigate("oomkilled")
        self.assertTrue(r["matched"])
        self.assertIn("512Mi", r["root_cause"])
        self.assertTrue(any("OutOfMemoryError" in e for e in r["evidence"]))

    def test_imagepull_diagnosis_with_evidence(self):
        r = engine.investigate("imagepullbackoff")
        self.assertTrue(r["matched"])
        self.assertIn("manifest unknown", r["root_cause"])
        self.assertTrue(any("manifest unknown" in e for e in r["evidence"]))

    def test_skill_files_exist_and_load(self):
        for inc in engine.INCIDENTS:
            self.assertTrue(engine.load_skill(inc).startswith("# Skill:"), inc["id"])

    def test_unknown_incident_raises(self):
        with self.assertRaises(KeyError):
            engine.investigate("nope")


class MemoryAuditTests(unittest.TestCase):
    def test_investigation_and_decision_persist(self):
        conn = app.db()
        cur = conn.execute(
            "INSERT INTO investigations(incident_id,root_cause,suggested_fix,confidence,created_at)"
            " VALUES(?,?,?,?,?)", ("oomkilled", "cause", "fix", "high", app.now()))
        inv_id = cur.lastrowid
        conn.execute(
            "INSERT INTO decisions(investigation_id,decision,note,decided_by,created_at)"
            " VALUES(?,?,?,?,?)", (inv_id, "approve", "ok", "tester", app.now()))
        conn.commit()
        rows = conn.execute("SELECT decision FROM decisions WHERE investigation_id=?",
                            (inv_id,)).fetchall()
        conn.close()
        self.assertEqual(rows[0]["decision"], "approve")


if __name__ == "__main__":
    unittest.main()
