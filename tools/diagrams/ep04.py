"""Generates Episode 4 diagrams. Run: python3 tools/diagrams/ep04.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from excalidraw_lib import arrow, free_arrow, label, line, rect, scene  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "episodes/ep04-uml/diagrams"
RULE = "--------------------"


def class_diagram():
    els = [label("title", 20, 10, "Class diagram: order and payment", 26)]
    els += rect("customer", 20, 80, 240, 120, f"Customer\n{RULE}\n+ id: String\n+ name: String", "#b2f2bb")
    els += rect("order", 340, 60, 300, 180,
                f"Order\n{RULE}\n+ status: OrderStatus\n+ total: double\n{RULE}\n+ pay(gateway)", "#a5d8ff")
    els += rect("item", 720, 80, 260, 140,
                f"OrderItem\n{RULE}\n+ name, unitPrice\n+ quantity\n+ subtotal: double", "#ffec99")
    els += rect("gateway", 340, 340, 300, 110, f"<<interface>>\nPaymentGateway\n{RULE}\n+ charge(amount): bool", "#ffd8a8")
    els += rect("card", 340, 540, 300, 90, f"CardGateway\n{RULE}\n+ charge(amount): bool", "#ffc9c9")
    els += [arrow("r1", "order", "customer"),
            arrow("r2", "order", "item", start="diamond", end=None),  # composition
            arrow("r3", "order", "gateway", dashed=True),  # dependency
            arrow("r4", "card", "gateway", dashed=True, end="triangle_outline")]  # implements
    els += [label("l1", 270, 110, "placed by", 16), label("l2", 655, 110, "owns 1..*", 16),
            label("l3", 480, 280, "uses (dependency)", 16), label("l4", 480, 480, "implements", 16)]
    return scene(els)


def sequence_diagram():
    actors = [("page", "CartPage"), ("cubit", "CartCubit"), ("repo", "OrderRepository"), ("gw", "PaymentGateway")]
    xs = {a: 120 + i * 260 for i, (a, _) in enumerate(actors)}
    els = [label("title", 20, 10, "Sequence diagram: checkout", 26)]
    for a, name in actors:
        els += rect(a, xs[a] - 100, 60, 200, 60, name, "#a5d8ff")
        els.append(line(a + "_life", xs[a], 120, xs[a], 560))
    msgs = [("page", "cubit", "placeOrder()", False), ("cubit", "repo", "createOrder(cart)", False),
            ("repo", "gw", "charge(total)", False), ("gw", "repo", "accepted", True),
            ("repo", "cubit", "Order (paid)", True), ("cubit", "page", "emit(success)", True)]
    y = 180
    for i, (a, b, text, dashed) in enumerate(msgs):
        els.append(free_arrow(f"m{i}", xs[a], y, xs[b], y, dashed, end="arrow" if dashed else "triangle"))
        els.append(label(f"m{i}_t", min(xs[a], xs[b]) + 20, y - 28, text, 16))
        y += 60
    els.append(label("alt", 20, 580, "alt: if the gateway declines, the cubit emits failure instead", 18))
    return scene(els)


def relationships():
    els = [label("title", 20, 10, "UML relationships cheat sheet", 26)]
    rows = [
        ("Association", "A knows B (a field). Order -> Customer", "#b2f2bb"),
        ("Aggregation", "A has B, B can live alone. Team o-- Player", "#c3fae8"),
        ("Composition", "A owns B, B dies with A. Order *-- OrderItem", "#ffec99"),
        ("Inheritance", "B is a kind of A. extends", "#a5d8ff"),
        ("Implementation", "B fulfils the interface A. implements", "#d0bfff"),
        ("Dependency", "A uses B briefly (parameter). dashed arrow", "#ffc9c9"),
    ]
    glyphs = [  # (dashed, start head, end head) drawn between name and description
        (False, None, "arrow"), (False, "diamond_outline", None), (False, "diamond", None),
        (False, None, "triangle_outline"), (True, None, "triangle_outline"), (True, None, "arrow"),
    ]
    for i, (name, desc, color) in enumerate(rows):
        y = 80 + i * 90
        dashed, start, end = glyphs[i]
        els += rect(f"n{i}", 20, y, 220, 70, name, color)
        els.append(free_arrow(f"g{i}", 330, y + 35, 250, y + 35, dashed, end=end, start=start))
        els += rect(f"d{i}", 350, y, 550, 70, desc, "#f8f9fa")
    return scene(els)


OUT.mkdir(parents=True, exist_ok=True)
for name, doc in (("class-diagram-order", class_diagram()),
                  ("sequence-diagram-checkout", sequence_diagram()),
                  ("relationships-cheatsheet", relationships())):
    (OUT / f"{name}.excalidraw").write_text(json.dumps(doc, indent=1))
    print("wrote", name)
