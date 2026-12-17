"""Split a script.md into {section heading: narration text} (cue lines removed)."""
import re


def sections(path):
    out, name, buf = {}, None, []
    for line in open(path, encoding="utf-8").read().splitlines():
        m = re.match(r"## (.+)", line)
        if m:
            if name:
                out[name] = " ".join(buf).strip()
            name, buf = m.group(1), []
        elif name and line.strip() and not line.lstrip().startswith("["):
            buf.append(line.strip())
    if name:
        out[name] = " ".join(buf).strip()
    return out


def build_deck(script_path, title, spec):
    """spec: list of (section-number-prefix, slide title, [bullets])."""
    secs = sections(script_path)
    slides = []
    for prefix, stitle, bullets in spec:
        key = next(k for k in secs if k.startswith(prefix))
        slides.append({"title": stitle, "bullets": bullets, "notes": secs[key], "image": None})
    return {"title": title, "slides": slides}
