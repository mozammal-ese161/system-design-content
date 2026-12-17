# Pilot Episodes (1, 4, 8) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce the complete materials (script, doc, Excalidraw diagrams, PPTX deck, Dart code) for Episodes 1 (Intro), 4 (UML) and 8 (Strategy), then stop for user feedback.

**Architecture:** One folder per episode under `episodes/`. Shared tooling in `tools/` (PPTX builder driven by a per-episode `slides.json`, Excalidraw JSON validator). Pure-Dart samples live in a single package `dart_samples/` (one `lib/epNN_*` folder per episode); Flutter-flavoured code, if an episode needs it, goes in a separate `flutter_samples/` app. Episodes 1 and 4 need no Flutter; Episode 8 (Strategy) uses pure Dart for the core and one small Flutter-style Cubit sample only if the executor installs Flutter.

**Tech Stack:** Markdown, Excalidraw JSON, Python 3 + python-pptx (in a venv), Dart SDK (`dart analyze`, `dart test`).

**Spec:** `docs/superpowers/specs/2026-12-17-bangla-dart-system-design-series-design.md`

## Global Constraints

- All written material (scripts, docs, slides, diagram labels) in plain English; the user narrates in Bangla. Short, speakable sentences; technical terms unchanged.
- Length targets: concept episodes 15–25 minutes (Episodes 1, 4, 8 are all concept episodes).
- Folder per episode, same order and numbering as the playlist: ep01 Introduction to System Design, ep04 UML (class and sequence diagrams), ep08 Strategy pattern.
- Each episode contains `script.md`, `doc.md`, `diagrams/*.excalidraw`, `slides/episode-NN.pptx`, `code/` Dart sample.
- Original examples and wording. Do not consult or reproduce the source creator's scripts, slides or solutions.
- Slides are .pptx with a consistent theme, a widely available font, and speaker notes matching the script section.
- Flutter rules for any Flutter code: widget file max 150 lines; one widget class per file; widget classes not builder methods; UI logic in cubit/state; immutable Equatable state with `copyWith`; no `BuildContext` passed around; `isClosed` guard before emit; `flutter_lints` clean.
- Commit messages carry no AI attribution. Push to `origin main` (public repo) after each task.
- Stop after Task 7 and wait for user feedback; do not start other episodes.

## Review Focus

- Script length does not match the target (e.g. 4,000 words for a 20-minute episode): scripts must land at roughly 130 spoken words/minute, i.e. 2,000–3,300 words for 15–25 minutes. Test: word-count check in Task 1.
- A `.excalidraw` file that is valid JSON but doesn't open (missing `type`, bad element ids, arrow bindings to non-existent ids). Test: validator in Task 2.
- A PPTX with an empty slide or empty speaker notes. Test: `tools/check_pptx.py` in Task 3.
- Dart sample that only compiles because of a stale SDK constraint, or prints different output from what the script claims. Test: each sample has a `dart test` asserting the output the script quotes.
- Slide text overflowing the slide (long bullets). Test: max 6 bullets and 90 characters per bullet enforced by the builder.

---

### Task 1: Repo scaffolding and shared checks

**Files:**
- Create: `README.md`, `episodes/README.md`, `tools/check_script.py`, `tools/test_check_script.py`

**Interfaces:**
- Produces: `check_script.py <path> --min-words N --max-words N` exits 0 when the word count is within range, else non-zero with a message. Used by Tasks 4–6.

- [ ] **Step 1: Write failing test** `tools/test_check_script.py` using `unittest`: `test_within_range_passes` (100 words, range 50–150 → exit 0), `test_too_short_fails` (10 words, min 50 → non-zero), `test_too_long_fails`.
- [ ] **Step 2: Run** `python3 -m unittest tools/test_check_script.py` → FAIL (module missing).
- [ ] **Step 3: Implement** `tools/check_script.py` (argparse; count words with `len(text.split())`; ignore lines starting with `[` cue markers).
- [ ] **Step 4: Run** the tests → PASS.
- [ ] **Step 5: Write `README.md`** (series goal, episode table with status, folder layout, how to run checks) and `episodes/README.md` (the 15 episodes in order with folder names `epNN-slug`).
- [ ] **Step 6: Commit and push** (`git add -A && git commit -m "Add scaffolding and script length check" && git push`).

### Task 2: Excalidraw validator

**Files:**
- Create: `tools/validate_excalidraw.py`, `tools/test_validate_excalidraw.py`, `tools/fixtures/valid.excalidraw`, `tools/fixtures/bad_binding.excalidraw`

