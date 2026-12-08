"""Fit the FEWEST tangent circular arcs and straight lines to every closed outline of a mask / scan / traced contour.
DESIGN-RULES.md step b: the trace is a measurement; this turns it into the arcs a designer would have drawn, so that the
radii and centres can be READ (ratio series? centres on thirds / golden / module lines?) before a proportional rebuild.

CLI
  python tools/arcfit.py shapes/pFFF/<id>.mask.png            (or .scan.png; ink = darker than --thr after --blur)
        [--tol 1.0]        tolerance in px of the 512 px frame (1 px = 1/220 R). Independent pieces stay within tol, the tangent
                           chain within 1.5 tol, on the FITTED points (`max_fit`); welding run ends at corners can add a little.
                           Points nearer than k/2 px to a corner (blurred tips) are not fitted: `max_all` includes them.
                           A short blunt end between two corners is closed by a straight [cap]; a cap is a chord, not a fit, and may exceed tol.
        [--thr 128] [--blur 1.0] [--min-area 30]
        [--corner-deg 45] [--k 8]   a corner = the outline turns more than corner-deg within +-k px
        [--break-deg 10]   a joint whose two free fits differ in heading by more than this may be declared a corner
        [--json out.json]  full result (pieces, joints, residuals)
        [--spec out.json]  a minimal spec (one shape step of closed `path` items) that tools/verify_fill.py can score
        [--overlay out.png] the fit drawn over the image, 3x: arcs alternate red/blue, corners yellow, centres as crosses
        [--quiet]
  python tools/arcfit.py contours.json ...   a JSON list of point lists in UNIT coords (or trace.py's [{"t":"poly","pts":..}])
  Prints one block per outline: for each piece  line|arc, centre, radius, start/end angle (deg, y down, clockwise on screen),
  length, rms and max residual, and the signed residual at 8 positions along the piece (+ = the outline lies outside the
  circle / left of the line; all in % of R); then the joints: "tangent" or "CORNER <deg>".

Import
  from arcfit import fit_mask, fit_contour, to_items, describe, circle_fit
  outs = fit_mask("x.mask.png", tol=1.0)          # list of outlines, see fit_contour
  out  = fit_contour(pts_px, tol=1.0)             # pts_px: Nx2 closed contour in px of the 512 frame, any spacing
  out["pieces"][i] = dict(t="arc"|"line", c=[x,y], r, a0, a1, ccw, a=[x,y], b=[x,y], len, rms, max, res=[8 values], n)   (UNIT coords;
                     rms / max / res in % of R, over the fitted points nearest to that piece);  out["max_fit"], out["max_all"]
  out["joints"][i] = dict(at=[x,y], turn=deg, corner=bool, why=...)     joint i sits between piece i-1 and piece i
  to_items(outs) -> spec items: {"t":"path","closed":True,"fill":"ink"|"paper","segs":[...]}

How it works
  1. contour: cv2 contour of the blurred, thresholded image, each point pulled to the grey level `thr` along the gradient
     (sub-pixel), resampled every 1 px.
  2. corners: where the heading turns more than corner-deg inside +-k px. The outline is cut there into smooth RUNS; the
     points nearer than `trim` px to a corner are left out of the fit (a blurred mask rounds every tip).
  3. per run, dynamic programming finds the MINIMUM number of independent pieces (least-squares circle, or line) whose
     worst residual is <= tol; ties are broken by total squared residual.
  4. the run is refitted as ONE tangent-continuous chain (start point, heading, then curvature + length per piece: tangency
     holds by construction). If that chain cannot stay within 1.5 tol and a joint's two free fits differ by > break-deg,
     tangency "genuinely breaks" there: the run is cut at that joint (reported as CORNER with why="tangency breaks").
  5. runs are joined at corners by intersecting their end pieces (if they do not meet near the tip, a short straight cap).

Pitfalls (read before trusting a radius)
  - The radius of a SHORT or FLAT arc is weak: an arc that turns only 20 deg can change radius by tens of percent inside
    1 px. Compare `len`/`r` (the turn) before reading a ratio; the tool prints `turn`.
  - tol is in px of the 512 frame, NOT of the photo. A logo that is 60 photo px wide has 1 photo px = 7 frame px: sweep
    --tol (1, 2, 3.5, 7) and see where the piece count stops falling. The count at the photo's own pixel is the honest one.
  - Tips rounded by blur come out as corners (good) - never read a 3 px "fillet" there as a kit circle.
  - Minimum pieces is not unique: joints can slide. Read centres and radii, then FIX them in a builder and re-score.
"""
import cv2, numpy as np, json, sys, math
from scipy.optimize import least_squares
R0 = 220.0; C0 = 256.0

