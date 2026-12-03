import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sessionwill


class SessionWillTests(unittest.TestCase):
    def test_resume_requires_will(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                sessionwill.resume_session(Path(tmp))

    def test_close_then_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sessionwill.close_session(root, "Ship the gate", ["Keep tests"], ["Flaky CI"])
            text = sessionwill.resume_session(root)
            self.assertIn("goal: Ship the gate", text)
            self.assertIn("- Keep tests", text)
            self.assertIn("- Flaky CI", text)

    def test_blank_goal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                sessionwill.close_session(Path(tmp), "  ", [], [])

    def test_blank_risk_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                sessionwill.close_session(Path(tmp), "Goal", ["ok"], [" "])

    def test_will_without_goal_cannot_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "WILL.md").write_text("# empty\n", encoding="utf-8")
            with self.assertRaises(RuntimeError):
                sessionwill.resume_session(root)


if __name__ == "__main__":
    unittest.main()
