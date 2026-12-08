"""builderB shared helper (batch 2026-12-06): direction-snapped trace.  NOT a builder (no finish()).
snap_trace(scan, dirs, ...) traces the ink outlines of a normalised scan (like tools/trace.py) and then
  1. measures the tilt of the print from its long straight edges (median deviation from the allowed directions `dirs`),
  2. replaces every long edge that runs within `tol` degrees of an allowed direction by a ruled line of exactly that direction,
     placed at the median of the contour points of that edge (middle 60 %),
  3. pools the offsets of all parallel rulings and merges those closer than `ctol` (one ruling serves several edges);
     for directions listed in `abs_dirs` the pooling is done on |offset| (point- or mirror-symmetric marks: the same ruling both sides),
  4. rebuilds every vertex as the crossing of two consecutive rulings. Edges that follow no allowed direction stay as traced.
Result: polys whose straight edges lie on a small set of measured parallel rulings - an honest "ruler grid", every number measured.
Unit coords of the result are de-tilted and centred: scan point = centre + Rot(tilt) * model point; res["pose"] is the POSE for the verifiers.
Usage in a builder:  T = snap_trace(SCAN, dirs=(0, 90), abs_dirs=(0, 90)); T["polys"], T["rulings"][dir] -> offsets, ruling_lines(T, dir)"""
import cv2, numpy as np, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from geom import *
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
def scan_path(id_): return os.path.join(ROOT, "shapes", id_[:4], id_ + ".scan.png")
def meta(id_, page, pdf, crop, index, name, cap, fam, sym, params, steps, stroke=0.012):
    return {"id": id_, "page": page, "pdf_image": pdf, "crop": crop, "index": index, "name": name, "caption": cap, "family": fam,
            "symmetry": sym, "style": {"stroke": stroke, "fill": True}, "status": "pending", "params": params, "steps": steps}
