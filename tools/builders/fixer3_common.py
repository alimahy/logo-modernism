"""fixer3 shared helper (2026-12-06, DESIGN-RULES rebuild of p026-10 / -12 / -14 / -15).  NOT a builder.
lp(pts)            closed `path` of straight segments (fill ink unless told)
Ln(q, o), V(x), Hz(y), X(l1, l2)   ruled lines as (unit normal, offset) and their crossing; Ln(q, o): direction q degrees, n = (-sin q, cos q), n.p = o
mirror_x(item)     the item flipped across the vertical axis x = 0 (viewer: "repeat": {"mirror": 90})
score(spec, scan, pose)        same rendering and numbers as tools/verify_fill.py at a FIXED pose (used for searches; the stored fit is verify_fill's own)
best_shift(spec, scan, tilt)   centre of the print for a given model: the (dx, dy) in frame px with the best IoU, scale 1 - a pose measurement
finalize(spec, out, scan, pose)  save, run tools/verify_fill.py at the stored pose, write `fit`"""
import math, os, sys, json, subprocess
import cv2, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, ".."))
from geom import *
ROOT = os.path.join(here, "..", "..")
CAP26 = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
def scan_path(id_): return os.path.join(ROOT, "shapes", id_[:4], id_ + ".scan.png")
r5 = lambda p: [round(float(p[0]), 5), round(float(p[1]), 5)]
def lp(pts, fill="ink"):
    pts = [r5(p) for p in pts]
    return {"t": "path", "closed": True, "fill": fill, "segs": [line(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]}
def chain(segs, fill="ink"): return {"t": "path", "closed": True, "fill": fill, "segs": segs}
def Ln(q, o): return ((-math.sin(math.radians(q)), math.cos(math.radians(q))), o)
def V(x): return ((1.0, 0.0), x)
def Hz(y): return ((0.0, 1.0), y)
def thru(q, p): n = (-math.sin(math.radians(q)), math.cos(math.radians(q))); return (n, n[0] * p[0] + n[1] * p[1])
def X(l1, l2):
    (a, b), e = l1; (c, d), f = l2; D = a * d - b * c
    return ((e * d - b * f) / D, (a * f - e * c) / D)
def clip_line(l, lim=1.1):
    """grid item: the ruled line l clipped to the +-lim box"""
    (nx, ny), o = l; p = (o * nx, o * ny); dx, dy = -ny, nx; ts = [t for t in np.linspace(-3, 3, 2401) if abs(p[0] + t * dx) <= lim + 1e-9 and abs(p[1] + t * dy) <= lim + 1e-9]
    return line(r5((p[0] + ts[0] * dx, p[1] + ts[0] * dy)), r5((p[0] + ts[-1] * dx, p[1] + ts[-1] * dy)))
def mirror_x(it):
    it = json.loads(json.dumps(it)); m = lambda p: [round(-p[0], 5), p[1]]
    if it["t"] == "path": it["segs"] = [mirror_x(g) for g in it["segs"]]; return it
    if it["t"] == "poly": it["pts"] = [m(p) for p in it["pts"]]; return it
    if it["t"] == "line": it["a"], it["b"] = m(it["a"]), m(it["b"]); return it
    it["c"] = m(it["c"])
    if it["t"] == "arc":
        it["a0"], it["a1"] = round(180 - it["a0"], 4), round(180 - it["a1"], 4)
        if it.get("ccw"): del it["ccw"]
        else: it["ccw"] = True
        if not it.get("ccw") and it["a1"] < it["a0"]: it["a1"] += 360
    return it
def _render(spec, N, s, rot, dx, dy):
    im = np.zeros((N, N), np.uint8); R = 220.0 * s; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda p: (N / 2 + dx + R * (p[0] * cr - p[1] * sr), N / 2 + dy + R * (p[0] * sr + p[1] * cr))
    for st in spec["steps"]:
        if st["role"] != "shape": continue
        for it in st["items"]:
            v = 1 if it.get("fill") == "ink" else 0
            if it["t"] == "circle": pts = [T((it["c"][0] + it["r"] * math.cos(t), it["c"][1] + it["r"] * math.sin(t))) for t in np.linspace(0, 2 * math.pi, 180)]
            elif it["t"] == "poly": pts = [T(p) for p in it["pts"]]
            elif it["t"] == "path":
                pts = []
                for g in it["segs"]:
                    if g["t"] == "line": pts += [T(g["a"]), T(g["b"])]
                    else: pts += [T((g["c"][0] + g["r"] * math.cos(t), g["c"][1] + g["r"] * math.sin(t))) for t in np.radians(np.linspace(g["a0"], g["a1"], max(6, int(abs(g["a1"] - g["a0"]) / 2))))]
            else: continue
            cv2.fillPoly(im, [np.round(np.array(pts) * 16).astype(np.int32)], v, cv2.LINE_8, 4)
    return im
_src = {}
def src_of(scan):
    if scan not in _src: _src[scan] = (cv2.imread(scan, 0) < 0.62 * 243).astype(np.uint8)
    return _src[scan]
def score(spec, scan, pose=(1, 0, 0, 0)):
    src = src_of(scan); m = _render(spec, src.shape[0], *pose); iou = float((m & src).sum() / max(1, (m | src).sum()))
    edge = lambda x: cv2.morphologyEx(x, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)); em, es = edge(m), edge(src)
    d = (cv2.distanceTransform(1 - es, cv2.DIST_L2, 5)[em > 0].mean() + cv2.distanceTransform(1 - em, cv2.DIST_L2, 5)[es > 0].mean()) / 2
    return round(iou, 4), round(float(d / 220 * 100), 3)
