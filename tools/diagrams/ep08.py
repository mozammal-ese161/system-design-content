"""Generates Episode 8 diagrams. Run: python3 tools/diagrams/ep08.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from excalidraw_lib import arrow, label, rect, scene  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "episodes/ep08-strategy/diagrams"
R = "--------------------"


def structure():
    els = [label("title", 20, 10, "Strategy pattern: delivery fee", 26)]
    els += rect("ctx", 300, 70, 300, 110, f"Checkout (context)\n{R}\n+ strategy: FeeStrategy\n+ total(order)", "#a5d8ff")
    els += rect("iface", 300, 270, 300, 100, f"<<interface>>\nFeeStrategy\n{R}\n+ feeFor(order): double", "#ffd8a8")
    els += rect("c1", 20, 470, 260, 80, f"FlatFee\n+ feeFor(order)", "#b2f2bb")
    els += rect("c2", 320, 470, 260, 80, f"DistanceFee\n+ feeFor(order)", "#b2f2bb")
    els += rect("c3", 620, 470, 280, 80, f"FreeAboveAmount\n+ feeFor(order)", "#b2f2bb")
    els += [arrow("a0", "ctx", "iface")] + [
        arrow(f"a{i}", f"c{i}", "iface", True, end="triangle_outline") for i in (1, 2, 3)]
    els += [label("t0", 460, 215, "holds one", 16), label("t1", 130, 400, "implements", 16),
            label("t3", 700, 400, "implements", 16)]
    return scene(els)


def before_after():
    els = [label("title", 20, 10, "Before and after", 26),
           label("b", 20, 70, "BEFORE: one method, many branches", 20),
           label("a", 520, 70, "AFTER: one class per rule", 20)]
    els += rect("old", 20, 120, 400, 260,
                "Checkout.total()\nif (flat) ...\nelse if (distance) ...\nelse if (freeAbove) ...\nnew rule = edit this method", "#ffc9c9")
    els += rect("ctx", 520, 120, 240, 80, "Checkout", "#a5d8ff")
    els += rect("iface", 520, 260, 240, 80, "<<interface>>\nFeeStrategy", "#ffd8a8")
    els += rect("n1", 820, 120, 200, 60, "FlatFee", "#b2f2bb")
    els += rect("n2", 820, 210, 200, 60, "DistanceFee", "#b2f2bb")
    els += rect("n3", 820, 300, 200, 60, "FreeAboveAmount", "#b2f2bb")
    els += rect("n4", 820, 390, 200, 60, "NEW rule = new class", "#fff3bf")
    els += [arrow("x0", "ctx", "iface")] + [
        arrow(f"x{i}", f"n{i}", "iface", True, end="triangle_outline") for i in (1, 2, 3)]
    return scene(els)


OUT.mkdir(parents=True, exist_ok=True)
for name, doc in (("strategy-structure", structure()), ("before-after-if-else", before_after())):
    (OUT / f"{name}.excalidraw").write_text(json.dumps(doc, indent=1))
    print("wrote", name)