def contours(scan, thr=150, amin=30, blur=1.0):
    g = cv2.imread(scan, 0); g = cv2.GaussianBlur(g, (0, 0), blur); inkm = (g < thr).astype("uint8") * 255
    cs, h = cv2.findContours(inkm, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
    def depth(i):
        d = 0
        while h[0][i][3] != -1: i = h[0][i][3]; d += 1
        return d
    out = []
    for i in sorted(range(len(cs)), key=lambda i: (depth(i), -cv2.contourArea(cs[i]))):
        if cv2.contourArea(cs[i]) < amin: continue
        out.append((cs[i].reshape(-1, 2).astype(float), "ink" if depth(i) % 2 == 0 else "paper"))
    return out, inkm
def _angdiff(a, d): return (a - d + 90) % 180 - 90
def snap_trace(scan, dirs=(0, 90), eps=1.6, thr=150, amin=30, tol=9, minlen=0.05, ctol=0.022, abs_dirs=(), tilt=None, centre="centroid", keep=None, short=0.08, nosnap=()):
    if centre == "extent":                                            # centre = middle of the outermost rulings of two directions (for symmetric marks)
        T0 = snap_trace(scan, dirs, eps, thr, amin, tol, minlen, ctol, (), tilt, "centroid", keep, short, nosnap); (q1, q2) = dirs[:2]; m = [(T0["rulings"][q][0] + T0["rulings"][q][-1]) / 2 for q in (q1, q2)]
        n1, n2 = [(-math.sin(math.radians(q)), math.cos(math.radians(q))) for q in (q1, q2)]; A = np.array([n1, n2]); loc = np.linalg.solve(A, np.array(m)); t = math.radians(T0["tilt"])
        centre = (T0["centre"][0] + loc[0] * math.cos(t) - loc[1] * math.sin(t), T0["centre"][1] + loc[0] * math.sin(t) + loc[1] * math.cos(t))
    cs, inkm = contours(scan, thr, amin)
    if keep: cs = [c for k, c in enumerate(cs) if keep(k, (c[0] - 256) / 220, c[1])]
    if centre == "centroid": m = cv2.moments(inkm, True); cen = ((m["m10"] / m["m00"] - 256) / 220, (m["m01"] / m["m00"] - 256) / 220)
    elif centre == "bbox": ys, xs = np.nonzero(inkm); cen = (((xs.min() + xs.max()) / 2 - 256) / 220, ((ys.min() + ys.max()) / 2 - 256) / 220)
    else: cen = centre or (0, 0)
    raw = []                                                          # per contour: (unit points, approx vertex indices, fill)
    for c, f in cs:
        ap = cv2.approxPolyDP(c.astype(np.float32).reshape(-1, 1, 2), eps, True).reshape(-1, 2)
        idx = []; j = 0
        for v in ap:
            while not (abs(c[j % len(c)][0] - v[0]) < 0.5 and abs(c[j % len(c)][1] - v[1]) < 0.5): j += 1
            idx.append(j % len(c))
        if len(idx) >= 3: raw.append(((c - 256) / 220, idx, f))
    edges = lambda u, idx: [(idx[k], idx[(k + 1) % len(idx)]) for k in range(len(idx))]
    span = lambda u, i0, i1: u[i0:i1 + 1] if i1 > i0 else np.vstack([u[i0:], u[:i1 + 1]])
    if tilt is None:                                                  # tilt = length-weighted median deviation of long edges from the allowed directions
        dv = []
        for u, idx, f in raw:
            for i0, i1 in edges(u, idx):
                d = u[i1] - u[i0]; L = math.hypot(*d)
                if L < 2 * minlen: continue
                a = math.degrees(math.atan2(d[1], d[0])); k = min(dirs, key=lambda q: abs(_angdiff(a, q)))
                if abs(_angdiff(a, k)) < tol: dv += [_angdiff(a, k)] * int(L * 50)
        tilt = float(np.median(dv)) if dv else 0.0
    ct, st = math.cos(math.radians(-tilt)), math.sin(math.radians(-tilt))
    derot = lambda u: np.stack([(u[:, 0] - cen[0]) * ct - (u[:, 1] - cen[1]) * st, (u[:, 0] - cen[0]) * st + (u[:, 1] - cen[1]) * ct], 1)
    nrm = lambda q: (-math.sin(math.radians(q)), math.cos(math.radians(q)))
    polys = []; pool = {q: [] for q in dirs}                          # pool[q]: [offset, weight, poly k, edge e]
    for ci, (u, idx, f) in enumerate(raw):
        u = derot(u); E = []
        for i0, i1 in edges(u, idx):
            d = u[i1] - u[i0]; L = math.hypot(*d); a = math.degrees(math.atan2(d[1], d[0])); q = min(dirs, key=lambda q: abs(_angdiff(a, q)))
            if L >= minlen and abs(_angdiff(a, q)) < tol and ci not in nosnap:
                s = span(u, i0, i1); n = len(s); s = s[int(n * 0.2):max(int(n * 0.8), int(n * 0.2) + 1)]; nx, ny = nrm(q)
                off = float(np.median(s[:, 0] * nx + s[:, 1] * ny)); E.append(["snap", q, off, u[i0], u[i1], L])
            else: E.append(["free", None, None, u[i0], u[i1], L])
        changed = True                                                # drop short runs of free edges between two rulings (corners rounded by the photo blur)
        while changed and len(E) > 3:
            changed = False; n = len(E)
            for k in range(n):
                if E[k][0] != "free" or E[k - 1][0] != "snap": continue
                j = k
                while E[j % n][0] == "free" and j - k < n: j += 1
                if j - k >= n or j - k > 3: continue
                if math.hypot(*(E[(j - 1) % n][4] - E[k][3])) < short:
                    drop = {i % n for i in range(k, j)}; E = [e for i, e in enumerate(E) if i not in drop]; changed = True; break
        for e_i, e in enumerate(E):
            if e[0] == "snap": pool[e[1]].append([e[2], e[5], len(polys), e_i])
        polys.append((E, f))
    rul = {}
    for q in dirs:                                                    # merge near-equal offsets (optionally on |offset|)
        ab = q in abs_dirs; items = sorted(pool[q], key=lambda t: abs(t[0]) if ab else t[0]); groups = []
        for t in items:
            v = abs(t[0]) if ab else t[0]
            if groups and v - groups[-1][-1][0] < ctol: groups[-1].append((v, t))
            else: groups.append([(v, t)])
        vals = []
        for gset in groups:
            mean = sum(v * t[1] for v, t in gset) / sum(t[1] for v, t in gset)
            for v, t in gset: polys[t[2]][0][t[3]][2] = math.copysign(mean, t[0]) if ab else mean
            vals.append(round(mean, 4))
        rul[q] = vals
    def L2(e):                                                        # edge -> (point, direction)
        if e[0] == "snap": nx, ny = nrm(e[1]); return (e[2] * nx, e[2] * ny), (math.cos(math.radians(e[1])), math.sin(math.radians(e[1])))
        d = e[4] - e[3]; return tuple(e[3]), (d[0], d[1])
    def proj(p, e): nx, ny = nrm(e[1]); t = e[2] - (p[0] * nx + p[1] * ny); return (p[0] + t * nx, p[1] + t * ny)
    out = []
    for E, f in polys:
        E2 = []                                                       # merge consecutive edges on the same ruling
        for e in E:
            if E2 and e[0] == "snap" and E2[-1][0] == "snap" and e[1] == E2[-1][1] and abs(e[2] - E2[-1][2]) < 1e-9: E2[-1][4] = e[4]
            else: E2.append(list(e))
        if len(E2) > 1 and E2[0][0] == "snap" and E2[-1][0] == "snap" and E2[0][1] == E2[-1][1] and abs(E2[0][2] - E2[-1][2]) < 1e-9: E2[0][3] = E2[-1][3]; E2.pop()
        pts = []
        for k in range(len(E2)):
            a, b = E2[k - 1], E2[k]; v = b[3]                         # vertex between edge a and edge b (originally b's start)
            if a[0] == "free" and b[0] == "free": pts.append((v[0], v[1])); continue
            (p1, d1), (p2, d2) = L2(a), L2(b); den = d1[0] * d2[1] - d1[1] * d2[0]
            if abs(den) < 0.2 * math.hypot(*d1) * math.hypot(*d2):    # nearly parallel: keep the traced corner, dropped onto each ruling
                if a[0] == "snap": pts.append(proj(v, a))
                if b[0] == "snap": pts.append(proj(v, b))
                continue
            t = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den; pts.append((p1[0] + t * d1[0], p1[1] + t * d1[1]))
        if len(pts) >= 3: it = poly(pts); it["fill"] = f; out.append(it)
    return dict(polys=out, rulings=rul, tilt=round(tilt, 2), centre=(round(cen[0], 4), round(cen[1], 4)),
                pose=f"1,{tilt:.2f},{cen[0] * 220:.2f},{cen[1] * 220:.2f}", nsnap=sum(len(v) for v in pool.values()), nfree=sum(1 for E, f in polys for e in E if e[0] == "free"),
                free=sorted([(round(math.degrees(math.atan2(*(e[4] - e[3])[::-1])) % 180, 1), round(e[5], 3)) for E, f in polys for e in E if e[0] == "free" and e[5] > 0.12], key=lambda t: -t[1]))
def ruling_lines(T, q, lim=1.12, signs=True):
    """grid items: the rulings of direction q as lines clipped to the +-lim box (both signs if the offsets were pooled on |offset|)"""
    its = []; nx, ny = -math.sin(math.radians(q)), math.cos(math.radians(q)); dx, dy = math.cos(math.radians(q)), math.sin(math.radians(q))
    offs = sorted(set(sum(([v, -v] if signs == "both" else [v] for v in T["rulings"][q]), [])))
    for o in offs:
        p = (o * nx, o * ny); ts = []
        for t in np.linspace(-2, 2, 801):
            if abs(p[0] + t * dx) <= lim and abs(p[1] + t * dy) <= lim: ts.append(t)
        if ts: its.append(line([round(p[0] + ts[0] * dx, 5), round(p[1] + ts[0] * dy, 5)], [round(p[0] + ts[-1] * dx, 5), round(p[1] + ts[-1] * dy, 5)]))
    return its
def fmt(vals): return ", ".join(f"{v:.3f}" for v in vals)
def frame(T):
    """bounding box of the traced polys as 4 grid lines + the centre dot + axes"""
    P = np.array([p for it in T["polys"] for p in it["pts"]]); x0, y0 = P.min(0); x1, y1 = P.max(0); r = lambda v: round(float(v), 4)
    return [line([r(x0), r(y0)], [r(x1), r(y0)]), line([r(x1), r(y0)], [r(x1), r(y1)]), line([r(x1), r(y1)], [r(x0), r(y1)]), line([r(x0), r(y1)], [r(x0), r(y0)]),
            line([0, r(y0)], [0, r(y1)]), line([r(x0), 0], [r(x1), 0]), dot([0, 0])], (r(x0), r(y0), r(x1), r(y1))
CAP26 = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
def traced_steps(T, dirs, abs_dirs=(), what="Outline", extra=""):
    """grid + shape steps of a direction-snapped trace: frame and axes, one step of rulings per direction, the outline"""
    fr, box = frame(T); steps = [step("grid", "Frame and axes", f"The box that holds the mark ({box[2] - box[0]:.2f} x {box[3] - box[1]:.2f} R, measured from the scan) with the centre and both axes. R is the radius of the circle the scan was normalised to.", fr)]
    for q in dirs:
        ls = ruling_lines(T, q, signs="both" if q in abs_dirs else True)
        if not ls: continue
        nm = {0: "Horizontal rulings", 90: "Vertical rulings"}.get(q, f"Rulings on the {q:g} degree slope")
        steps.append(step("grid", nm, f"{len(ls)} parallel lines; their distances from the centre are measured from the scan: {fmt(T['rulings'][q])} R" + (" on either side (the mark is symmetric, one opening serves both sides)." if q in abs_dirs else "."), ls))
    steps.append(step("shape", what, f"Outline, traced from the scan - not a construction. {T['nsnap']} straight edges that run along a ruled direction are put exactly on their ruling and the corners are the crossings of the rulings; "
                      f"the other {T['nfree']} edges stay as traced. {extra}".strip(), T["polys"]))
    return steps
