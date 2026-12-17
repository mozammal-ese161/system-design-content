import subprocess, sys, tempfile, unittest
from pathlib import Path

TOOL = Path(__file__).parent / "check_script.py"


def run(text, lo, hi):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(text)
    return subprocess.run(
        [sys.executable, str(TOOL), f.name, "--min-words", str(lo), "--max-words", str(hi)],
        capture_output=True, text=True,
    )


class CheckScriptTest(unittest.TestCase):
    def test_within_range_passes(self):
        self.assertEqual(run("word " * 100, 50, 150).returncode, 0)

    def test_too_short_fails(self):
        self.assertNotEqual(run("word " * 10, 50, 150).returncode, 0)

    def test_too_long_fails(self):
        self.assertNotEqual(run("word " * 200, 50, 150).returncode, 0)

    def test_cue_lines_are_not_counted(self):
        text = "[ON SCREEN: ignore these four words]\n" + "word " * 60
        self.assertEqual(run(text, 50, 70).returncode, 0)


if __name__ == "__main__":
    unittest.main()
