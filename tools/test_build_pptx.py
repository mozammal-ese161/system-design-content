import json, subprocess, sys, tempfile, unittest
from pathlib import Path

from pptx import Presentation

HERE = Path(__file__).parent


def build(deck):
    d = Path(tempfile.mkdtemp())
    (d / "s.json").write_text(json.dumps(deck))
    r = subprocess.run([sys.executable, str(HERE / "build_pptx.py"), str(d / "s.json"), str(d / "o.pptx")],
                       capture_output=True, text=True)
    return r, d / "o.pptx"


def check(path):
    return subprocess.run([sys.executable, str(HERE / "check_pptx.py"), str(path)], capture_output=True, text=True)


def slide(title="T", bullets=("a",), notes="n"):
    return {"title": title, "bullets": list(bullets), "notes": notes, "image": None}


class BuildTest(unittest.TestCase):
    def test_builds_one_slide_per_entry(self):
        r, out = build({"title": "Deck", "slides": [slide("One"), slide("Two")]})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(Presentation(out).slides), 2)

    def test_notes_are_written(self):
        _, out = build({"title": "Deck", "slides": [slide(notes="say this")]})
        self.assertEqual(Presentation(out).slides[0].notes_slide.notes_text_frame.text, "say this")

    def test_too_many_bullets_rejected(self):
        r, _ = build({"title": "D", "slides": [slide(bullets=["x"] * 7)]})
        self.assertNotEqual(r.returncode, 0)

    def test_long_bullet_rejected(self):
        r, _ = build({"title": "D", "slides": [slide(bullets=["x" * 91])]})
        self.assertNotEqual(r.returncode, 0)

    def test_check_passes_good_deck(self):
        _, out = build({"title": "D", "slides": [slide()]})
        self.assertEqual(check(out).returncode, 0)

    def test_check_flags_empty_notes(self):
        _, out = build({"title": "D", "slides": [slide(notes="")]})
        self.assertNotEqual(check(out).returncode, 0)


if __name__ == "__main__":
    unittest.main()
