"""fixer1_lib.py (fixer1, 2026-12-06; new file): helpers for rebuilding traced marks as closed paths of straight lines and
tangent arcs (agents/DESIGN-RULES.md).  Unit space as tools/geom.py: y down, angles clockwise on screen.
  rpath(verts, fill)        closed path through corner points; a vertex (x, y, r) is rounded by a FILLET of radius r (centre on the
                            angle bisector, tangent points computed), a vertex (x, y) stays a corner.
  chain(parts, fill)        closed path from explicit parts: ("L", p) line to p | ("A", c, r, p, ccw) arc of circle (c, r) to p.
  mirror_item(it)           mirror any item (path, poly, line, arc, circle, dot) across the vertical axis x = 0.
  tangent_s(c1, r1, c2, r2) joint of two tangent circles (on the line of centres).
  score(spec, scan, pose)   tools/verify_fill.py at a FIXED pose -> dict(iou, edge_pct, ...);  put_fit writes it into the spec.
  level(scan, deg, out)     scratch copy of a scan with its horizontals levelled (y' = y - tan(deg) x), for MEASURING only.
  edges_row / edges_col     sub-pixel ink edges along one row / column of a blurred scan (threshold 150 = verify_fill's)."""
import math, json, os, sys, subprocess, tempfile
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R0 = 220.0; N = 512
r5 = lambda v: round(float(v), 5)
def LN(a, b): return {"t": "line", "a": [r5(a[0]), r5(a[1])], "b": [r5(b[0]), r5(b[1])]}
def ARC(c, r, p0, p1, ccw=False):
    a0 = math.degrees(math.atan2(p0[1] - c[1], p0[0] - c[0])); a1 = math.degrees(math.atan2(p1[1] - c[1], p1[0] - c[0]))
    if ccw:
        while a1 > a0: a1 -= 360
    else:
        while a1 < a0: a1 += 360
    s = {"t": "arc", "c": [r5(c[0]), r5(c[1])], "r": r5(r), "a0": round(a0, 4), "a1": round(a1, 4)}
    if ccw: s["ccw"] = True
    return s
def garc(c, r, a0, a1): return {"t": "arc", "c": [r5(c[0]), r5(c[1])], "r": r5(r), "a0": round(a0, 4), "a1": round(a1, 4)}
def circ(c, r, fill=None):
    it = {"t": "circle", "c": [r5(c[0]), r5(c[1])], "r": r5(r)}
    if fill: it["fill"] = fill
    return it
def dot(p): return {"t": "dot", "c": [r5(p[0]), r5(p[1])]}
def fillet(p, a, b, r):
    """corner p between the edges p-a and p-b rounded with radius r -> (tangent point on p-a, tangent point on p-b, centre, ccw)"""
    ua = (a[0] - p[0], a[1] - p[1]); ub = (b[0] - p[0], b[1] - p[1]); la = math.hypot(*ua); lb = math.hypot(*ub)
    ua = (ua[0] / la, ua[1] / la); ub = (ub[0] / lb, ub[1] / lb); half = math.acos(max(-1, min(1, ua[0] * ub[0] + ua[1] * ub[1]))) / 2
    t = r / math.tan(half); bis = (ua[0] + ub[0], ua[1] + ub[1]); lb2 = math.hypot(*bis); h = r / math.sin(half)
    c = (p[0] + bis[0] / lb2 * h, p[1] + bis[1] / lb2 * h)
    cross = (-ua[0]) * ub[1] - (-ua[1]) * ub[0]                      # travel a -> p -> b
    return (p[0] + ua[0] * t, p[1] + ua[1] * t), (p[0] + ub[0] * t, p[1] + ub[1] * t), c, cross < 0
def rpath(verts, fill="ink"):
    n = len(verts); pin = []; pout = []; arcs = []
    for i, v in enumerate(verts):
        if len(v) > 2 and v[2]:
            ta, tb, c, ccw = fillet(v[:2], verts[i - 1][:2], verts[(i + 1) % n][:2], v[2]); pin.append(ta); pout.append(tb); arcs.append((c, v[2], ccw))
        else: pin.append(v[:2]); pout.append(v[:2]); arcs.append(None)
    segs = []
    for i in range(n):
        if arcs[i]: segs.append(ARC(arcs[i][0], arcs[i][1], pin[i], pout[i], arcs[i][2]))
        j = (i + 1) % n
        if math.hypot(pin[j][0] - pout[i][0], pin[j][1] - pout[i][1]) > 1e-6: segs.append(LN(pout[i], pin[j]))
    return {"t": "path", "closed": True, "fill": fill, "segs": segs}
