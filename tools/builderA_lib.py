"""builderA_lib.py (builderA, batch 2026-12-06; new file, general): helpers for TRACED and HYBRID marks.
A builder imports this, reads its own normalised scan and gets the ink contours as dense point lists, so that it can
  - keep a contour as a traced polygon           poly_of(c, eps)          (labelled "traced from the scan")
  - replace a round contour by a fitted circle   fit_circle(c["pts"])     (least squares on the contour: "measured from the scan")
  - replace a straight-edged contour by its corners                        corners(c, eps)
  - de-rotate everything by the photo's tilt     contours(scan, tilt=deg) (then verify with POSE="1,<tilt>,0,0")
and builds the plain grid every traced mark gets: centre dot, axes, and the frame (the mark's bounding box).
Survey (look before modelling):  python tools/builderA_lib.py <scan.png> <out.png> [eps=2.5] [amin=30] [thr=150] [tilt=0]
  prints one line per contour: index, depth (0 = ink, 1 = hole, 2 = island ...), area, bbox (R), circle fit c/r/rms, polygon size,
  and the length-weighted tilt of the near-horizontal / near-vertical edges; writes a picture with the contour numbers.
thr=150 is verify_fill.py's ink threshold (0.62 * 243), so the traced outline and the verifier use the same ink mask.
NOTE for the analysis: IoU of a traced polygon against the scan it was traced from is circular - it measures the polygon
simplification (eps) only, never whether the drawing is right."""
import cv2, numpy as np, math, json, sys, os
R0 = 220.0; N = 512
def contours(scan, thr=150, amin=30, tilt=0.0, blur=1.0):
    g = cv2.imread(scan, 0); g = cv2.GaussianBlur(g, (0, 0), blur); ink = (g < thr).astype("uint8") * 255
    cs, h = cv2.findContours(ink, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
    def depth(i):
        d = 0
        while h[0][i][3] != -1: i = h[0][i][3]; d += 1
        return d
    cr, sr = math.cos(math.radians(-tilt)), math.sin(math.radians(-tilt)); out = []
    for i in sorted(range(len(cs)), key=lambda i: (depth(i), -cv2.contourArea(cs[i]))):
        a = cv2.contourArea(cs[i])
        if a < amin: continue
        p = (cs[i].reshape(-1, 2).astype(np.float64) - N / 2) / R0
        p = np.stack([p[:, 0] * cr - p[:, 1] * sr, p[:, 0] * sr + p[:, 1] * cr], 1)
        out.append(dict(depth=depth(i), area=a / R0 / R0, pts=p, bbox=[float(p[:, 0].min()), float(p[:, 1].min()), float(p[:, 0].max()), float(p[:, 1].max())]))
    return out
def approx(c, eps=2.5):
    """corner list of a contour, eps in scan px (1 px = 1/220 R)"""
    q = cv2.approxPolyDP((c["pts"] * 1000).astype(np.float32).reshape(-1, 1, 2), eps / R0 * 1000, True).reshape(-1, 2) / 1000
    return [[round(float(x), 4), round(float(y), 4)] for x, y in q]
def poly_of(c, eps=2.5):
    return {"t": "poly", "pts": approx(c, eps), "fill": "ink" if c["depth"] % 2 == 0 else "paper"}
def fit_circle(pts):
    """least-squares circle through contour points -> (cx, cy), r, rms residual (all in R)"""
    x, y = pts[:, 0], pts[:, 1]; A = np.stack([2 * x, 2 * y, np.ones(len(x))], 1); s = np.linalg.lstsq(A, x * x + y * y, rcond=None)[0]
    cx, cy = s[0], s[1]; r = math.sqrt(s[2] + cx * cx + cy * cy); rms = float(np.sqrt(np.mean((np.hypot(x - cx, y - cy) - r) ** 2)))
    return (float(cx), float(cy)), float(r), rms
def fit_line(pts):
    """total least squares line through points -> point on line, unit direction, rms"""
    m = pts.mean(0); u, s, vt = np.linalg.svd(pts - m); d = vt[0]; return m, d, float(s[1] / math.sqrt(len(pts)))
def edge_tilt(cs, eps=2.5, tol=7.0):
    """length-weighted mean deviation (deg) of the polygon edges that lie within tol of horizontal or vertical"""
    w = 0.0; s = 0.0
    for c in cs:
        q = approx(c, eps)
        for a, b in zip(q, q[1:] + q[:1]):
            L = math.hypot(b[0] - a[0], b[1] - a[1]); t = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); dv = (t + 45) % 90 - 45
            if abs(dv) < tol and L > 0.12: w += L; s += L * dv
    return s / w if w else 0.0