**Interfaces:**
- Produces: `validate_excalidraw.py <file>...` exits 0 when every file has `type == "excalidraw"`, an `elements` list, unique element ids, and every arrow `startBinding/endBinding.elementId` and every `containerId` references an existing id; otherwise non-zero naming the problem.
- Produces (for Tasks 5–7): helper `tools/excalidraw_lib.py` with `rect(id, x, y, w, h, text) -> list[dict]` (rectangle plus bound text), `arrow(id, from_id, to_id) -> dict`, `scene(elements) -> dict`. Episode diagrams are generated by small scripts using this helper, so the JSON is structurally correct by construction.

- [ ] **Step 1: Write failing tests**: `test_valid_file_passes`, `test_duplicate_ids_fail`, `test_dangling_arrow_binding_fails`, `test_wrong_type_fails`.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement** the validator and `excalidraw_lib.py` (use the Excalidraw v2 file format: `{"type":"excalidraw","version":2,"source":"...","elements":[...],"appState":{},"files":{}}` with required element fields filled by the helper).
- [ ] **Step 4: Run** → PASS.
- [ ] **Step 5: Commit and push.**

### Task 3: PPTX builder and checker

**Files:**
- Create: `tools/build_pptx.py`, `tools/check_pptx.py`, `tools/test_build_pptx.py`, `tools/requirements.txt` (`python-pptx`)

**Interfaces:**
- Consumes: per-episode `slides/slides.json`: `{"title": str, "slides": [{"title": str, "bullets": [str], "notes": str, "image": str|null}]}`.
- Produces: `build_pptx.py <slides.json> <out.pptx>`; errors if a slide has more than 6 bullets or a bullet over 90 characters. `check_pptx.py <file.pptx>` exits non-zero if any slide has no title, or empty speaker notes.
- One theme for all episodes: 16:9, dark title bar, Calibri, accent colour constants at the top of `build_pptx.py`.

- [ ] **Step 1: Set up the environment**: `python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt`. Add `.venv/` to `.gitignore`.
- [ ] **Step 2: Write failing tests**: `test_builds_one_slide_per_entry`, `test_notes_are_written`, `test_too_many_bullets_rejected`, `test_long_bullet_rejected`, `test_check_flags_empty_notes`.
- [ ] **Step 3: Run** → FAIL.
- [ ] **Step 4: Implement** both scripts. Images (diagram PNG exports) are optional: if `image` is set and the file exists, place it on the slide; otherwise skip.
- [ ] **Step 5: Run** → PASS.
- [ ] **Step 6: Commit and push.**

### Task 4: Episode 1 — Introduction to System Design

**Files:**
- Create: `episodes/ep01-introduction/script.md`, `doc.md`, `diagrams/what-is-design.excalidraw`, `diagrams/lld-vs-hld.excalidraw`, `slides/slides.json`, `slides/episode-01.pptx`, `code/` (README only; this episode has no code)

**Content outline (from the spec; wording is original):** what "system design" means; LLD vs HLD and why this series is LLD; what the series covers (OOP, UML, SOLID, patterns, three case studies) in order; why Dart/Flutter developers need it (state management, repositories, testability); how to follow the series.

