"""fixer2 helper (2026-12-06; NOT a builder): small tools for rebuilding traced marks as lines + tangent arcs (agents/DESIGN-RULES.md).
pth(segs, fill) closed path; ln(a, b) line seg; arc_pp = geom.seg (arc of a circle from point to point); mirror_y / turn180 copies of
items for unit + repeat; stadium / rrect paths; score() runs tools/verify_fill.py at a fixed POSE; write() saves the spec WITH its fit;
count() tallies arcs / lines / traced points of the shape steps."""
import sys, os, math, json, subprocess, copy
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
r5 = lambda v: round(float(v), 5)
P2 = lambda p: [r5(p[0]), r5(p[1])]
def ln(a, b): return {"t": "line", "a": P2(a), "b": P2(b)}
def ang(p, c): return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))
def arc_pp(c, r, p0, p1, ccw=False):
    """arc of circle (c, r) from point p0 to p1, clockwise on screen (y down) unless ccw"""
    a0, a1 = ang(p0, c), ang(p1, c)
    if ccw:
        while a1 > a0: a1 -= 360
    else:
        while a1 < a0: a1 += 360
    s = {"t": "arc", "c": P2(c), "r": r5(r), "a0": round(a0, 4), "a1": round(a1, 4)}
    if ccw: s["ccw"] = True
    return s
def garc(c, r, a0, a1): return {"t": "arc", "c": P2(c), "r": r5(r), "a0": round(a0, 4), "a1": round(a1, 4)}
def gcirc(c, r): return {"t": "circle", "c": P2(c), "r": r5(r)}
def gdot(c): return {"t": "dot", "c": P2(c)}
def pth(segs, fill="ink"): return {"t": "path", "closed": True, "fill": fill, "segs": segs}
def polyline(pts, fill="ink"): return pth([ln(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))], fill)
def _m(it, f, flip):
    it = copy.deepcopy(it)
    if it["t"] == "path": it["segs"] = [_m(g, f, flip) for g in it["segs"]]; return it
    if it["t"] == "poly": it["pts"] = [P2(f(p)) for p in it["pts"]]; return it
    if it["t"] == "line": it["a"], it["b"] = P2(f(it["a"])), P2(f(it["b"])); return it
    it["c"] = P2(f(it["c"]))
    if it["t"] == "arc":
        if flip:
            it["a0"], it["a1"] = round(-it["a0"], 4), round(-it["a1"], 4)
            if it.get("ccw"): it.pop("ccw")
            else: it["ccw"] = True
            if "ccw" not in it and it["a1"] < it["a0"]: it["a1"] += 360
        else: it["a0"], it["a1"] = round(it["a0"] + 180, 4), round(it["a1"] + 180, 4)
    return it
def mirror_y(it): return _m(it, lambda p: (p[0], -p[1]), True)          # mirror across the horizontal axis (viewer: mirror 0)
def turn180(it): return _m(it, lambda p: (-p[0], -p[1]), False)
def shift(it, dx, dy):
    it = copy.deepcopy(it)
    if it["t"] == "path": it["segs"] = [shift(g, dx, dy) for g in it["segs"]]; return it
    for k in ("a", "b", "c"):
        if k in it: it[k] = P2((it[k][0] + dx, it[k][1] + dy))
    if "pts" in it: it["pts"] = [P2((x + dx, y + dy)) for x, y in it["pts"]]
    return it
def stadium(p0, p1, w, fill="ink"):
    """slot of width w round the segment p0 -> p1: two straight sides and two half circles of radius w/2"""
    d = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); ux, uy = (p1[0] - p0[0]) / d, (p1[1] - p0[1]) / d; nx, ny = -uy * w / 2, ux * w / 2
    a, b, c_, e = (p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny), (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny)
    return pth([ln(a, b), arc_pp(p1, w / 2, b, c_, ccw=True), ln(c_, e), arc_pp(p0, w / 2, e, a, ccw=True)], fill)
def score(spec_path, scan, pose, overlay=None):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "verify_fill.py"), spec_path, scan] + ([overlay] if overlay else []),
                       capture_output=True, text=True, env=dict(os.environ, POSE=pose))
    return json.loads(r.stdout.strip().splitlines()[-1])
def score_spec(spec, scan, pose):
    f = os.path.join(os.environ.get("TEMP", "."), f"fixer2_{os.getpid()}.json"); json.dump(spec, open(f, "w", encoding="utf-8")); m = score(f, scan, pose); os.remove(f); return m
def count(spec):
    a = l = t = 0
    for s in spec["steps"]:
        if s["role"] != "shape": continue
        for it in s["items"]:
            if it["t"] == "path": a += sum(g["t"] == "arc" for g in it["segs"]); l += sum(g["t"] == "line" for g in it["segs"])
            elif it["t"] == "circle": a += 1
            elif it["t"] == "poly": t += len(it["pts"])
    return dict(arcs=a, lines=l, traced_points_left=t)
def write(spec, rel, scan, pose, against):
    if os.environ.get("NOSAVE"): return None
    out = os.environ.get("OUT") or os.path.join(ROOT, rel); json.dump(spec, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    m = score(out, scan, pose, None if os.environ.get("OUT") else out.replace(".json", ".verify.png"))
    spec["fit"] = dict(scale=m["scale"], tilt=m["tilt"], shift=m["shift"], iou=m["iou"], edge_pct=m["edge_pct"], against=against)
    json.dump(spec, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", rel, "steps", len(spec["steps"]), "fit", m, count(spec)); return m
