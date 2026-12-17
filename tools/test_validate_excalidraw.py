import json, subprocess, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from excalidraw_lib import arrow, rect, scene  # noqa: E402

TOOL = Path(__file__).parent / "validate_excalidraw.py"


def validate(doc):
    with tempfile.NamedTemporaryFile("w", suffix=".excalidraw", delete=False) as f:
        json.dump(doc, f)
    return subprocess.run([sys.executable, str(TOOL), f.name], capture_output=True, text=True)


def good_scene():
    return scene(rect("a", 0, 0, 100, 50, "A") + rect("b", 200, 0, 100, 50, "B") + [arrow("ab", "a", "b")])


class ValidateTest(unittest.TestCase):
    def test_valid_file_passes(self):
        self.assertEqual(validate(good_scene()).returncode, 0)

    def test_duplicate_ids_fail(self):
        doc = good_scene()
        doc["elements"].append(dict(doc["elements"][0]))
        self.assertNotEqual(validate(doc).returncode, 0)

    def test_dangling_arrow_binding_fails(self):
        doc = scene(rect("a", 0, 0, 100, 50, "A") + [arrow("ax", "a", "missing")])
        self.assertNotEqual(validate(doc).returncode, 0)

    def test_wrong_type_fails(self):
        doc = good_scene()
        doc["type"] = "other"
        self.assertNotEqual(validate(doc).returncode, 0)

    def test_text_container_must_exist(self):
        doc = good_scene()
        doc["elements"][1]["containerId"] = "nope"
        self.assertNotEqual(validate(doc).returncode, 0)

    def test_rect_returns_shape_and_bound_text(self):
        els = rect("a", 0, 0, 100, 50, "Hello")
        self.assertEqual([e["type"] for e in els], ["rectangle", "text"])
        self.assertEqual(els[1]["containerId"], "a")
        self.assertEqual(els[1]["text"], "Hello")


if __name__ == "__main__":
    unittest.main()
