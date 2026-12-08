"""Flatten an SVG's shapes to dense point outlines with their fill colour, and render a clean scan / mask in the 512 px frame.
For marks whose clean vector original was found online (sources/README.md): the SVG holds the designer's real outline as
Bezier curves, so measure THAT instead of a 60-pixel book photo. Frame convention as everywhere: 512 px, centre 256, R = 220 px,
unit coords = (px - 256) / 220. The aspect is kept; the chosen elements are centred on their smallest enclosing circle (= R 1).

CLI
  python tools/svg_outline.py x.svg --list                     one line per drawable element: index, fill, flat colour, subpaths,
                                                               segments (lines / cubics), bounding box in SVG user units
  python tools/svg_outline.py x.svg --check ref.png            self-test of the parser: all elements rasterised at the size of a
                                                               reference render (e.g. Wikimedia's PNG of the same SVG), IoU of ink
  python tools/svg_outline.py x.svg --select 5,6,7,8 --out shapes/pFFF/<id> [--json out.json] [--frame cx,cy,r] [--step 0.25]
        writes <out>.scan.png (512 px colour render with the real gradients, in paint order) and <out>.mask.png (black ink on
        white = union of the selected elements; this is what tools/verify_fill.py scores against), and with --json the outlines:
        {"frame": {cx, cy, r (SVG units)}, "elements": [{index, fill, color, mean_color, subpaths: [{pts: [[x, y] ...] unit coords,
          area (signed, R^2), hole: bool}], cubics: n, circ: {...}}]}
  python tools/svg_outline.py x.svg --select ... --circ        "is it made of circle arcs?": one least-squares circle per cubic
        Bezier segment, residual in % of R (a true arc drawn as a Bezier leaves < 0.03 % of ITS radius; a free curve far more)

Import
  from svg_outline import load, frame_of, outlines, render, circularity
  els = load("x.svg")                 # [{index, tag, fill, grad, subs: [[seg ...]]}], seg = ("L", p0, p1) | ("C", p0, p1, p2, p3),
                                      # points in SVG user units with every transform already applied
  fr = frame_of(els, [5, 6, 7, 8])    # (cx, cy, r): smallest enclosing circle of those elements
  outs = outlines(els, sel, fr, step=0.25)   # per element: dict(index, fill, color, subpaths=[dict(pts=Nx2 unit, px=Nx2 frame px, area, hole)])
  scan, mask = render(els, sel, fr, N=512)   # BGR image, grey mask
  pts in `px` go straight into arcfit.fit_contour(px, tol).

What it understands: path (M L H V C S Q T A Z, absolute / relative, compact numbers), circle, ellipse, rect, polygon, polyline;
transform= (matrix, translate, scale, rotate) on any ancestor; fill= or style="fill:"; linear / radial gradients with
gradientTransform (userSpaceOnUse or objectBoundingBox; no focal point, no spreadMethod) - enough for logo files.
Not handled: strokes (outline your strokes first), clip paths, masks, <use>, text, CSS classes. Holes: subpaths are filled
even-odd (same as non-zero for the usual outer-clockwise / hole-counter-clockwise logo file).
Flat colour of a gradient = the gradient STOP nearest to the mean colour over the element's own area ("dominant stop")."""
import re, sys, math, json, argparse
import xml.etree.ElementTree as ET
import numpy as np, cv2
R0 = 220.0; C0 = 256.0

# ------------------------------------------------------------------ parsing
def _mat(s):
    M = np.eye(3)
    for name, args in re.findall(r"(matrix|translate|scale|rotate)\s*\(([^)]*)\)", s or ""):
        a = [float(v) for v in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?", args)]; T = np.eye(3)
        if name == "matrix": T = np.array([[a[0], a[2], a[4]], [a[1], a[3], a[5]], [0, 0, 1]])
        elif name == "translate": T[0, 2] = a[0]; T[1, 2] = a[1] if len(a) > 1 else 0
        elif name == "scale": T[0, 0] = a[0]; T[1, 1] = a[1] if len(a) > 1 else a[0]
        elif name == "rotate":
            c, s_ = math.cos(math.radians(a[0])), math.sin(math.radians(a[0])); T = np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]])
            if len(a) == 3: T = _mat(f"translate({a[1]} {a[2]})") @ T @ _mat(f"translate({-a[1]} {-a[2]})")
        M = M @ T
    return M
