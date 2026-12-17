import json, subprocess, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from excalidraw_lib import arrow, free_arrow, rect, scene  # noqa: E402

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

    def test_free_arrow_needs_no_shapes(self):
        doc = scene([free_arrow("m1", 0, 100, 200, 100)])
        self.assertEqual(validate(doc).returncode, 0)
        self.assertEqual(doc["elements"][0]["points"], [[0, 0], [200, 0]])

    def test_multiline_label_makes_taller_text(self):
        one = rect("a", 0, 0, 100, 100, "x")[1]["height"]
        three = rect("b", 0, 0, 100, 100, "x\ny\nz")[1]["height"]
        self.assertGreater(three, one)

    def test_arrow_heads_can_be_set_for_uml(self):
        a = arrow("a", "x", "y", end="triangle_outline", start="diamond")
        self.assertEqual(a["endArrowhead"], "triangle_outline")
        self.assertEqual(a["startArrowhead"], "diamond")

    def test_free_arrow_heads_can_be_set(self):
        a = free_arrow("a", 0, 0, 10, 0, end=None, start="diamond_outline")
        self.assertIsNone(a["endArrowhead"])
        self.assertEqual(a["startArrowhead"], "diamond_outline")


if __name__ == "__main__":
    unittest.main()
