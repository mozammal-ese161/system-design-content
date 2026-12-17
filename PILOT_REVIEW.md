# Pilot review: Episodes 1, 4 and 8

## What was built
| Episode | Script words | Diagrams | Slides | Code |
|---|---|---|---|---|
| 1 Introduction | 1,883 | 2 | 9 | snippet only (doc + slide) |
| 4 UML | 1,833 | 3 | 7 | `dart_samples/lib/ep04_uml/` + 5 tests |
| 8 Strategy | 1,830 | 2 | 6 | `dart_samples/lib/ep08_strategy/` + 9 tests + demo |

Everything is in English; you narrate in Bangla. Folder: `episodes/epNN-slug/`.

## Please check and tell me
1. **Length.** At about 130 spoken words a minute, each script is roughly 14 minutes of speech. With pauses on diagrams, code and the terminal demo, I estimate 18–22 minutes. If you speak slower or want more depth, I can lengthen the scripts. For the case studies (40–60 min) the scripts will be much longer.
2. **Tone.** Is the conversational English easy to turn into Bangla as you speak? Too simple, too formal?
3. **Slides.** Each slide has 3–5 short bullets, with the narration in the speaker notes. They are text only. Do you want diagram images on the slides (you would export PNGs from Excalidraw), code screenshots, or a different theme or colours?
4. **Diagrams.** Open each `.excalidraw` file at excalidraw.com. Are the layouts readable? UML diamonds and hollow triangles are not drawn (arrows are labelled with words instead).
5. **Dart examples.** Are Order/Payment (ep 4) and delivery fee (ep 8) good, relatable examples? Do you want a Flutter-specific sample (Cubit and widgets) in some episodes? Flutter is installed through fvm, so I can add one.

## What is verified
- Tools: 18 Python tests pass (script length, Excalidraw validity, PPTX build and check).
- Dart: `fvm dart test` (14 tests) and `fvm dart analyze` are clean; the demo prints the numbers quoted in the Episode 8 script.
- Excalidraw files are structurally valid (unique ids, arrows and text bind to existing shapes).
- PPTX files open with python-pptx, every slide has a title and speaker notes, bullets within limits.

## What is NOT verified
- I could not render the Excalidraw files or the PPTX files, so I have not seen how they look. Text may overflow a box or overlap; expect small manual fixes.
- I have not timed the scripts by reading them aloud.
- The Flutter-flavoured samples (Cubit, widgets) are not written yet.

## Next
After your feedback I will apply it and produce the remaining 12 episodes in groups: fundamentals (2–3), SOLID (5–6), patterns and case studies (7, 9–15).