# ------------------------------------------------------------------ basic fits
def circle_fit(P):
    """least-squares circle through points P (Nx2): algebraic start, then geometric refinement. -> (cx, cy, r)"""
    P = np.asarray(P, float); m = P.mean(0); Q = P - m
    A = np.c_[2 * Q, np.ones(len(Q))]; sol = np.linalg.lstsq(A, (Q ** 2).sum(1), rcond=None)[0]
    cx, cy = sol[0], sol[1]; r = math.sqrt(max(1e-12, sol[2] + cx * cx + cy * cy))
    if len(P) > 3 and r < 1e5:
        f = lambda v: np.hypot(Q[:, 0] - v[0], Q[:, 1] - v[1]) - v[2]
        try:
            v = least_squares(f, [cx, cy, r], method="lm", max_nfev=40).x
            if abs(v[2]) < 1e6: cx, cy, r = v[0], v[1], abs(v[2])
        except Exception: pass
    return cx + m[0], cy + m[1], r
def _kasa(Q):
    A = np.c_[2 * Q, np.ones(len(Q))]; sol, *_ = np.linalg.lstsq(A, (Q ** 2).sum(1), rcond=None)
    return sol[0], sol[1], math.sqrt(max(1e-12, sol[2] + sol[0] ** 2 + sol[1] ** 2))
def _line_res(Q):
    m = Q.mean(0); u = np.linalg.svd(Q - m, full_matrices=False)[2][0]
    if np.dot(Q[-1] - Q[0], u) < 0: u = -u
    return (Q - m) @ np.array([-u[1], u[0]]), m, u
def _piece_free(Q, tol):
    """best single primitive through the ordered points Q: ('line', m, u) or ('arc', cx, cy, r); + max residual, sse"""
    d, m, u = _line_res(Q)
    if len(Q) < 3 or np.abs(d).max() <= 0.5 * tol: return ("line", m, u), float(np.abs(d).max()), float((d ** 2).sum())
    c = Q.mean(0); cx, cy, r = _kasa(Q - c); e = np.hypot(Q[:, 0] - c[0] - cx, Q[:, 1] - c[1] - cy) - r
    if np.abs(e).max() < np.abs(d).max() and r < 4000: return ("arc", cx + c[0], cy + c[1], r), float(np.abs(e).max()), float((e ** 2).sum())
    return ("line", m, u), float(np.abs(d).max()), float((d ** 2).sum())

# ------------------------------------------------------------------ contours
def contours_from_image(img, thr=128, blur=1.0, min_area=30):
    """-> list of (pts Nx2 px, hole?) : sub-pixel iso-contours at grey level thr, 1 px spacing, outer first"""
    g = cv2.GaussianBlur(img.astype(np.float32), (0, 0), blur) if blur > 0 else img.astype(np.float32)
    ink = (g < thr).astype(np.uint8) * 255
    cs, h = cv2.findContours(ink, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3) / 8
    def depth(i):
        d = 0
        while h[0][i][3] != -1: i = h[0][i][3]; d += 1
        return d
    out = []
    for i in sorted(range(len(cs)), key=lambda i: (depth(i), -cv2.contourArea(cs[i]))):
        if cv2.contourArea(cs[i]) < min_area: continue
        p = cs[i].reshape(-1, 2).astype(np.float32)
        for _ in range(3):
            v = cv2.remap(g, p[:, 0], p[:, 1], cv2.INTER_LINEAR); ax = cv2.remap(gx, p[:, 0], p[:, 1], cv2.INTER_LINEAR); ay = cv2.remap(gy, p[:, 0], p[:, 1], cv2.INTER_LINEAR)
            s = (thr - v) / (ax ** 2 + ay ** 2 + 1e-3); st = np.c_[s * ax, s * ay]; n = np.linalg.norm(st, axis=1, keepdims=True); st = st * np.minimum(1, 1.0 / np.maximum(n, 1e-9))
            p = p + st.astype(np.float32)
        out.append((resample(p.astype(float), 1.0), depth(i) % 2 == 1))
    return out
