"""Tiny helpers that emit structurally valid Excalidraw (v2) scenes."""
import itertools

_seed = itertools.count(1)


def _base(id, type_, x, y, w, h):
    n = next(_seed)
    return {
        "id": id, "type": type_, "x": x, "y": y, "width": w, "height": h,
        "angle": 0, "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
        "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
        "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": None, "seed": n, "version": 1, "versionNonce": n,
        "isDeleted": False, "boundElements": [], "updated": 1, "link": None,
        "locked": False,
    }


def text(id, x, y, w, h, value, size=20, container=None, align="center"):
    e = _base(id, "text", x, y, w, h)
    e.update({
        "text": value, "originalText": value, "fontSize": size, "fontFamily": 1,
        "textAlign": align, "verticalAlign": "middle", "containerId": container,
        "lineHeight": 1.25, "autoResize": True,
    })
    return e


def rect(id, x, y, w, h, label, fill="#a5d8ff"):
    """A rectangle with centred text inside. Returns [rectangle, text]."""
    r = _base(id, "rectangle", x, y, w, h)
    r.update({"backgroundColor": fill, "roundness": {"type": 3}})
    t_id = id + "_t"
    r["boundElements"] = [{"id": t_id, "type": "text"}]
    th = 25 * (label.count("\n") + 1)
    t = text(t_id, x + 8, y + h / 2 - th / 2, w - 16, th, label, container=id)
    return [r, t]


def label(id, x, y, value, size=20):
    """Free-standing text (titles, notes)."""
    return text(id, x, y, max(40, len(value) * size * 0.55), size * 1.3, value, size, align="left")


def arrow(id, from_id, to_id, dashed=False, end="arrow", start=None):
    """Arrow bound to two shapes. Geometry is filled in by scene().

    UML heads: end="triangle_outline" (inheritance/implementation),
    start="diamond" (composition), start="diamond_outline" (aggregation).
    """
    a = _base(id, "arrow", 0, 0, 0, 0)
    a.update({
        "points": [[0, 0], [0, 0]], "lastCommittedPoint": None,
        "startBinding": {"elementId": from_id, "focus": 0, "gap": 4},
        "endBinding": {"elementId": to_id, "focus": 0, "gap": 4},
        "startArrowhead": start, "endArrowhead": end,
        "strokeStyle": "dashed" if dashed else "solid",
    })
    return a


def free_arrow(id, x1, y1, x2, y2, dashed=False, end="arrow", start=None):
    """Arrow not bound to any shape (used for sequence-diagram messages)."""
    a = _base(id, "arrow", x1, y1, abs(x2 - x1), abs(y2 - y1))
    a.update({
        "points": [[0, 0], [x2 - x1, y2 - y1]], "lastCommittedPoint": None,
        "startBinding": None, "endBinding": None,
        "startArrowhead": start, "endArrowhead": end,
        "strokeStyle": "dashed" if dashed else "solid",
    })
    return a


def line(id, x1, y1, x2, y2, dashed=True):
    """Plain line (lifelines)."""
    a = free_arrow(id, x1, y1, x2, y2, dashed)
    a["type"], a["endArrowhead"] = "line", None
    return a


def _place_arrows(elements):
    shapes = {e["id"]: e for e in elements if e["type"] == "rectangle"}
    for e in elements:
        if e["type"] != "arrow" or not e["startBinding"]:
            continue
        s = shapes.get(e["startBinding"]["elementId"])
        t = shapes.get(e["endBinding"]["elementId"])
        if s is None or t is None:
            continue  # leave for the validator to report
        sx, sy = s["x"] + s["width"] / 2, s["y"] + s["height"] / 2
        tx, ty = t["x"] + t["width"] / 2, t["y"] + t["height"] / 2
        if abs(tx - sx) >= abs(ty - sy):
            x1 = s["x"] + (s["width"] if tx > sx else 0)
            x2 = t["x"] + (0 if tx > sx else t["width"])
            y1, y2 = sy, ty
        else:
            y1 = s["y"] + (s["height"] if ty > sy else 0)
            y2 = t["y"] + (0 if ty > sy else t["height"])
            x1, x2 = sx, tx
        e.update({"x": x1, "y": y1, "width": abs(x2 - x1), "height": abs(y2 - y1),
                  "points": [[0, 0], [x2 - x1, y2 - y1]]})
        for sh in (s, t):
            sh["boundElements"].append({"id": e["id"], "type": "arrow"})


def scene(elements):
    _place_arrows(elements)
    return {"type": "excalidraw", "version": 2, "source": "system-design-content",
            "elements": elements,
            "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None},
            "files": {}}