def _ap(M, p): return (M[0, 0] * p[0] + M[0, 1] * p[1] + M[0, 2], M[1, 0] * p[0] + M[1, 1] * p[1] + M[1, 2])
def _arc_to_cubics(p0, rx, ry, phi, fa, fs, p1):
    """SVG elliptical arc (endpoint form) -> cubic segments"""
    if rx == 0 or ry == 0 or p0 == p1: return [("L", p0, p1)]
    rx, ry = abs(rx), abs(ry); c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2; x1, y1 = c * dx + s * dy, -s * dx + c * dy
    lam = x1 * x1 / rx / rx + y1 * y1 / ry / ry
    if lam > 1: rx *= math.sqrt(lam); ry *= math.sqrt(lam)
    den = rx * rx * y1 * y1 + ry * ry * x1 * x1; k = math.sqrt(max(0, (rx * rx * ry * ry - den) / den)) * (-1 if fa == fs else 1)
    cx1, cy1 = k * rx * y1 / ry, -k * ry * x1 / rx; cx, cy = c * cx1 - s * cy1 + (p0[0] + p1[0]) / 2, s * cx1 + c * cy1 + (p0[1] + p1[1]) / 2
    t0 = math.atan2((y1 - cy1) / ry, (x1 - cx1) / rx); t1 = math.atan2((-y1 - cy1) / ry, (-x1 - cx1) / rx); d = t1 - t0
    if fs and d < 0: d += 2 * math.pi
    if not fs and d > 0: d -= 2 * math.pi
    n = max(1, int(math.ceil(abs(d) / (math.pi / 2) - 1e-9))); h = d / n; a = 4 / 3 * math.tan(h / 4); out = []
    E = lambda t: (cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c)
    D = lambda t: (-rx * math.sin(t) * c - ry * math.cos(t) * s, -rx * math.sin(t) * s + ry * math.cos(t) * c)
    for i in range(n):
        ta, tb = t0 + i * h, t0 + (i + 1) * h; A, B, da, db = E(ta), E(tb), D(ta), D(tb)
        out.append(("C", A, (A[0] + a * da[0], A[1] + a * da[1]), (B[0] - a * db[0], B[1] - a * db[1]), B))
    return out
def parse_d(d):
    """path data -> list of subpaths, each a list of ("L", p0, p1) / ("C", p0, p1, p2, p3); every subpath is closed"""
    tok = re.findall(r"[MmZzLlHhVvCcSsQqTtAa]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?", d); i = 0; subs = []; cur = None
    p = (0.0, 0.0); start = p; cmd = None; last_c = None; last_q = None
    nargs = dict(m=2, l=2, h=1, v=1, c=6, s=4, q=4, t=2, a=7, z=0)
    def close():
        nonlocal cur
        if cur:
            if math.hypot(cur[-1][-1][0] - cur[0][1][0], cur[-1][-1][1] - cur[0][1][1]) > 1e-9: cur.append(("L", cur[-1][-1], cur[0][1]))
            subs.append(cur)
        cur = None
    while i < len(tok):
        if re.match(r"[A-Za-z]", tok[i]): cmd = tok[i]; i += 1
        elif cmd in "Mm": cmd = "L" if cmd == "M" else "l"            # implicit lineto after a moveto
        lo = cmd.lower(); rel = cmd.islower(); n = nargs[lo]; a = [float(v) for v in tok[i:i + n]]; i += n
        ox, oy = (p if rel else (0.0, 0.0))
        if lo == "z": close(); p = start; last_c = last_q = None; continue
        if lo == "m": close(); p = (ox + a[0], oy + a[1]); start = p; cur = []; last_c = last_q = None; continue
        if cur is None: cur = []; start = p
        if lo == "l": q = (ox + a[0], oy + a[1]); cur.append(("L", p, q)); p = q; last_c = last_q = None
        elif lo == "h": q = ((p[0] if rel else 0) + a[0], p[1]); cur.append(("L", p, q)); p = q; last_c = last_q = None
        elif lo == "v": q = (p[0], (p[1] if rel else 0) + a[0]); cur.append(("L", p, q)); p = q; last_c = last_q = None
        elif lo in "cs":
            if lo == "c": c1 = (ox + a[0], oy + a[1]); a = a[2:]
            else: c1 = (2 * p[0] - last_c[0], 2 * p[1] - last_c[1]) if last_c else p
            c2 = (ox + a[0], oy + a[1]); q = (ox + a[2], oy + a[3]); cur.append(("C", p, c1, c2, q)); p = q; last_c = c2; last_q = None
        elif lo in "qt":
            if lo == "q": c = (ox + a[0], oy + a[1]); a = a[2:]
            else: c = (2 * p[0] - last_q[0], 2 * p[1] - last_q[1]) if last_q else p
            q = (ox + a[0], oy + a[1])
            cur.append(("C", p, (p[0] + 2 / 3 * (c[0] - p[0]), p[1] + 2 / 3 * (c[1] - p[1])), (q[0] + 2 / 3 * (c[0] - q[0]), q[1] + 2 / 3 * (c[1] - q[1])), q)); p = q; last_q = c; last_c = None
        elif lo == "a":
            q = (ox + a[5], oy + a[6]); cur += _arc_to_cubics(p, a[0], a[1], a[2], int(a[3]), int(a[4]), q); p = q; last_c = last_q = None
    close(); return subs
