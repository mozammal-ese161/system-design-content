"""Writes episodes/ep08-strategy/slides/slides.json from script.md."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from script_notes import build_deck  # noqa: E402

EP = Path(__file__).resolve().parents[2] / "episodes/ep08-strategy"
spec = [
    ("1.", "The problem: a growing if / else", ["Delivery fee: flat, then distance, then free above 500", "Every new rule edits the old method", "Hard to test one rule alone", "Checkout knows every fee rule"]),
    ("2.", "The idea", ["Each way of doing it goes in its own class", "All classes look the same from outside", "Strategy interface + concrete strategies + context", "New rule = new class"]),
    ("3.", "The Dart code", ["abstract interface class FeeStrategy", "FlatFee, DistanceFee, FreeAboveAmount", "Checkout holds a strategy, no if / else", "Swap the strategy at runtime"]),
    ("4.", "The Dart way: functions as strategies", ["typedef FeeFunction = double Function(OrderSummary)", "Function: tiny and stateless", "Class: has fields, several methods, or needs a name", "Seen in Flutter: sort, ListView.builder"]),
    ("5.", "When to use it, and when not to", ["Use: long if / switch on a type, new variants expected", "Use: test variants alone or swap at runtime", "Skip: two simple branches that never grow", "Trade-off: more classes; someone must choose"]),
    ("6.", "Recap and practice", ["Problem: growing if / else", "Solution: one interface, one class per rule", "Exercise: add a rush hour surcharge", "Next: Factory pattern"]),
]
deck = build_deck(EP / "script.md", "Episode 8 - Strategy Pattern", spec)
(EP / "slides/slides.json").write_text(json.dumps(deck, indent=1, ensure_ascii=False))
print(len(deck["slides"]), "slides")