- [ ] **Step 1: Write `script.md`** with `[ON SCREEN: ...]` cues and section timestamps totalling 15–25 minutes. Run `python3 tools/check_script.py episodes/ep01-introduction/script.md --min-words 1800 --max-words 3300` → exit 0.
- [ ] **Step 2: Write `doc.md`** (same content as readable notes, with a summary and a "what to remember" list).
- [ ] **Step 3: Generate both diagrams** with a script using `tools/excalidraw_lib.py`; run `python3 tools/validate_excalidraw.py episodes/ep01-introduction/diagrams/*.excalidraw` → exit 0.
- [ ] **Step 4: Write `slides/slides.json`** (one slide per script section, notes = that section's narration), build with `tools/build_pptx.py`, run `tools/check_pptx.py` → exit 0.
- [ ] **Step 5: Update the episode table in `README.md`; commit and push.**

### Task 5: Episode 4 — UML: class and sequence diagrams

**Files:**
- Create: `episodes/ep04-uml/script.md`, `doc.md`, `diagrams/class-diagram-order.excalidraw`, `diagrams/sequence-diagram-checkout.excalidraw`, `diagrams/relationships-cheatsheet.excalidraw`, `slides/slides.json`, `slides/episode-04.pptx`, `code/` (Dart classes matching the class diagram)

**Content outline:** why UML; class diagram anatomy (name, fields, methods, visibility); relationships (association, aggregation, composition, inheritance, implementation, dependency) with one Dart snippet each; sequence diagram anatomy (lifelines, messages, return, alt block); worked example: a Flutter checkout flow (CartPage → CartCubit → OrderRepository → PaymentGateway) drawn as both diagrams.

**Interfaces:**
- Produces: `dart_samples/lib/ep04_uml/` containing `Order`, `OrderItem`, `Customer`, `PaymentGateway` (abstract interface class), `Order.total` getter; and `dart_samples/test/ep04_uml_test.dart`.

- [ ] **Step 1: Create the Dart package** `dart_samples/` if absent (`dart create -t package dart_samples`; see Task 0 note below if Dart is missing). Set SDK constraint to the installed major version.
- [ ] **Step 2: Write failing test** `ep04_uml_test.dart`: `order total sums item price times quantity` (two items → exact total) and `order refuses to be paid twice` (second `pay` throws `StateError`).
- [ ] **Step 3: Run** `dart test` → FAIL.
- [ ] **Step 4: Implement** the classes under `dart_samples/lib/ep04_uml/`; mirror the class diagram exactly (names, fields, methods). Copy a pointer from `episodes/ep04-uml/code/README.md` to the package path.
- [ ] **Step 5: Run** `dart test` and `dart analyze` → pass with no issues.
- [ ] **Step 6: Write `script.md`** (check with `check_script.py`, 1800–3300 words), `doc.md`, three diagrams (validate), slides (build + check).
- [ ] **Step 7: Update `README.md` status; commit and push.**

### Task 6: Episode 8 — Strategy pattern

**Files:**
- Create: `episodes/ep08-strategy/script.md`, `doc.md`, `diagrams/strategy-structure.excalidraw`, `diagrams/before-after-if-else.excalidraw`, `slides/slides.json`, `slides/episode-08.pptx`, `code/README.md`, `dart_samples/lib/ep08_strategy/`, `dart_samples/test/ep08_strategy_test.dart`

**Content outline:** the problem (if/else chain for delivery-fee or payment logic); the pattern (context, strategy interface, concrete strategies); original example: delivery fee calculation for a food order (`FlatFee`, `DistanceFee`, `FreeAboveAmount`); Dart specifics (a function type `typedef FeeStrategy = double Function(Order)` as the lightweight form vs an `abstract interface class`); when not to use it; how it relates to SOLID (open/closed; previewing episodes 5–6).

**Interfaces:**
- Produces: `abstract interface class FeeStrategy { double feeFor(OrderSummary order); }`, `class OrderSummary { OrderSummary({required this.subtotal, required this.distanceKm}); final double subtotal; final double distanceKm; }`, `class FlatFee implements FeeStrategy` (constructor `FlatFee(double amount)`), `class DistanceFee implements FeeStrategy` (`DistanceFee({required double perKm})`), `class FreeAboveAmount implements FeeStrategy` (`FreeAboveAmount({required double threshold, required FeeStrategy otherwise})`), `class Checkout { Checkout(FeeStrategy strategy); double total(OrderSummary o); }`.

- [ ] **Step 1: Write failing tests** in `ep08_strategy_test.dart`: `flat fee ignores distance` (FlatFee(30) → 30 for any distance); `distance fee is per km` (DistanceFee(perKm: 10), 3.5 km → 35); `free above threshold waives fee` (subtotal 600, threshold 500 → 0); `below threshold delegates to otherwise` (subtotal 400 → otherwise result); `checkout total adds fee to subtotal`; `strategy can be swapped at runtime` (same Checkout, new strategy, different total).
- [ ] **Step 2: Run** `dart test` → FAIL.
- [ ] **Step 3: Implement** under `dart_samples/lib/ep08_strategy/`, one class per file, plus a `main` example `dart_samples/bin/ep08_strategy.dart` that prints the totals quoted in the script.
- [ ] **Step 4: Run** `dart test`, `dart analyze`, and `dart run bin/ep08_strategy.dart`; the printed numbers must equal those in `script.md`.
- [ ] **Step 5: Write `script.md`, `doc.md`, diagrams, slides**; run all three checkers → exit 0.
- [ ] **Step 6: Update `README.md` status; commit and push.**

### Task 7: Pilot wrap-up and hand-off

**Files:**
- Modify: `README.md`
- Create: `PILOT_REVIEW.md`

- [ ] **Step 1: Run every check** (`python3 -m unittest discover tools`, `validate_excalidraw.py` on all diagrams, `check_pptx.py` on all decks, `dart test`, `dart analyze`) → all pass.
- [ ] **Step 2: Write `PILOT_REVIEW.md`**: what was built, the questions for the user (script tone and length, slide look, diagram clarity, Dart example depth), and what is not verified (Excalidraw and PPTX visual appearance were never rendered).
- [ ] **Step 3: Commit and push**, then stop and ask the user for feedback. Do not start the remaining 12 episodes.

---

## Task 0 (environment, before Task 1)

Dart and python-pptx are not installed on this machine. Dart: `brew install dart-sdk` (installs software on the user's machine, so ask before running). If the user declines, Tasks 5–6 cannot run `dart test`; write the code anyway and state clearly in `PILOT_REVIEW.md` that it is unverified. Flutter is not required for the pilot; any Flutter-flavoured sample is deferred until Flutter is installed.