def fillet_centres(verts):
    n = len(verts); return [(fillet(v[:2], verts[i - 1][:2], verts[(i + 1) % n][:2], v[2])[2], v[2]) for i, v in enumerate(verts) if len(v) > 2 and v[2]]
def chain(start, parts, fill="ink"):
    segs = []; p = start
    for q in parts:
        if q[0] == "L": segs.append(LN(p, q[1])); p = q[1]
        else: segs.append(ARC(q[1], q[2], p, q[3], q[4] if len(q) > 4 else False)); p = q[3]
    return {"t": "path", "closed": True, "fill": fill, "segs": segs}
def mirror_item(it):
    it = json.loads(json.dumps(it)); mx = lambda p: [r5(-p[0]), p[1]]
    if it["t"] == "path": it["segs"] = [mirror_item(g) for g in it["segs"]]; return it
    if it["t"] == "poly": it["pts"] = [mx(p) for p in it["pts"]]; return it
    if it["t"] == "line": it["a"], it["b"] = mx(it["a"]), mx(it["b"]); return it
    it["c"] = mx(it["c"])
    if it["t"] == "arc":
        was = bool(it.pop("ccw", False)) or it["a1"] < it["a0"]
        it["a0"], it["a1"] = round(180 - it["a0"], 4), round(180 - it["a1"], 4)
        if not was: it["ccw"] = True
    return it
def mirror_guide(it):
    """mirror a GRID item; guide arcs are stored with a1 > a0"""
    it = mirror_item(it)
    if it["t"] == "arc": it.pop("ccw", None); it["a0"], it["a1"] = min(it["a0"], it["a1"]), max(it["a0"], it["a1"])
    return it
def tangent_pt(c1, r1, c2, r2):
    """joint of two externally tangent circles: on the line of centres, r1 from c1"""
    d = math.hypot(c2[0] - c1[0], c2[1] - c1[1]); return (c1[0] + (c2[0] - c1[0]) * r1 / d, c1[1] + (c2[1] - c1[1]) * r1 / d)
def cc2(c0, r0, c1, r1):
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]; D = math.hypot(dx, dy)
    x = (D * D + r0 * r0 - r1 * r1) / (2 * D); h = math.sqrt(max(0.0, r0 * r0 - x * x)); m = (c0[0] + x * dx / D, c0[1] + x * dy / D)
    return [(m[0] - h * dy / D, m[1] + h * dx / D), (m[0] + h * dy / D, m[1] - h * dx / D)]
def near(pts, hint): return min(pts, key=lambda p: math.hypot(p[0] - hint[0], p[1] - hint[1]))
def circle_x(c, r, x, hint_y):
    h = math.sqrt(max(0.0, r * r - (x - c[0]) ** 2)); return min([(x, c[1] - h), (x, c[1] + h)], key=lambda p: abs(p[1] - hint_y))
def circle_y(c, r, y, hint_x):
    h = math.sqrt(max(0.0, r * r - (y - c[1]) ** 2)); return min([(c[0] - h, y), (c[0] + h, y)], key=lambda p: abs(p[0] - hint_x))
def step(role, label, note, items, **kw): return dict({"role": role, "label": label, "note": note, "items": items}, **kw)
def count(spec):
    a = l = p = 0
    for s in spec["steps"]:
        if s["role"] != "shape": continue
        for it in s["items"]:
            if it["t"] == "path": a += sum(g["t"] == "arc" for g in it["segs"]); l += sum(g["t"] == "line" for g in it["segs"])
            elif it["t"] == "circle": a += 1
            elif it["t"] == "poly": p += len(it["pts"])
    return dict(arcs=a, lines=l, traced_points_left=p)
def score(spec, scan, pose, overlay=None):
    f = os.path.join(tempfile.gettempdir(), f"fixer1_{os.getpid()}.json"); json.dump(spec, open(f, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, os.path.join(HERE, "verify_fill.py"), f, scan] + ([overlay] if overlay else []), capture_output=True, text=True, env=dict(os.environ, POSE=pose))
    os.remove(f)
    if not r.stdout.strip(): raise RuntimeError(r.stderr[-800:])
    return json.loads(r.stdout.strip().splitlines()[-1])
