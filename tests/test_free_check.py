"""Run disposable suites through the public CLI, without Codex or an API key."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "mcp-free" / "triobol.py"


class CheckTest(unittest.TestCase):
    def run_case(self, source, status, calls):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "test_example.py").write_text(
                "import unittest\nclass Demo(unittest.TestCase):\n"
                "    def test_total(self):\n        " + source + "\n", encoding="utf8")
            result = subprocess.run([sys.executable, "-I", "-B", str(SCRIPT), "check"],
                                    cwd=tmp, text=True, capture_output=True, timeout=15)
            self.assertEqual(result.returncode, status, result.stderr)
            self.assertEqual(result.stderr.count("[Triobol review_result]"), calls)
            self.assertIn("Ran 1 test", result.stderr)

    def test_success(self):
        self.run_case("self.assertEqual(2+2, 4)", 0, 0)

    def test_failure(self):
        self.run_case("self.assertEqual(2+2, 5)", 1, 1)

    def test_error(self):
        self.run_case("raise ValueError('demo')", 1, 1)