def bbox_all(cs):
    b = np.array([c["bbox"] for c in cs if c["depth"] == 0]); return [float(b[:, 0].min()), float(b[:, 1].min()), float(b[:, 2].max()), float(b[:, 3].max())]
r4 = lambda v: round(float(v), 4)
L = lambda a, b: {"t": "line", "a": [r4(a[0]), r4(a[1])], "b": [r4(b[0]), r4(b[1])]}
def frame_items(bb, over=0.06):
    x0, y0, x1, y1 = bb
    return [L((x0 - over, y0), (x1 + over, y0)), L((x0 - over, y1), (x1 + over, y1)), L((x0, y0 - over), (x0, y1 + over)), L((x1, y0 - over), (x1, y1 + over))]
def base_grid(bb, vaxis=None, haxis=None):
    """the two grid steps every traced mark gets: enclosing circle + centre + axes, then the frame"""
    x0, y0, x1, y1 = bb; vx = 0.0 if vaxis is None else vaxis; hy = 0.0 if haxis is None else haxis
    s1 = {"role": "grid", "label": "Circle and axes", "note": "The circle that encloses the mark, R = 1, with its centre marked, and a vertical and a horizontal axis through the centre.",
          "items": [{"t": "circle", "c": [0, 0], "r": 1}, L((0, -1), (0, 1)), L((-1, 0), (1, 0)), {"t": "dot", "c": [0, 0]}]}
    s2 = {"role": "grid", "label": "Frame", "note": f"The box the mark stands in, measured from the scan: {x1 - x0:.2f} R wide and {y1 - y0:.2f} R high "
          f"(left {x0:.2f}, right {x1:.2f}, top {y0:.2f}, bottom {y1:.2f}).", "items": frame_items(bb)}
    return [s1, s2]
def rect(x0, y0, x1, y1, fill="ink"): return {"t": "poly", "pts": [[r4(x0), r4(y0)], [r4(x1), r4(y0)], [r4(x1), r4(y1)], [r4(x0), r4(y1)]], "fill": fill}
def circ(c, r, fill=None):
    it = {"t": "circle", "c": [r4(c[0]), r4(c[1])], "r": r4(r)}
    if fill: it["fill"] = fill
    return it
def step(role, label, note, items, **kw): return dict({"role": role, "label": label, "note": note, "items": items}, **kw)
def meta(id_, page, pdf, crop, index, name, cap, fam, sym, params, steps, stroke=0.008):
    return {"id": id_, "page": page, "pdf_image": pdf, "crop": crop, "index": index, "name": name, "caption": cap, "family": fam, "symmetry": sym,
            "style": {"stroke": stroke, "fill": True}, "status": "pending", "params": params, "steps": steps}