def resample(P, step=1.0):
    """closed polyline -> points every `step` along it"""
    P = np.asarray(P, float); Q = np.vstack([P, P[:1]]); d = np.hypot(*np.diff(Q, axis=0).T); keep = np.r_[True, d > 1e-6]; Q = Q[keep]
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; n = max(8, int(round(s[-1] / step))); t = np.arange(n) * s[-1] / n
    return np.c_[np.interp(t, s, Q[:, 0]), np.interp(t, s, Q[:, 1])]

# ------------------------------------------------------------------ chain model (tangent by construction)
def _chain(v, m):
    """params -> per piece (p0, th0, kappa, L). v = x0, y0, th0, k_1..k_m, L_1..L_m"""
    p = np.array(v[:2]); th = v[2]; out = []
    for i in range(m):
        k, L = v[3 + i], v[3 + m + i]; out.append((p.copy(), th, k, L))
        mid = th + k * L / 2; p = p + L * np.sinc(k * L / (2 * math.pi)) * np.array([math.cos(mid), math.sin(mid)]); th = th + k * L
    return out
def _dist(Q, p0, th, k):
    """signed distance of points Q to the curve of curvature k leaving p0 at heading th (stable through k = 0)"""
    t = np.array([math.cos(th), math.sin(th)]); n = np.array([-t[1], t[0]]); u = (Q - p0) @ t; w = (Q - p0) @ n
    A = k * (u * u + w * w) - 2 * w
    return A / (np.sqrt(np.maximum(1e-12, 1 + k * A)) + 1)        # = (|q - c| - r) * sign(k); -> -w for k = 0
def _prim(p0, th, k, L, tol):
    """chain piece -> primitive dict in px"""
    mid = th + k * L / 2; p1 = p0 + L * np.sinc(k * L / (2 * math.pi)) * np.array([math.cos(mid), math.sin(mid)])
    if abs(k) < 1e-9 or abs(k) * L * L / 8 < 0.25 * tol or abs(1 / k) > 4000: return dict(t="line", a=p0.copy(), b=p1)
    n = np.array([-math.sin(th), math.cos(th)]); return dict(t="arc", c=p0 + n / k, r=abs(1 / k), sgn=1 if k > 0 else -1, a=p0.copy(), b=p1)
def _pd(g, Q):
    """signed distance of points Q to primitive g (+ = outside the circle / left of the line a->b on screen... see docstring)"""
    if g["t"] == "line":
        u = g["b"] - g["a"]; u = u / max(1e-12, np.linalg.norm(u)); return (Q - g["a"]) @ np.array([-u[1], u[0]])
    return np.hypot(Q[:, 0] - g["c"][0], Q[:, 1] - g["c"][1]) - g["r"]
def _heading(g, at_end):
    if g["t"] == "line": u = g["b"] - g["a"]; return math.atan2(u[1], u[0])
    p = g["b"] if at_end else g["a"]; a = math.atan2(p[1] - g["c"][1], p[0] - g["c"][0]); return a + g["sgn"] * math.pi / 2