def _color(s):
    s = (s or "").strip().lower(); names = dict(black="#000000", white="#ffffff", red="#ff0000", blue="#0000ff", green="#008000", yellow="#ffff00")
    if s in names: return names[s]
    m = re.match(r"#([0-9a-f]{3})$", s)
    if m: return "#" + "".join(ch * 2 for ch in m.group(1))
    m = re.match(r"rgb\(\s*(\d+)[,\s]+(\d+)[,\s]+(\d+)", s)
    if m: return "#%02x%02x%02x" % tuple(int(v) for v in m.groups())
    return s if re.match(r"#[0-9a-f]{6}$", s) else None
def _attr(el, name, inherited=None):
    m = re.search(r"(?:^|;)\s*" + name + r"\s*:\s*([^;]+)", el.get("style", ""))
    return (m.group(1).strip() if m else el.get(name)) or inherited
def load(path):
    """-> list of drawable elements in paint order (see the module docstring)"""
    root = ET.parse(path).getroot(); tag = lambda e: e.tag.split("}")[-1]; grads = {}; els = []
    for g in root.iter():
        if tag(g) in ("linearGradient", "radialGradient"):
            st = [(float(str(_attr(s, "offset") or 0).rstrip("%")) / (100 if str(_attr(s, "offset")).endswith("%") else 1), _color(_attr(s, "stop-color")) or "#000000") for s in g if tag(s) == "stop"]
            grads[g.get("id")] = dict(kind=tag(g), stops=st, M=_mat(g.get("gradientTransform")), units=g.get("gradientUnits", "objectBoundingBox"), a={k: g.get(k) for k in ("x1", "y1", "x2", "y2", "cx", "cy", "r")},
                                      href=next((v for k, v in g.attrib.items() if k.endswith("href")), None))
    for g in grads.values():                                     # stops inherited through href
        h = g["href"]
        if h and not g["stops"] and h.lstrip("#") in grads: g["stops"] = grads[h.lstrip("#")]["stops"]
    def walk(e, M, fill):
        t = tag(e)
        if t in ("defs", "clipPath", "mask", "symbol", "linearGradient", "radialGradient", "metadata", "title", "desc"): return
        M = M @ _mat(e.get("transform")); fill = _attr(e, "fill", fill); subs = None; f = lambda k: float(e.get(k, 0) or 0)
        if t == "path": subs = parse_d(e.get("d", ""))
        elif t in ("circle", "ellipse"):
            rx = f("r") if t == "circle" else f("rx"); ry = f("r") if t == "circle" else f("ry"); cx, cy = f("cx"), f("cy")
            subs = parse_d(f"M{cx - rx} {cy}A{rx} {ry} 0 1 1 {cx + rx} {cy}A{rx} {ry} 0 1 1 {cx - rx} {cy}Z")
        elif t == "rect": x, y, w, h = f("x"), f("y"), f("width"), f("height"); subs = parse_d(f"M{x} {y}h{w}v{h}h{-w}z")
        elif t in ("polygon", "polyline"): subs = parse_d("M" + e.get("points", "") + "z")
        if subs is not None:
            subs = [[(s[0],) + tuple(_ap(M, q) for q in s[1:]) for s in sub] for sub in subs if sub]
            fl = fill or "#000000"; m = re.match(r"url\(#([^)]+)\)", fl)
            if fl != "none" and subs: els.append(dict(index=len(els), tag=t, id=e.get("id"), fill=fl, grad=grads.get(m.group(1)) if m else None, subs=subs))
        for ch in e: walk(ch, M, fill)
    walk(root, np.eye(3), None); return els

