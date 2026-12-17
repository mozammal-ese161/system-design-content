"""Writes episodes/ep01-introduction/slides/slides.json from script.md."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from script_notes import build_deck  # noqa: E402

EP = Path(__file__).resolve().parents[2] / "episodes/ep01-introduction"
spec = [
    ("1.", "System Design in Dart", ["Episode 1: Introduction", "For Flutter developers", "Narrated in Bangla"]),
    ("2.", "What is system design?", ["Deciding how parts are organised", "How the parts talk to each other", "Good design = the next change is cheap"]),
    ("3.", "Two levels: HLD and LLD", ["HLD: servers, databases, scaling", "LLD: classes and code structure inside one app", "This series is LLD"]),
    ("4.", "Where design shows up in Flutter", ["Cubit + widget: observer idea", "Repository: abstraction", "Testing: replaceable dependencies", "Interviews: think in responsibilities"]),
    ("5.", "The change that hurts", ["Version 1: if / else for each payment type", "Every new type edits old code", "Version 2: one PaymentMethod interface", "Every new type adds new code"]),
    ("6.", "Three myths about design", ["Myth: big diagrams before coding", "Myth: more classes is better", "Myth: patterns are only for big companies"]),
    ("7.", "Roadmap", ["1. OOP (episodes 2-3)", "2. UML (episode 4)", "3. SOLID (episodes 5-6)", "4. Patterns and case studies (episodes 7-15)"]),
    ("8.", "How to follow along", ["Watch, then run the code", "Change it, break it, fix it", "Learn the problem, not the pattern name", "Every design has trade-offs"]),
    ("9.", "Recap and next episode", ["Design keeps change cheap", "LLD is our focus", "Next: OOP pillars with Dart examples"]),
]
deck = build_deck(EP / "script.md", "Episode 1 - Introduction to System Design", spec)
(EP / "slides/slides.json").write_text(json.dumps(deck, indent=1, ensure_ascii=False))
print(len(deck["slides"]), "slides")
