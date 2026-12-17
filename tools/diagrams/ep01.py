"""Generates Episode 1 diagrams. Run: python3 tools/diagrams/ep01.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from excalidraw_lib import arrow, label, rect, scene  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "episodes/ep01-introduction/diagrams"


def roadmap():
    els = [label("title", 20, 10, "Series roadmap: four stages", 28)]
    stages = [
        ("s1", "1. OOP", "Eps 2-3", "#a5d8ff"),
        ("s2", "2. UML", "Ep 4", "#b2f2bb"),
        ("s3", "3. SOLID", "Eps 5-6", "#ffec99"),
        ("s4", "4. Patterns + case studies", "Eps 7-15", "#ffc9c9"),
    ]
    x = 20
    for i, (id_, name, eps, color) in enumerate(stages):
        w = 300 if i == 3 else 200
        els += rect(id_, x, 100, w, 90, name, color)
        els.append(label(id_ + "_e", x + 10, 205, eps, 18))
        if i:
            els.append(arrow(f"a{i}", stages[i - 1][0], id_))
        x += w + 70
    return scene(els)


def lld_vs_hld():
    els = [label("title", 20, 10, "HLD vs LLD", 28)]
    els += rect("hld", 20, 100, 360, 70, "HLD: the whole system", "#ffd8a8")
    els += rect("h1", 20, 210, 360, 60, "Servers, databases, caches", "#fff4e6")
    els += rect("h2", 20, 300, 360, 60, "Scaling to millions of users", "#fff4e6")
    els += rect("lld", 480, 100, 360, 70, "LLD: inside one app (this series)", "#a5d8ff")
    els += rect("l1", 480, 210, 360, 60, "Classes and responsibilities", "#e7f5ff")
    els += rect("l2", 480, 300, 360, 60, "Design patterns, clean code", "#e7f5ff")
    els += [arrow("ah1", "hld", "h1"), arrow("ah2", "h1", "h2"),
            arrow("al1", "lld", "l1"), arrow("al2", "l1", "l2")]
    return scene(els)


OUT.mkdir(parents=True, exist_ok=True)
for name, doc in (("what-is-design", roadmap()), ("lld-vs-hld", lld_vs_hld())):
    (OUT / f"{name}.excalidraw").write_text(json.dumps(doc, indent=1))
    print("wrote", name)