# ------------------------------------------------------------------ geometry
def _flat(sub, seg_len):
    """one subpath -> Nx2 points (closed, last point not repeated), about seg_len apart on curves"""
    pts = []
    for s in sub:
        if s[0] == "L": pts.append(s[1])
        else:
            P = np.array(s[1:]); n = max(4, int(math.ceil(np.hypot(*np.diff(P, axis=0).T).sum() / seg_len))); t = np.linspace(0, 1, n, endpoint=False)[:, None]
            pts += list(map(tuple, (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t * t * P[2] + t ** 3 * P[3]))
    return np.array(pts, float)
def _area(P): return 0.5 * float((P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]).sum())
def frame_of(els, sel):
    """smallest enclosing circle (cx, cy, r in SVG units) of the selected elements"""
    P = np.vstack([_flat(sub, 1e9) if False else _flat(sub, max(1e-6, _span(els, sel) / 2000)) for i in sel for sub in els[i]["subs"]]).astype(np.float32)
    (cx, cy), r = cv2.minEnclosingCircle(P.reshape(-1, 1, 2)); return float(cx), float(cy), float(r)
def _span(els, sel):
    P = np.array([q for i in sel for sub in els[i]["subs"] for s in sub for q in s[1:]]); return float(max(np.ptp(P[:, 0]), np.ptp(P[:, 1])))
def _grad_t(g, X, Y, bbox):
    """gradient parameter 0..1 at SVG-user points X, Y"""
    a = g["a"]; num = lambda k, d: (float(a[k].rstrip("%")) / (100 if a[k].endswith("%") else 1)) if a.get(k) else d; M = g["M"]
    if g["units"] != "userSpaceOnUse": x0, y0, x1, y1 = bbox; M = np.array([[x1 - x0, 0, x0], [0, y1 - y0, y0], [0, 0, 1]]) @ M
    Mi = np.linalg.inv(M); U = Mi[0, 0] * X + Mi[0, 1] * Y + Mi[0, 2]; V = Mi[1, 0] * X + Mi[1, 1] * Y + Mi[1, 2]
    if g["kind"] == "linearGradient":
        p1 = (num("x1", 0), num("y1", 0)); p2 = (num("x2", 1), num("y2", 0)); dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        t = ((U - p1[0]) * dx + (V - p1[1]) * dy) / (dx * dx + dy * dy)
    else: t = np.hypot(U - num("cx", 0.5), V - num("cy", 0.5)) / num("r", 0.5)
    return np.clip(t, 0, 1)
def _grad_rgb(g, t):
    st = sorted(g["stops"]); off = [s[0] for s in st]; rgb = np.array([[int(s[1][i:i + 2], 16) for i in (1, 3, 5)] for s in st], float)
    return np.stack([np.interp(t, off, rgb[:, k]) for k in range(3)], -1)
