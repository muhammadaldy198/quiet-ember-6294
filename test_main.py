import os
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(REPO, "main.py")
OUT = "/output/entry.txt"
EXPECTED = "I told my boss I'd finish today, and \"today\" has been under review for three days."


class TestEntryGate(unittest.TestCase):
    def run_prog(self):
        if os.path.exists(OUT):
            os.remove(OUT)
        r = subprocess.run([sys.executable, MAIN], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(OUT, "rb") as f:
            raw = f.read()
        return raw.decode("utf-8"), raw

    def test_gate_1_to_140_utf8_nonblank_one_line(self):
        text, raw = self.run_prog()
        self.assertTrue(1 <= len(text) <= 140, len(text))
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)
        self.assertEqual(text, text.strip())
        self.assertEqual(raw.decode("utf-8"), text)

    def test_subject_is_missing_deadline_excuse(self):
        text, _ = self.run_prog()
        self.assertIn("today", text)
        self.assertTrue(text.count(".") >= 1)

    def test_exact_text_deterministic(self):
        self.assertEqual(self.run_prog()[0], EXPECTED)
        self.assertEqual(self.run_prog()[0], EXPECTED)


if __name__ == "__main__":
    unittest.main(verbosity=2)
