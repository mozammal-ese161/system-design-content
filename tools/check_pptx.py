"""Fail if any slide lacks a title or speaker notes. Usage: check_pptx.py FILE.pptx..."""
import sys

from pptx import Presentation


def problems(path):
    out = []
    for i, s in enumerate(Presentation(path).slides, 1):
        if s.shapes.title is None or not s.shapes.title.text_frame.text.strip():
            out.append(f"slide {i}: no title")
        if not s.notes_slide.notes_text_frame.text.strip():
            out.append(f"slide {i}: empty speaker notes")
    return out


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        errs = problems(p)
        for e in errs:
            print(f"{p}: {e}")
        bad += bool(errs)
    if not bad:
        print(f"OK: {len(sys.argv) - 1} deck(s)")
    sys.exit(1 if bad else 0)
