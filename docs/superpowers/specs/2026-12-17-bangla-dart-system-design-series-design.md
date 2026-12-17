# Bangla System Design Series (Dart / Flutter) — Design

Date: 2026-12-17
Status: draft, awaiting approval

## Intent and why

The user wants to publish a Bangla-narrated system design (low-level design) video series for Flutter developers, modelled on the structure of Coder Army's "System Design Full Course" playlist (https://www.youtube.com/playlist?list=PLQEaRBV9gAFvzp6XhcNFpk1WdOcyVo9qT), but taught in Dart with a Flutter lean. The user will record the videos themselves. This project produces everything they need to record: per-episode narration script, written doc, Excalidraw diagrams, PPTX slide deck, and runnable Dart sample code.

Audience (user said "lean toward Flutter"; level is the author's assumption): Flutter developers who know basic Dart and want to learn OOP, SOLID, design patterns and LLD case studies, including for interviews.

## Source structure (15 episodes in the playlist RSS feed, verified; playlist may grow)

1. Introduction to System Design
2. OOP real-world examples: pillars, abstraction, encapsulation
3. Inheritance and polymorphism
4. UML: class and sequence diagrams
5. SOLID principles, part 1
6. SOLID principles, part 2
7. Case study: Google Docs / document editor
8. Strategy pattern
9. Factory pattern (simple, factory method, abstract factory)
10. Singleton pattern
11. Case study: Zomato-style food delivery app
12. Observer pattern
13. Decorator pattern
14. Case study: notification engine
15. Command pattern

## Goals

- One folder per episode, same order and numbering as the source playlist.
- Each episode contains: `script.md`, `doc.md`, `diagrams/*.excalidraw`, `slides/episode-NN.pptx`, `code/` Dart sample.
- Original Dart/Flutter examples and original wording; structure follows the playlist, content is not a translation of the source videos.
- All written material (scripts, docs, slides, diagram labels) is in plain English. The user narrates it in Bangla themselves, so scripts are written to be easy to speak and translate on the fly: short sentences, technical terms kept as-is.
- Length targets: concept episodes 15–25 minutes; case-study episodes (7, 11, 14) 40–60 minutes. Script length, slide count and code size are sized to these.
- Dart samples run with `dart run`; Flutter-flavoured samples (Cubit, repository, widgets) follow the user's Flutter rules.

## Non-goals

- Recording, editing or publishing videos.
- Translating or reproducing the source creator's scripts, slides or case-study solutions.
- Distributed-systems (HLD) topics; the source playlist is LLD.

## Anti-goals (failure even if technically complete)

- English scripts that are dense or idiomatic and therefore hard to narrate in Bangla.
- Examples that are the source's examples with Dart syntax swapped in.
- Diagrams that don't open or are unreadable in Excalidraw.
- Dart code that doesn't compile or breaks the Flutter rules below.

## Constraints

- Working directory: `/Users/exabyting/Desktop/work/system_design_content/` (not a git repo).
- Slides: .pptx files generated locally (python-pptx or similar), one per episode, with a consistent theme; the user edits them in PowerPoint/Keynote. Content is English, so font issues are minimal; use a widely available font.
- Excalidraw diagrams are hand-authored JSON and cannot be visually rendered by the builder; the user will open and tidy them.
- User's global Flutter rules apply to all Flutter code: widget file max 150 lines; one widget class per file; widget classes not builder methods; UI logic in cubit/state; immutable Equatable state with `copyWith`; no `BuildContext` passed around; `isClosed` guard before emit; `flutter_lints` clean.
- Always respond to the user in English; series content is also written in English (narrated in Bangla by the user).

## Approaches considered

- **A. Pilot first, then batch** — build one or two episodes fully, get feedback, then apply to the rest in groups. Slower start, corrections made once. **Chosen by the user.**
- B. All 15 at once — fastest, but a style miss means redoing everything.
- C. Outline first — cheapest scope check, but doesn't reveal script tone or slide look.

## Decisions made with the user

- Audience leans Flutter (user's words).
- Written content in English; user narrates in Bangla (user's words: "You need not write Bangla, write in English")
- Episode length: 15–25 min concept, 40–60 min case studies
- Slides as PPTX (user first chose Google Slides, then switched to PPTX/PPT on 2026-12-17).
- Approach A (pilot first).

## Builder's calls (the author's proposals, not user-agreed)

- Pilot episodes: 1 (intro), 4 (UML) and 8 (Strategy) to test script style, slide look and diagram quality.
- Script style: conversational English with short sentences, so it is easy to narrate in Bangla. Pilot feedback covers tone.
- Examples: Zomato becomes a food-order flow with Cubit and repository; Google Docs becomes an editor with undo/redo using Command; the notification engine uses Observer and Strategy with local/push notifications.
- Code layout: pure-Dart package (`dart run`, `dart analyze`) for OOP, SOLID and pattern samples; a separate Flutter app for the Flutter-flavoured parts (Cubit, repository, widgets), verified with `flutter analyze`/`flutter test`. Which episodes need Flutter is decided per episode.
- Pilot gate: after the pilot I stop and wait for the user's feedback on script tone, slide look and diagram quality before producing more. I also add one pattern episode (Strategy, ep 8) to the pilot so code-heavy content is tested.
- Slides: generated as .pptx with a script kept in the repo; each slide has speaker notes matching the script section. Layout is validated by opening the file programmatically (slide count, no empty placeholders); visual polish is the user's tidy-up.
- Case-study topics follow the playlist (Google Docs, Zomato, notification engine) but class design, code and wording are original; the source's solutions are not consulted.
- Diagrams: kept simple (boxes, arrows, short labels) and validated as parseable JSON; the user does a visual tidy-up in Excalidraw.
- After the pilot, remaining episodes batched as: fundamentals (2–3), SOLID (5–6), patterns with their case studies (7–15).
- Use the 15 found videos; extra videos are added the same way later.

## Left to the builder

- Exact script length and timestamp format per episode.
- Slide count and visual theme (kept consistent across episodes).
- Package name and layout of the Dart package.
- Excalidraw layout and colours.