def save(spec, file, rel):
    if os.environ.get("NOSAVE"): return
    path = os.environ.get("OUT") or os.path.join(os.path.dirname(os.path.abspath(file)), "..", "..", rel)
    json.dump(spec, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", rel, "steps:", len(spec["steps"]), "items:", sum(len(s["items"]) for s in spec["steps"]))
if __name__ == "__main__":
    scan, out = sys.argv[1:3]; a = sys.argv[3:]; eps = float(a[0]) if a else 2.5; amin = float(a[1]) if len(a) > 1 else 30
    thr = int(a[2]) if len(a) > 2 else 150; tilt = float(a[3]) if len(a) > 3 else 0.0
    cs = contours(scan, thr, amin, tilt); g = cv2.cvtColor(cv2.imread(scan, 0), cv2.COLOR_GRAY2BGR); g = cv2.resize(g, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    if tilt: g = cv2.warpAffine(g, cv2.getRotationMatrix2D((N, N), tilt, 1), (2 * N, 2 * N), borderValue=(255, 255, 255))
    print("bbox", [round(v, 3) for v in bbox_all(cs)], "edge_tilt", round(edge_tilt(cs, eps), 2))
    for i, c in enumerate(cs):
        (cx, cy), r, rms = fit_circle(c["pts"]); q = approx(c, eps)
        print(i, "d", c["depth"], "area", round(c["area"], 4), "bbox", [round(v, 3) for v in c["bbox"]], "circle", round(cx, 3), round(cy, 3), "r", round(r, 3), "rms", round(rms, 4), "n", len(q))
        P = (np.array(q) * R0 + N / 2) * 2; col = (0, 0, 255) if c["depth"] % 2 == 0 else (255, 120, 0)
        cv2.polylines(g, [np.round(P).astype(np.int32)], True, col, 1, cv2.LINE_AA)
        for p in P: cv2.circle(g, (int(p[0]), int(p[1])), 2, col, -1)
        m = P.mean(0); cv2.putText(g, str(i), (int(m[0]) - 6, int(m[1]) + 5), 0, 0.5, (0, 160, 0), 2)
    for k in range(-10, 11, 2):
        p = int(N + k * 44); cv2.line(g, (p, 0), (p, 8), (0, 0, 0), 1); cv2.line(g, (0, p), (8, p), (0, 0, 0), 1); cv2.putText(g, f"{k/10:.1f}", (p + 2, 20), 0, 0.35, (0, 0, 0), 1); cv2.putText(g, f"{k/10:.1f}", (10, p + 4), 0, 0.35, (0, 0, 0), 1)
    cv2.imwrite(out, g)
def deshear(scan, deg, out=None):
    """Rewrite a normalised scan with its horizontals levelled: y' = y - tan(deg) * x about the centre (verticals stay).
    deg = slope of the mark's horizontal edges in the scan (y down, + = falling to the right). The photo of a curved page
    shears a mark this way; a rigid pose (scale, tilt, shift) cannot undo it, so it is taken out of the scan and SAID in the builder."""
    g = cv2.imread(scan, 0); k = math.tan(math.radians(deg)); M = np.float32([[1, 0, 0], [-k, 1, k * N / 2]])
    cv2.imwrite(out or scan, cv2.warpAffine(g, M, (N, N), flags=cv2.INTER_CUBIC, borderValue=int(g[:8, :8].mean())))
# ---- symmetric marks: average the scan with its own mirror / half-turn, trace the mean, keep one half as the unit ----
def load(scan): return cv2.imread(scan, 0).astype(np.float32)
def shifted(g, dx, dy):
    """move the picture so that the point (dx, dy) [R] becomes the centre"""
    return cv2.warpAffine(g, np.float32([[1, 0, -dx * R0], [0, 1, -dy * R0]]), (N, N), flags=cv2.INTER_CUBIC, borderValue=float(g[:8, :8].mean()))
def mirror_mean(g): return (g + g[:, ::-1]) / 2 if N % 2 else (g + np.roll(g[:, ::-1], 1, 1)) / 2          # mirror about x = 0 (pixel column 256)
def turn_mean(g): return (g + np.roll(np.roll(g[::-1, ::-1], 1, 0), 1, 1)) / 2                                # half-turn about (256, 256)
def best_centre(g, kind, span=0.08, rows=None):
    """offset (dx, dy) [R] at which the picture agrees best with its mirror (kind 'mirror': dx only) or half-turn ('turn')"""
    best = None; rng = np.arange(-span, span + 1e-9, 1 / R0)
    for dx in rng:
        for dy in (rng if kind == "turn" else [0.0]):
            s = shifted(g, dx, dy); m = np.roll(s[:, ::-1], 1, 1) if kind == "mirror" else np.roll(np.roll(s[::-1, ::-1], 1, 0), 1, 1)
            d = (s - m)[rows[0]:rows[1]] if rows else (s - m); e = float((d * d).mean())
            if best is None or e < best[0]: best = (e, float(dx), float(dy))
    return best[1], best[2], best[0]
def contours_img(g, thr=150, amin=30):
    f = os.path.join(os.environ.get("TEMP", "."), f"builderA_{os.getpid()}.png"); cv2.imwrite(f, np.clip(g, 0, 255).astype(np.uint8)); c = contours(f, thr, amin); os.remove(f); return c
def clip_poly(pts, a, b, c):
    """Sutherland-Hodgman: the part of a polygon with a*x + b*y <= c"""
    out = []; f = lambda p: a * p[0] + b * p[1] - c
    for p, q in zip(pts, pts[1:] + pts[:1]):
        fp, fq = f(p), f(q)
        if fp <= 0: out.append([r4(p[0]), r4(p[1])])
        if (fp < 0 < fq) or (fq < 0 < fp): t = fp / (fp - fq); out.append([r4(p[0] + t * (q[0] - p[0])), r4(p[1] + t * (q[1] - p[1]))])
    return out
def half_items(cs, eps, a, b, c, over=0.004):
    """unit = every contour clipped to the half-plane a*x + b*y <= c (plus a hair of overlap so no seam shows)"""
    out = []
    for k in cs:
        q = clip_poly(approx(k, eps), a, b, c + over)
        if len(q) >= 3: out.append({"t": "poly", "pts": q, "fill": "ink" if k["depth"] % 2 == 0 else "paper"})
    return out
def mirrored(it): return dict(it, pts=[[r4(-x), y] for x, y in it["pts"]][::-1])
def turned(it): return dict(it, pts=[[r4(-x), r4(-y)] for x, y in it["pts"]])
def on_circle(pts, c, r, tol): d = np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1]); return pts[np.abs(d - r) < tol]
def dots(pts): return [{"t": "dot", "c": [r4(x), r4(y)]} for x, y in pts]
