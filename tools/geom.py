"""Shared primitives. Unit space: centre (0,0), y DOWN (image/SVG), main radius 1. Angles in degrees,
increasing = clockwise on screen. An arc always runs from a0 to a1 with a1 > a0."""
import math, json, os
def P(r, deg): return [round(r*math.cos(math.radians(deg)), 5), round(r*math.sin(math.radians(deg)), 5)]
def circle(c, r): return {"t": "circle", "c": [round(c[0], 5), round(c[1], 5)], "r": round(r, 5)}
def line(a, b): return {"t": "line", "a": a, "b": b}
def arc(c, r, a0, a1): return {"t": "arc", "c": [round(c[0], 5), round(c[1], 5)], "r": round(r, 5), "a0": round(a0, 4), "a1": round(a1, 4)}
def dot(c): return {"t": "dot", "c": c}
def step(role, label, note, items): return {"role": role, "label": label, "note": note, "items": items}
def save(spec, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(spec, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", path, "steps:", len(spec["steps"]), "items:", sum(len(s["items"]) for s in spec["steps"]))
def poly(pts): return {"t": "poly", "pts": [[round(x, 5), round(y, 5)] for x, y in pts]}
def ink(it): it["fill"] = "ink"; return it        # filled black
def paper(it): it["fill"] = "paper"; return it    # knocked out (painted in page colour, on top of earlier ink)
# ---- helpers added for the p.21 batch ----
def cc2(c0, r0, c1, r1):
    """both intersection points of two circles ([] if none; tangent/near-miss is clamped to the closest point)"""
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]; D = math.hypot(dx, dy)
    x = (D * D + r0 * r0 - r1 * r1) / (2 * D); h = math.sqrt(max(0.0, r0 * r0 - x * x)); m = (c0[0] + x * dx / D, c0[1] + x * dy / D)
    return [(m[0] - h * dy / D, m[1] + h * dx / D), (m[0] + h * dy / D, m[1] - h * dx / D)]
def cc_near(c0, r0, c1, r1, hint): return min(cc2(c0, r0, c1, r1), key=lambda p: math.hypot(p[0] - hint[0], p[1] - hint[1]))
def ang_of(p, c): return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))
def seg(c, r, p0, p1, ccw=False):
    """arc of circle (c, r) from point p0 to point p1; clockwise on screen unless ccw"""
    a0, a1 = ang_of(p0, c), ang_of(p1, c)
    if ccw:
        while a1 > a0: a1 -= 360
    else:
        while a1 < a0: a1 += 360
    s = arc(c, r, a0, a1)
    if ccw: s["ccw"] = True
    return s
def rotp(p, deg): c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return [round(p[0] * c - p[1] * s, 5), round(p[0] * s + p[1] * c, 5)]
def rot_item(it, deg):
    """rotate any item about the origin"""
    it = json.loads(json.dumps(it))
    if it["t"] == "path": it["segs"] = [rot_item(g, deg) for g in it["segs"]]; return it
    if it["t"] == "poly": it["pts"] = [rotp(p, deg) for p in it["pts"]]; return it
    if it["t"] == "line": it["a"], it["b"] = rotp(it["a"], deg), rotp(it["b"], deg); return it
    it["c"] = rotp(it["c"], deg)
    if it["t"] == "arc": it["a0"] = round(it["a0"] + deg, 4); it["a1"] = round(it["a1"] + deg, 4)
    return it
def finish(spec, file, default_out):
    """builders call this last: saves unless imported by fit.py"""
    if os.environ.get("NOSAVE"): return
    save(spec, os.environ.get("OUT") or os.path.join(os.path.dirname(file), "..", "..", default_out))
def ray_circle(deg, c, r, hint):
    """intersection of the line through the origin at angle deg with circle (c, r), nearest to hint"""
    ux, uy = math.cos(math.radians(deg)), math.sin(math.radians(deg)); b = ux * c[0] + uy * c[1]; disc = max(0.0, b * b - (c[0] ** 2 + c[1] ** 2 - r * r))
    return min([((b + s * math.sqrt(disc)) * ux, (b + s * math.sqrt(disc)) * uy) for s in (-1, 1)], key=lambda p: math.hypot(p[0] - hint[0], p[1] - hint[1]))
def sample_path(path, stepdeg=2.0):
    pts = []
    for g in path["segs"]:
        if g["t"] == "line": pts += [tuple(g["a"]), tuple(g["b"])]
        else:
            n = max(4, int(abs(g["a1"] - g["a0"]) / stepdeg))
            pts += [(g["c"][0] + g["r"] * math.cos(math.radians(g["a0"] + (g["a1"] - g["a0"]) * i / n)), g["c"][1] + g["r"] * math.sin(math.radians(g["a0"] + (g["a1"] - g["a0"]) * i / n))) for i in range(n + 1)]
    return pts
def inside(pt, polygon):
    x, y = pt; n = len(polygon); c = False
    for i in range(n):
        x1, y1 = polygon[i]; x2, y2 = polygon[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def visible_arcs(a, polygons, stepdeg=0.5):
    """the parts of arc a that lie outside every polygon (what shows of a shape that sits behind others)"""
    n = max(2, int(abs(a["a1"] - a["a0"]) / stepdeg)); out = []; run = None
    for i in range(n + 1):
        t = a["a0"] + (a["a1"] - a["a0"]) * i / n; p = (a["c"][0] + a["r"] * math.cos(math.radians(t)), a["c"][1] + a["r"] * math.sin(math.radians(t)))
        vis = not any(inside(p, pg) for pg in polygons)
        if vis and run is None: run = t
        if (not vis or i == n) and run is not None:
            end = t if vis else a["a0"] + (a["a1"] - a["a0"]) * (i - 1) / n
            if abs(end - run) > 2 * stepdeg:
                b = arc(a["c"], a["r"], run, end)
                if a.get("ccw"): b["ccw"] = True
                out.append(b)
            run = None
    return out
