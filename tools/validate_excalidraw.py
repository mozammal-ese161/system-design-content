"""Structural validation of .excalidraw files. Usage: validate_excalidraw.py FILE..."""
import json
import sys

REQUIRED = {"id", "type", "x", "y", "width", "height"}


def problems(doc):
    out = []
    if doc.get("type") != "excalidraw":
        out.append("type is not 'excalidraw'")
    els = doc.get("elements")
    if not isinstance(els, list):
        return out + ["'elements' is not a list"]
    ids = [e.get("id") for e in els]
    for i in {i for i in ids if ids.count(i) > 1}:
        out.append(f"duplicate id {i!r}")
    known = set(ids)
    for e in els:
        missing = REQUIRED - e.keys()
        if missing:
            out.append(f"element {e.get('id')!r} missing {sorted(missing)}")
        if e.get("containerId") and e["containerId"] not in known:
            out.append(f"{e['id']!r}: containerId {e['containerId']!r} not found")
        for side in ("startBinding", "endBinding"):
            b = e.get(side)
            if b and b.get("elementId") not in known:
                out.append(f"{e['id']!r}: {side} -> {b.get('elementId')!r} not found")
        for b in e.get("boundElements") or []:
            if b["id"] not in known:
                out.append(f"{e['id']!r}: boundElements -> {b['id']!r} not found")
    return out


def main(paths):
    bad = 0
    for p in paths:
        try:
            errs = problems(json.load(open(p, encoding="utf-8")))
        except (OSError, json.JSONDecodeError) as ex:
            errs = [str(ex)]
        for e in errs:
            print(f"{p}: {e}")
        bad += bool(errs)
    if not bad:
        print(f"OK: {len(paths)} file(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