def render(els, sel, frame, N=512, ss=4, gradients=True):
    """-> (scan BGR NxN: the selected elements in paint order on white, real gradients; mask grey NxN: ink 0 on 255 = their union)"""
    cx, cy, r = frame; k = R0 * N / 512 / r; n = N * ss; img = np.full((n, n, 3), 255.0); un = np.zeros((n, n), np.uint8); info = {}
    yy, xx = np.mgrid[0:n, 0:n]; X = ((xx + 0.5) / ss - N / 2) / k + cx; Y = ((yy + 0.5) / ss - N / 2) / k + cy
    for i in sel:
        e = els[i]; m = np.zeros((n, n), np.uint8)
        polys = [np.round(((_flat(sub, 0.25 / k) - (cx, cy)) * k + N / 2) * ss * 16).astype(np.int32) for sub in e["subs"]]
        cv2.fillPoly(m, polys, 1, cv2.LINE_8, 4); b = m > 0; un |= m
        if e["grad"] and e["grad"]["stops"]:
            P = np.array([q for sub in e["subs"] for s in sub for q in s[1:]]); bbox = (P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max())
            rgb = _grad_rgb(e["grad"], _grad_t(e["grad"], X[b], Y[b], bbox)); mean = rgb.mean(0) if len(rgb) else np.zeros(3)
            stops = [s[1] for s in e["grad"]["stops"]]; flat = min(stops, key=lambda h: sum((int(h[q:q + 2], 16) - mean[j]) ** 2 for j, q in enumerate((1, 3, 5))))
            img[b] = rgb[:, ::-1] if gradients else [int(flat[q:q + 2], 16) for q in (5, 3, 1)]
            info[i] = dict(color=flat, mean_color="#%02x%02x%02x" % tuple(int(round(v)) for v in mean))
        else:
            c = _color(e["fill"]) or "#000000"; img[b] = [int(c[q:q + 2], 16) for q in (5, 3, 1)]; info[i] = dict(color=c, mean_color=c)
    small = lambda a: cv2.resize(a, (N, N), interpolation=cv2.INTER_AREA)
    scan = np.clip(small(img), 0, 255).astype(np.uint8); mask = (255 - small(un.astype(np.float32)) * 255).astype(np.uint8)
    render.info = info; return scan, mask
def outlines(els, sel, frame, step=0.25):
    """dense outlines of the selected elements: unit coords and 512-frame px, points about `step` frame px apart on curves"""
    cx, cy, r = frame; out = []
    for i in sel:
        e = els[i]; subs = []
        for sub in e["subs"]:
            U = (_flat(sub, step * r / R0) - (cx, cy)) / r; subs.append(dict(pts=U, px=U * R0 + C0, area=_area(U), cubics=sum(s[0] == "C" for s in sub), lines=sum(s[0] == "L" for s in sub)))
        big = max(subs, key=lambda s: abs(s["area"]))
        for s in subs:      # a hole = a subpath that lies inside a larger subpath of the same element
            s["hole"] = s is not big and any(o is not s and abs(o["area"]) > abs(s["area"]) and cv2.pointPolygonTest(o["pts"].astype(np.float32).reshape(-1, 1, 2), tuple(map(float, s["pts"][0])), False) > 0 for o in subs)
        out.append(dict(index=i, fill=e["fill"], subpaths=subs))
    return out