def put_fit(spec, m, against): spec["fit"] = dict(scale=m["scale"], tilt=m["tilt"], shift=m["shift"], iou=m["iou"], edge_pct=m["edge_pct"], against=against); return spec
def write(spec, path): json.dump(spec, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("wrote", path, "steps", len(spec["steps"]), count(spec), spec.get("fit"))
def level(scan, deg, out):
    g = cv2.imread(scan, 0); k = math.tan(math.radians(deg)); M = np.float32([[1, 0, 0], [-k, 1, k * N / 2]])
    cv2.imwrite(out, cv2.warpAffine(g, M, (N, N), flags=cv2.INTER_CUBIC, borderValue=int(g[:8, :8].mean()))); return out
def blurred(scan): return cv2.GaussianBlur(cv2.imread(scan, 0).astype(np.float32), (0, 0), 1.0)
def _cross(v, thr=150):
    out = []
    for i in range(len(v) - 1):
        if (v[i] - thr) * (v[i + 1] - thr) < 0: out.append((i + (thr - v[i]) / (v[i + 1] - v[i]), "in" if v[i] > thr else "out"))
    return out
def edges_row(g, y, dx=0.0):
    """ink edges along the row y [R]: list of (x [R], 'in'|'out')"""
    return [(round((p - N / 2) / R0 - dx, 4), k) for p, k in _cross(g[int(round(y * R0 + N / 2))])]
def edges_col(g, x, dx=0.0):
    return [(round((p - N / 2) / R0, 4), k) for p, k in _cross(g[:, int(round((x + dx) * R0 + N / 2))])]
def meta(id_, page, pdf, crop, index, name, cap, fam, sym, params, steps, stroke=0.008):
    return {"id": id_, "page": page, "pdf_image": pdf, "crop": crop, "index": index, "name": name, "caption": cap, "family": fam, "symmetry": sym,
            "style": {"stroke": stroke, "fill": True}, "status": "pending", "params": params, "steps": steps}
def arc_via(c, r, p0, p1, hint):
    """arc of circle (c, r) from p0 to p1 on the side that passes nearer to the point `hint`"""
    best = None
    for ccw in (False, True):
        s = ARC(c, r, p0, p1, ccw); am = math.radians((s["a0"] + s["a1"]) / 2); m = (c[0] + r * math.cos(am), c[1] + r * math.sin(am)); d = math.hypot(m[0] - hint[0], m[1] - hint[1])
        if best is None or d < best[0]: best = (d, s)
    return best[1]
def path(segs, fill="ink"): return {"t": "path", "closed": True, "fill": fill, "segs": segs}
def rect(x0, y0, x1, y1, fill="ink"): return rpath([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill)
def guard_table(V, scan, pose, free, extra=None):
    """V: name -> spec. Scores every variant at the fixed pose; returns name -> (iou, edge) and the guard test against `free`"""
    sc = {}
    for n, s in V.items():
        try: m = score(s, scan, pose); sc[n] = (m["iou"], m["edge_pct"])
        except Exception as e: sc[n] = (0.0, 9.99); print("variant failed", n, repr(e)[:200])
        print(f"{n:52s} {sc[n][0]:.4f} {sc[n][1]:.3f}", extra.get(n, "") if extra else "")
    f = sc[free]; return sc, (lambda n: sc[n][0] >= f[0] - 0.01 and sc[n][1] <= f[1] + 0.15)
SETS = {"S1 quarters and eighths": [i / 8 for i in range(9)], "S2 thirds and sixths": [i / 6 for i in range(7)],
        "S4 root-2": [0, .1464, .2071, .2929, .3536, .4142, .5, .7071, 1], "S5 root-3": [0, .1340, .2887, .4330, .5, .5774, .8660, 1],
        "S6 golden": [0, .0902, .1459, .2361, .3820, .4472, .5, .6180, 1], "S7 sevenths (control)": [i / 7 for i in range(8)]}
def snap(v, S): return min((i + s for i in (0, 1, 2) for s in S if i + s > 0), key=lambda c: abs(v - c))