def _free_prim(Q, tol):
    f, mx, sse = _piece_free(Q, tol)
    if f[0] == "line":
        _, m, u = f; return dict(t="line", a=m + u * ((Q[0] - m) @ u), b=m + u * ((Q[-1] - m) @ u))
    cx, cy, r = circle_fit(Q); c = np.array([cx, cy]); pr = lambda q: c + (q - c) * r / max(1e-9, np.linalg.norm(q - c))
    a, b = pr(Q[0]), pr(Q[-1]); mid = pr(Q[len(Q) // 2]); cr = (mid - a)[0] * (b - mid)[1] - (mid - a)[1] * (b - mid)[0]
    return dict(t="arc", c=c, r=r, sgn=1 if cr > 0 else -1, a=a, b=b)

def _segment(Q, tol, maxn=200):
    """minimum number of independent pieces within tol -> list of (i, j) index pairs into Q (pieces share end points)"""
    n = len(Q); st = max(1, int(math.ceil(n / maxn))); idx = list(range(0, n - 1, st)) + [n - 1]; m = len(idx)
    INF = 10 ** 9; best = [(INF, 0.0, -1)] * m; best[0] = (0, 0.0, -1)
    for a in range(m - 1):
        if best[a][0] >= INF: continue
        fails = 0
        for b in range(a + 1, m):
            _, mx, sse = _piece_free(Q[idx[a]:idx[b] + 1], tol)
            if mx <= tol:
                fails = 0; cand = (best[a][0] + 1, best[a][1] + sse, a)
                if cand[:2] < best[b][:2]: best[b] = cand
            else:
                fails += 1
                if fails > 12 and idx[b] - idx[a] > 12: break
    cuts = [m - 1]
    while best[cuts[-1]][2] >= 0: cuts.append(best[cuts[-1]][2])
    cuts = cuts[::-1]; return [(idx[cuts[i]], idx[cuts[i + 1]]) for i in range(len(cuts) - 1)]

def _fit_run(Q, tol, break_deg):
    """smooth run of ordered points -> list of sub-runs; each sub-run = (prims, break_before_deg or None)"""
    if len(Q) < 3: return [([dict(t="line", a=Q[0].copy(), b=Q[-1].copy())], None, Q)]
    segs = _segment(Q, tol); free = [_free_prim(Q[i:j + 1], tol) for i, j in segs]; m = len(segs)
    if m == 1: return [(free, None, Q)]
    jump = [math.degrees((_heading(free[i + 1], False) - _heading(free[i], True) + math.pi) % (2 * math.pi) - math.pi) for i in range(m - 1)]
    v0 = [*free[0]["a"], _heading(free[0], False)] + [0 if g["t"] == "line" else g["sgn"] / g["r"] for g in free] + [float(np.hypot(*np.diff(Q[i:j + 1], axis=0).T).sum()) for i, j in segs]
    def res(v):
        ch = _chain(v, m); return np.concatenate([_dist(Q[i:j + 1], ch[q][0], ch[q][1], ch[q][2]) for q, (i, j) in enumerate(segs)])
    while True:
        try: sol = least_squares(res, v0, method="lm", max_nfev=400); v = sol.x; worst = float(np.abs(res(v)).max())
        except Exception: v = np.array(v0, float); worst = 1e9
        Ls = list(v[3 + m:]); q = int(np.argmin(Ls))
        if m == 1 or Ls[q] >= 3.0: break                      # a piece shorter than 3 px is not a piece: merge it into a neighbour and refit
        z = q - 1 if q == m - 1 or (q > 0 and Ls[q - 1] < Ls[q + 1]) else q; segs = segs[:z] + [(segs[z][0], segs[z + 1][1])] + segs[z + 2:]
        free = [_free_prim(Q[i:j + 1], tol) for i, j in segs]; m = len(segs)
        if m == 1: return [(free, None, Q)]
        jump = [math.degrees((_heading(free[i + 1], False) - _heading(free[i], True) + math.pi) % (2 * math.pi) - math.pi) for i in range(m - 1)]
        v0 = [*free[0]["a"], _heading(free[0], False)] + [0 if g["t"] == "line" else g["sgn"] / g["r"] for g in free] + [float(np.hypot(*np.diff(Q[i:j + 1], axis=0).T).sum()) for i, j in segs]
    if worst > 1.5 * tol and max(abs(x) for x in jump) > break_deg:
        q = int(np.argmax(np.abs(jump))); cut = segs[q][1]
        A = _fit_run(Q[:cut + 1], tol, break_deg); B = _fit_run(Q[cut:], tol, break_deg)
        B[0] = (B[0][0], jump[q], B[0][2]); return A + B
    if worst > 1.5 * tol:                                       # no tangent chain with this few pieces: keep the free pieces, every joint a (small) break
        return [([g], None if z == 0 else jump[z - 1], Q[i:j + 1]) for z, (g, (i, j)) in enumerate(zip(free, segs))]
    return [([_prim(*c, tol) for c in _chain(v, m)], None, Q)]

def _meet(g, h, hint):
    """intersection of primitives g and h nearest to hint (None if they do not meet)"""
    def lin(g): u = g["b"] - g["a"]; return g["a"], u / max(1e-12, np.linalg.norm(u))
    c = []
    if g["t"] == "line" and h["t"] == "line":
        (p, u), (q, w) = lin(g), lin(h); D = u[0] * w[1] - u[1] * w[0]
        if abs(D) > 1e-9: t = ((q - p)[0] * w[1] - (q - p)[1] * w[0]) / D; c = [p + t * u]
    elif g["t"] == "arc" and h["t"] == "arc":
        d = h["c"] - g["c"]; D = np.linalg.norm(d)
        if D > 1e-9:
            x = (D * D + g["r"] ** 2 - h["r"] ** 2) / (2 * D); h2 = g["r"] ** 2 - x * x
            if h2 >= 0: m = g["c"] + x * d / D; n = np.array([-d[1], d[0]]) / D * math.sqrt(h2); c = [m + n, m - n]
    else:
        L, A = (g, h) if g["t"] == "line" else (h, g); p, u = lin(L); b = (A["c"] - p) @ u; disc = b * b - ((A["c"] - p) @ (A["c"] - p) - A["r"] ** 2)
        if disc >= 0: c = [p + (b + s * math.sqrt(disc)) * u for s in (-1, 1)]
    return min(c, key=lambda q: np.linalg.norm(q - hint)) if c else None

# ------------------------------------------------------------------ one closed outline
def fit_contour(pts_px, tol=1.0, corner_deg=45.0, k=8, break_deg=10.0, trim=None, hole=False):
    """Closed contour (px of the 512 frame) -> dict(pieces=[...], joints=[...], n_arcs, n_lines, n_corners, max, rms) in UNIT coords."""
    P = resample(np.asarray(pts_px, float), 1.0); n = len(P); trim = k // 2 if trim is None else trim
    k = max(2, min(k, n // 8)); a = P - np.roll(P, k, 0); b = np.roll(P, -k, 0) - P
    turn = np.degrees(np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(1))); at = np.abs(turn)
    corners = [i for i in range(n) if at[i] >= corner_deg and at[i] == max(at[(i + j) % n] for j in range(-k, k + 1))]
    corners = [c for q, c in enumerate(corners) if q == 0 or c - corners[q - 1] > 1]         # plateaus
    runs = []                                               # (prims, corner info before this run, points)
    if not corners:
        s = int(np.argmax(at)); Q = np.roll(P, -s, 0); Q = np.vstack([Q, Q[:1]]); sub = _fit_run(Q, tol, break_deg)
        for q, (pr, br, pts) in enumerate(sub): runs.append((pr, dict(at=pts[0], turn=br if br is not None else 0.0, corner=br is not None, why="tangency breaks" if br is not None else "seam"), pts))
    else:
        for q, c in enumerate(corners):
            e = corners[(q + 1) % len(corners)]; ln = (e - c) % n or n; ids = [(c + j) % n for j in range(trim, ln - trim + 1)]
            info = dict(at=P[c], turn=float(turn[c]), corner=True, why="sharp turn")
            if len(ids) < 4: runs.append(([], info, P[[c, e % n]])); continue
            for z, (pr, br, pts) in enumerate(_fit_run(P[ids], tol, break_deg)):
                runs.append((pr, info if z == 0 else dict(at=pts[0], turn=br, corner=True, why="tangency breaks"), pts))
    # drop empty runs (two corners closer than 2 trim): their neighbours meet directly
    keep = [r for r in runs if r[0]]
    if not keep: return None
    prims, joints, owner = [], [], []
    for q, (pr, info, pts) in enumerate(keep):
        for z, g in enumerate(pr):
            prims.append(g); owner.append(q)
            joints.append(info if z == 0 else dict(at=g["a"], turn=0.0, corner=False, why="tangent"))
    m = len(prims); caps = {}
    for i in range(m):                                         # weld the run ends
        g, h = prims[i - 1], prims[i]; J = joints[i]
        if not J["corner"] and J["why"] == "tangent": h["a"] = g["b"]; continue
        if m == 1: continue
        hint = (g["b"] + h["a"]) / 2; x = _meet(g, h, hint) if g is not h else None
        ext = max(1.5 * k, 4 * tol)
        if J["why"] == "tangency breaks" and (x is None or np.linalg.norm(x - hint) > 2 * tol): x = None; g["b"] = hint.copy(); h["a"] = hint.copy(); J["at"] = hint
        if x is not None and np.linalg.norm(x - hint) <= ext and 1.0 < _param(g, x) < _param(g, g["b"]) + ext and -ext < _param(h, x) < _param(h, h["b"]) - 1.0: g["b"] = x; h["a"] = x; J["at"] = x
        elif np.linalg.norm(g["b"] - h["a"]) > 1e-6: caps[i] = dict(t="line", a=g["b"].copy(), b=h["a"].copy(), cap=True)
        if J["why"] != "sharp turn" or x is not None:
            J["turn"] = math.degrees((_heading(h, False) - _heading(g, True) + math.pi) % (2 * math.pi) - math.pi)
            if J["why"] == "seam": J["corner"] = abs(J["turn"]) > break_deg
    out_p, out_j = [], []
    for i in range(m):
        if i in caps:
            out_p.append(caps[i]); out_j.append(dict(joints[i], why=joints[i]["why"] + " (cap starts)")); out_j.append(dict(at=caps[i]["b"], turn=float("nan"), corner=True, why="cap ends"))
        else: out_j.append(joints[i])
        out_p.append(prims[i])
    # residuals: every contour point against its nearest piece (trimmed tip points included in `max_all`, not in the pieces' own stats)
    Pall = P; P = np.vstack([r[2] for r in keep]); D = np.stack([np.abs(_pd(g, P)) + _off_end(g, P) for g in out_p]); near = D.argmin(0); pieces = []
    U = lambda p: [round(float((p[0] - C0) / R0), 5), round(float((p[1] - C0) / R0), 5)]
    for i, g in enumerate(out_p):
        Q = P[near == i]; d = _pd(g, Q) if len(Q) else np.zeros(1); L = float(np.linalg.norm(g["b"] - g["a"]))
        rec = dict(t=g["t"], a=U(g["a"]), b=U(g["b"]))
        if g["t"] == "arc":
            a0 = math.degrees(math.atan2(g["a"][1] - g["c"][1], g["a"][0] - g["c"][0])); a1 = math.degrees(math.atan2(g["b"][1] - g["c"][1], g["b"][0] - g["c"][0]))
            if g["sgn"] > 0:
                while a1 < a0: a1 += 360
            else:
                while a1 > a0: a1 -= 360
            L = abs(math.radians(a1 - a0)) * g["r"]; rec.update(c=U(g["c"]), r=round(g["r"] / R0, 5), a0=round(a0, 3), a1=round(a1, 3), ccw=g["sgn"] < 0, turn=round(abs(a1 - a0), 1))
            pos = ((np.degrees(np.arctan2(Q[:, 1] - g["c"][1], Q[:, 0] - g["c"][0])) - a0) * g["sgn"]) % 360 / max(1e-9, abs(a1 - a0)) if len(Q) else np.zeros(1)
        else:
            u = (g["b"] - g["a"]) / max(1e-9, L); pos = ((Q - g["a"]) @ u) / max(1e-9, L) if len(Q) else np.zeros(1)
        if g.get("cap"): rec["cap"] = True
        bins = [d[(pos >= q / 8) & (pos < (q + 1) / 8)] for q in range(8)]
        rec.update(len=round(L / R0, 4), n=int(len(Q)), rms=round(float(np.sqrt((d ** 2).mean())) / R0 * 100, 3), max=round(float(np.abs(d).max()) / R0 * 100, 3),
                   res=[round(float(x.mean()) / R0 * 100, 2) if len(x) else None for x in bins])
        pieces.append(rec)
    dfit = D.min(0); dmin = np.stack([np.abs(_pd(g, Pall)) + _off_end(g, Pall) for g in out_p]).min(0)
    return dict(max_fit=round(float(dfit.max()) / R0 * 100, 3), hole=bool(hole), pieces=pieces, joints=[dict(at=U(j["at"]), turn=None if j["turn"] != j["turn"] else round(float(j["turn"]), 1), corner=bool(j["corner"]), why=j["why"]) for j in out_j],
                n_arcs=sum(p["t"] == "arc" for p in pieces), n_lines=sum(p["t"] == "line" for p in pieces), n_corners=sum(j["corner"] for j in out_j),
                max_all=round(float(dmin.max()) / R0 * 100, 3), rms_all=round(float(np.sqrt((dmin ** 2).mean())) / R0 * 100, 3), tol_pct=round(tol / R0 * 100, 3), points=n)
def _param(g, p):
    """arc length from the start of piece g to the foot of point p, measured along g's direction (negative before the start)"""
    if g["t"] == "line": u = g["b"] - g["a"]; return float((p - g["a"]) @ u / max(1e-9, np.linalg.norm(u)))
    a0 = math.atan2(g["a"][1] - g["c"][1], g["a"][0] - g["c"][0]); t = ((math.atan2(p[1] - g["c"][1], p[0] - g["c"][0]) - a0) * g["sgn"]) % (2 * math.pi)
    return float((t if t < 1.5 * math.pi else t - 2 * math.pi) * g["r"])
def _off_end(g, P):
    """penalty (px) for points beyond the ends of piece g, so that `nearest piece` respects the piece's extent"""
    if g["t"] == "line":
        L = np.linalg.norm(g["b"] - g["a"]); u = (g["b"] - g["a"]) / max(1e-9, L); s = (P - g["a"]) @ u; return np.maximum(0, np.maximum(-s, s - L))
    a0 = math.atan2(g["a"][1] - g["c"][1], g["a"][0] - g["c"][0]); a1 = math.atan2(g["b"][1] - g["c"][1], g["b"][0] - g["c"][0]); span = ((a1 - a0) * g["sgn"]) % (2 * math.pi)
    if span < 1e-9: span = 2 * math.pi
    t = ((np.arctan2(P[:, 1] - g["c"][1], P[:, 0] - g["c"][0]) - a0) * g["sgn"]) % (2 * math.pi); over = np.where(t <= span, 0, np.minimum(t - span, 2 * math.pi - t)); return over * g["r"]

# ------------------------------------------------------------------ whole image / export / report
def fit_mask(path, tol=1.0, thr=128, blur=1.0, min_area=30, **kw):
    """image file (ink dark) -> list of fitted outlines (see fit_contour). Outer outlines first, then holes."""
    img = cv2.imread(path, 0)
    if img is None: raise IOError(path)
    out = []
    for pts, hole in contours_from_image(img, thr, blur, min_area):
        r = fit_contour(pts, tol, hole=hole, **kw)
        if r: out.append(r)
    return out
def fit_points(lists, tol=1.0, **kw):
    """list of closed point lists in UNIT coords -> fitted outlines"""
    return [r for r in (fit_contour(np.asarray(p, float) * R0 + C0, tol, **kw) for p in lists) if r]
def to_items(outs):
    """fitted outlines -> spec items (closed `path`, fill ink / paper for holes)"""
    items = []
    for o in outs:
        segs = []
        for p in o["pieces"]:
            if p["t"] == "line": segs.append({"t": "line", "a": p["a"], "b": p["b"]})
            else:
                s = {"t": "arc", "c": p["c"], "r": p["r"], "a0": p["a0"], "a1": p["a1"]}
                if p["ccw"]: s["ccw"] = True
                segs.append(s)
        items.append({"t": "path", "closed": True, "fill": "paper" if o["hole"] else "ink", "segs": segs})
    return items
def describe(outs, file=sys.stdout):
    for q, o in enumerate(outs):
        print(f"outline {q}{' (hole)' if o['hole'] else ''}: {o['n_arcs']} arcs + {o['n_lines']} lines, {o['n_corners']} corners, {o['points']} px; fitted points max {o['max_fit']} % R (tol {o['tol_pct']}); all points incl. trimmed tips: rms {o['rms_all']} max {o['max_all']}", file=file)
        for i, p in enumerate(o["pieces"]):
            j = o["joints"][i]; print(f"   joint {i}: at ({j['at'][0]:+.3f},{j['at'][1]:+.3f})  " + (f"CORNER {j['turn']} deg ({j['why']})" if j["corner"] else j["why"]), file=file)
            if p["t"] == "arc": print(f"   {i}: arc  c=({p['c'][0]:+.4f},{p['c'][1]:+.4f}) r={p['r']:.4f}  {p['a0']:.1f} -> {p['a1']:.1f} deg{' ccw' if p['ccw'] else ''} (turn {p['turn']})  len {p['len']}  rms {p['rms']} max {p['max']}  res {p['res']}", file=file)
            else: print(f"   {i}: line ({p['a'][0]:+.4f},{p['a'][1]:+.4f}) -> ({p['b'][0]:+.4f},{p['b'][1]:+.4f}){' [cap]' if p.get('cap') else ''}  len {p['len']}  rms {p['rms']} max {p['max']}  res {p['res']}", file=file)
def overlay(img, outs, path, S=3):
    g = cv2.cvtColor(cv2.resize(img, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC), cv2.COLOR_GRAY2BGR); g = (g * 0.45 + 140).astype(np.uint8)
    T = lambda p: (int(round((p[0] * R0 + C0) * S * 16)), int(round((p[1] * R0 + C0) * S * 16)))
    for o in outs:
        for i, p in enumerate(o["pieces"]):
            col = ((40, 40, 220), (200, 90, 20))[i % 2] if not p.get("cap") else (0, 160, 0)
            if p["t"] == "line": pts = [p["a"], p["b"]]
            else:
                pts = [(p["c"][0] + p["r"] * math.cos(t), p["c"][1] + p["r"] * math.sin(t)) for t in np.radians(np.linspace(p["a0"], p["a1"], max(4, int(abs(p["a1"] - p["a0"])))))]
                c = T(p["c"]); cv2.drawMarker(g, (c[0] // 16, c[1] // 16), col, cv2.MARKER_CROSS, 12, 1)
            cv2.polylines(g, [np.array([T(q) for q in pts], np.int32)], False, col, 2, cv2.LINE_AA, 4)
        for j in o["joints"]:
            c = T(j["at"]); cv2.circle(g, c, (5 if j["corner"] else 3) * 16, (0, 210, 255) if j["corner"] else (60, 60, 60), -1 if j["corner"] else 1, cv2.LINE_AA, 4)
    cv2.imwrite(path, g)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="fewest tangent arcs + lines per closed outline (see the module docstring)")
    ap.add_argument("src"); ap.add_argument("--tol", type=float, default=1.0); ap.add_argument("--thr", type=float, default=128); ap.add_argument("--blur", type=float, default=1.0)
    ap.add_argument("--min-area", type=float, default=30); ap.add_argument("--corner-deg", type=float, default=45); ap.add_argument("--k", type=int, default=8); ap.add_argument("--break-deg", type=float, default=10)
    ap.add_argument("--json"); ap.add_argument("--spec"); ap.add_argument("--overlay"); ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(); kw = dict(corner_deg=a.corner_deg, k=a.k, break_deg=a.break_deg); img = None
    if a.src.lower().endswith(".json"):
        d = json.load(open(a.src, encoding="utf-8")); outs = fit_points([x["pts"] if isinstance(x, dict) else x for x in d], a.tol, **kw)
    else:
        img = cv2.imread(a.src, 0); outs = fit_mask(a.src, a.tol, a.thr, a.blur, a.min_area, **kw)
    if not a.quiet: describe(outs)
    print(json.dumps(dict(outlines=len(outs), arcs=sum(o["n_arcs"] for o in outs), lines=sum(o["n_lines"] for o in outs), corners=sum(o["n_corners"] for o in outs),
                          max_fit_pct=max(o["max_fit"] for o in outs), max_all_pct=max(o["max_all"] for o in outs), tol_pct=round(a.tol / R0 * 100, 3))))
    if a.json: json.dump(outs, open(a.json, "w", encoding="utf-8"), indent=1)
    if a.spec: json.dump({"id": "arcfit", "steps": [{"role": "shape", "label": "arcfit", "note": "free arc fit", "items": to_items(outs)}]}, open(a.spec, "w", encoding="utf-8"), indent=1)
    if a.overlay and img is not None: overlay(img, outs, a.overlay)