def circularity(els, sel, frame):
    """one least-squares circle per cubic segment. -> per element: list of dict(len, turn_deg, r, res = max |residual|; all in R units)"""
    cx, cy, r = frame; res = {}
    for i in sel:
        rows = []
        for sub in els[i]["subs"]:
            for s in sub:
                if s[0] != "C": continue
                P = (np.array(s[1:]) - (cx, cy)) / r; t = np.linspace(0, 1, 65)[:, None]; Q = (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t * t * P[2] + t ** 3 * P[3]
                L = float(np.hypot(*np.diff(Q, axis=0).T).sum())
                if L < 1e-6: continue
                m = Q.mean(0); A = np.c_[2 * (Q - m), np.ones(len(Q))]; sol = np.linalg.lstsq(A, ((Q - m) ** 2).sum(1), rcond=None)[0]
                rr = math.sqrt(max(1e-18, sol[2] + sol[0] ** 2 + sol[1] ** 2)); e = np.abs(np.hypot(Q[:, 0] - m[0] - sol[0], Q[:, 1] - m[1] - sol[1]) - rr).max()
                d = np.diff(Q, axis=0); h = np.unwrap(np.arctan2(d[:, 1], d[:, 0])); ch = np.linalg.norm(Q - (Q[0] + (Q[-1] - Q[0]) * t), axis=1).max()   # chord-to-curve bound for near-straight pieces
                rows.append(dict(len=L, turn_deg=float(abs(math.degrees(h[-1] - h[0]))), r=float(rr), res=float(min(e, ch))))
        res[i] = rows
    return res

# ------------------------------------------------------------------ CLI
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="SVG -> dense outlines + clean 512 px scan / mask (see the module docstring)")
    ap.add_argument("svg"); ap.add_argument("--list", action="store_true"); ap.add_argument("--check"); ap.add_argument("--select"); ap.add_argument("--out"); ap.add_argument("--json")
    ap.add_argument("--frame"); ap.add_argument("--step", type=float, default=0.25); ap.add_argument("--circ", action="store_true"); a = ap.parse_args()
    els = load(a.svg)
    if a.list or not (a.check or a.select):
        for e in els:
            P = np.array([q for sub in e["subs"] for s in sub for q in s[1:]])
            print(f"{e['index']:3d} {e['tag']:8s} fill={e['fill']:12s} subpaths={len(e['subs'])} lines={sum(s[0] == 'L' for sub in e['subs'] for s in sub)} cubics={sum(s[0] == 'C' for sub in e['subs'] for s in sub)} "
                  f"bbox=({P[:, 0].min():.1f},{P[:, 1].min():.1f})-({P[:, 0].max():.1f},{P[:, 1].max():.1f})" + (f" gradient stops={[s[1] for s in e['grad']['stops']]}" if e["grad"] else ""))
    if a.check:
        ref = cv2.imread(a.check, cv2.IMREAD_UNCHANGED); H, W = ref.shape[:2]
        ink = (ref[:, :, 3] > 127) if ref.ndim == 3 and ref.shape[2] == 4 else (cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY) < 250 if ref.ndim == 3 else ref < 250)
        vb = [float(v) for v in re.split(r"[ ,]+", ET.parse(a.svg).getroot().get("viewBox").strip())]; k = W / vb[2]; m = np.zeros((H, W), np.uint8)
        for e in els: cv2.fillPoly(m, [np.round((_flat(sub, 0.25 / k) - (vb[0], vb[1])) * k * 16).astype(np.int32) for sub in e["subs"]], 1, cv2.LINE_8, 4)
        print(json.dumps(dict(check=a.check, iou=round(float(((m > 0) & ink).sum() / max(1, ((m > 0) | ink).sum())), 4), ref_ink_px=int(ink.sum()), svg_ink_px=int((m > 0).sum()))))
    if a.select:
        sel = [int(v) for v in a.select.split(",")]; fr = tuple(float(v) for v in a.frame.split(",")) if a.frame else frame_of(els, sel)
        print(json.dumps(dict(frame=dict(cx=round(fr[0], 3), cy=round(fr[1], 3), r=round(fr[2], 3)), svg_units_per_frame_px=round(fr[2] / R0, 4))))
        scan, mask = render(els, sel, fr); outs = outlines(els, sel, fr, a.step)
        if a.out: cv2.imwrite(a.out + ".scan.png", scan); cv2.imwrite(a.out + ".mask.png", mask); print("wrote", a.out + ".scan.png", a.out + ".mask.png")
        circ = circularity(els, sel, fr)
        for o in outs:
            o.update(render.info[o["index"]]); c = circ[o["index"]]; rs = sorted(x["res"] for x in c) or [0]
            o["circ"] = dict(cubics=len(c), median_res_pct=round(100 * rs[len(rs) // 2], 3), max_res_pct=round(100 * rs[-1], 3), over_0p1_pct=sum(v > 0.001 for v in rs))
            print(f"element {o['index']}: fill {o['fill']} -> flat {o['color']} (mean {o['mean_color']}); " + "; ".join(f"{'hole' if s['hole'] else 'outline'} {len(s['pts'])} pts, {s['cubics']} cubics + {s['lines']} lines, area {s['area']:+.4f}" for s in o["subpaths"]))
            if a.circ:
                print(f"   one circle per cubic: median residual {o['circ']['median_res_pct']} % R, worst {o['circ']['max_res_pct']} % R, {o['circ']['over_0p1_pct']} of {len(c)} cubics off by more than 0.1 % R")
                for x in c: print(f"     len {x['len']:.3f} R  turn {x['turn_deg']:6.1f} deg  r {x['r']:8.3f}  residual {100 * x['res']:.3f} % R")
        if a.json:
            json.dump(dict(svg=a.svg, frame=dict(cx=fr[0], cy=fr[1], r=fr[2]), elements=[dict(index=o["index"], fill=o["fill"], color=o["color"], mean_color=o["mean_color"], circ=o["circ"],
                      subpaths=[dict(hole=bool(s["hole"]), area=round(s["area"], 5), cubics=s["cubics"], lines=s["lines"], pts=np.round(s["pts"], 5).tolist()) for s in o["subpaths"]]) for o in outs]), open(a.json, "w"))
            print("wrote", a.json)
