# System Design in Dart — Bangla-narrated series materials

Materials for a low-level-design (LLD) video series for Flutter developers. Everything is written in English; the presenter narrates in Bangla. The episode order follows the Coder Army "System Design Full Course" playlist, but all examples, code and wording are original.

Design: `docs/superpowers/specs/`. Plan: `docs/superpowers/plans/`.

## Layout

```
episodes/epNN-slug/   script.md, doc.md, diagrams/*.excalidraw, slides/*.pptx, code/
dart_samples/         pure-Dart package with the code for every episode
tools/                script length check, Excalidraw validator, PPTX builder/checker
```

## Episode status

| # | Episode | Status |
|---|---------|--------|
| 1 | Introduction to System Design | pilot, drafted |
| 4 | UML: class and sequence diagrams | pilot, drafted |
| 8 | Strategy pattern | pilot, drafted |
| others | see `episodes/README.md` | not started |

## Checks

```
.venv/bin/python -m unittest discover tools   # after: python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt
python3 tools/check_script.py <script.md> --min-words 2000 --max-words 3300
cd dart_samples && fvm dart test && fvm dart analyze
```

The Dart SDK comes from fvm (`.fvmrc`, Flutter 3.41.0 / Dart 3.11.0).