def best_shift(spec, scan, tilt=0.0, rng=8, stepv=0.5, c0=(0, 0), scale=1.0):
    best = max(((score(spec, scan, (scale, tilt, c0[0] + dx, c0[1] + dy))[0], c0[0] + dx, c0[1] + dy) for dx in np.arange(-rng, rng + 1e-9, stepv) for dy in np.arange(-rng, rng + 1e-9, stepv)))
    return float(best[1]), float(best[2]), best[0]
def meta(id_, crop, index, name, fam, sym, params, steps, stroke=0.012):
    return {"id": id_, "page": 26, "pdf_image": "pages/p013.jpeg", "crop": crop, "index": index, "name": name, "caption": CAP26, "family": fam,
            "symmetry": sym, "style": {"stroke": stroke, "fill": True}, "status": "pending", "params": params, "steps": steps}
def finalize(spec, default_out, scan, pose, against="scan (<id>.scan.png) at the stored pose: scale 1, tilt and centre measured once, not re-fitted per variant"):
    if os.environ.get("NOSAVE"): return None
    out = os.environ.get("OUT") or os.path.join(ROOT, default_out); save(spec, out)
    a = [sys.executable, os.path.join(here, "..", "verify_fill.py"), out, scan] + ([out.replace(".json", ".verify.png")] if not os.environ.get("OUT") else [])
    r = subprocess.run(a, capture_output=True, text=True, env=dict(os.environ, POSE=",".join(str(v) for v in pose)))
    m = json.loads(r.stdout.strip().splitlines()[-1]); print("verify_fill", m)
    spec["fit"] = dict(scale=m["scale"], tilt=m["tilt"], shift=m["shift"], iou=m["iou"], edge_pct=m["edge_pct"], against=against)
    json.dump(spec, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False); return m
def count(spec):
    """(arcs, lines, traced polygon points) in the shape steps"""
    a = l = p = 0
    for st in spec["steps"]:
        if st["role"] != "shape": continue
        for it in st["items"]:
            if it["t"] == "poly": p += len(it["pts"])
            elif it["t"] == "circle": a += 1
            elif it["t"] == "path": a += sum(g["t"] == "arc" for g in it["segs"]); l += sum(g["t"] == "line" for g in it["segs"])
    return a, l, p
def system_sets():
    """candidate positions (fractions of a frame side) per division system, for 'nearest value' tests; controls of similar density included"""
    r2, r3, ph = math.sqrt(2), math.sqrt(3), (math.sqrt(5) - 1) / 2
    refl = lambda L: sorted(set(round(v, 5) for v in L + [1 - v for v in L] + [v / 2 for v in L] + [0.0, 0.5, 1.0]))
    return {"sixteenths": [k / 16 for k in range(17)], "twenty-fourths (thirds, sixths, twelfths)": [k / 24 for k in range(25)],
            "root-2": refl([1 / r2, r2 - 1, 1 - 1 / r2, 2 - r2, (r2 - 1) ** 2, (1 - 1 / r2) ** 2, 1 / (2 * r2)]),
            "root-3": refl([1 / r3, r3 / 2, 1 / (2 * r3), 1 - r3 / 2, r3 - 1, 2 - r3, 1 / 3, (1 - r3 / 2) / 2]),
            "golden": refl([ph, ph ** 2, ph ** 3, ph ** 4, ph ** 5, ph ** 6, 1 / math.sqrt(5)]),
            "twentieths (control)": [k / 20 for k in range(21)], "twenty-eighths (control)": [k / 28 for k in range(29)]}
def fillet(l1, l2, r, u1, u2):
    """round the corner of lines l1 -> l2 (unit travel directions u1 into the corner, u2 out of it) with radius r: (p1, p2, centre), exact tangency"""
    Pc = X(l1, l2); cosT = u1[0] * u2[0] + u1[1] * u2[1]; half = math.acos(max(-1, min(1, cosT))) / 2; t = r * math.tan(half)
    p1 = (Pc[0] - u1[0] * t, Pc[1] - u1[1] * t); p2 = (Pc[0] + u2[0] * t, Pc[1] + u2[1] * t); s = 1 if u1[0] * u2[1] - u1[1] * u2[0] > 0 else -1
    c = (p1[0] - s * u1[1] * r, p1[1] + s * u1[0] * r); return p1, p2, c, s > 0
