"""Build a themed 16:9 .pptx from a slides.json. Usage: build_pptx.py slides.json out.pptx

slides.json: {"title": str, "slides": [{"title", "bullets": [str], "notes": str, "image": str|null}]}
"""
import json
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

FONT = "Calibri"
DARK = RGBColor(0x0F, 0x17, 0x2A)
ACCENT = RGBColor(0x02, 0x84, 0xC7)
TEXT = RGBColor(0x1E, 0x29, 0x3B)
MAX_BULLETS = 6
MAX_BULLET_CHARS = 90


def validate(deck):
    for i, s in enumerate(deck["slides"], 1):
        if len(s["bullets"]) > MAX_BULLETS:
            raise ValueError(f"slide {i}: more than {MAX_BULLETS} bullets")
        for b in s["bullets"]:
            if len(b) > MAX_BULLET_CHARS:
                raise ValueError(f"slide {i}: bullet over {MAX_BULLET_CHARS} chars: {b[:30]}...")


def build(deck, base_dir, out):
    validate(deck)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for s in deck["slides"]:
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Title Only
        bar = slide.shapes.add_shape(1, 0, 0, Inches(0.25), prs.slide_height)
        bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
        t = slide.shapes.title
        t.left, t.top, t.width, t.height = Inches(0.7), Inches(0.4), Inches(12), Inches(1.1)
        t.text_frame.text = s["title"]
        run = t.text_frame.paragraphs[0].runs[0]
        run.font.name, run.font.size, run.font.bold, run.font.color.rgb = FONT, Pt(38), True, DARK
        t.text_frame.paragraphs[0].alignment = 1
        has_image = bool(s.get("image")) and (base_dir / s["image"]).exists()
        if s["bullets"]:
            box = slide.shapes.add_textbox(Inches(0.9), Inches(1.8), Inches(6 if has_image else 11.5), Inches(5))
            tf = box.text_frame; tf.word_wrap = True
            for i, b in enumerate(s["bullets"]):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.text = "•  " + b
                p.space_after = Pt(14)
                p.runs[0].font.name, p.runs[0].font.size, p.runs[0].font.color.rgb = FONT, Pt(26), TEXT
        if has_image:
            slide.shapes.add_picture(str(base_dir / s["image"]), Inches(7.2), Inches(1.8), width=Inches(5.6))
        slide.notes_slide.notes_text_frame.text = s["notes"]
    prs.save(out)


if __name__ == "__main__":
    src = Path(sys.argv[1])
    try:
        build(json.loads(src.read_text(encoding="utf-8")), src.parent, sys.argv[2])
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
