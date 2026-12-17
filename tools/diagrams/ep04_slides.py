"""Writes episodes/ep04-uml/slides/slides.json from script.md."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from script_notes import build_deck  # noqa: E402

EP = Path(__file__).resolve().parents[2] / "episodes/ep04-uml"
spec = [
    ("1.", "UML for Flutter developers", ["Why we draw: a shared language", "Class diagram = a photograph (structure)", "Sequence diagram = a video (behaviour)"]),
    ("2.", "Anatomy of a class box", ["Name / fields / methods", "+ public, - private (Dart: _name)", "<<interface>>, enum, mixin labels", "Show only what matters"]),
    ("3.", "The six relationships", ["Association: A has a B field", "Aggregation: part can live alone", "Composition: part dies with the whole", "Inheritance (extends) and implementation (implements)", "Dependency: used briefly, e.g. a parameter"]),
    ("4.", "Worked example: order system", ["Order -> Customer: association", "Order owns OrderItems: composition", "Order uses PaymentGateway: dependency", "CardGateway implements PaymentGateway"]),
    ("5.", "Anatomy of a sequence diagram", ["Participants and lifelines", "Solid arrow = call, dashed = return", "Time flows top to bottom", "alt block = if / else"]),
    ("6.", "Worked example: checkout flow", ["CartPage -> CartCubit -> OrderRepository -> PaymentGateway", "Returns flow back up", "Cubit emits success or failure", "Widget never talks to the gateway"]),
    ("7.", "Tips and recap", ["Keep diagrams to 5-10 boxes", "Draw before coding, update when it helps", "Never leave a diagram out of date", "Next: SOLID principles"]),
]
deck = build_deck(EP / "script.md", "Episode 4 - UML", spec)
(EP / "slides/slides.json").write_text(json.dumps(deck, indent=1, ensure_ascii=False))
print(len(deck["slides"]), "slides")
