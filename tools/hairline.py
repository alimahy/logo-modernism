"""Weigh a white hairline in solid ink instead of fitting it (RESEARCH 4, METHOD E12): a unit-area blur keeps the integral, so
    W = integral across the cut of (L - L_ink) / (L_paper - L_ink)      [R], whatever the blur or the pixel phase. Read it as an UPPER
    bound: if the photo was blurred in light and sharpened afterwards, both readings come out 15-50% high (synthetic control, E12).
usage: python tools/hairline.py shapes/pFFF/<id>.json [pages/pNNN.jpeg [window]]
  no page  -> measured on <id>.scan.png (flattened, upsampled: reads a few % low at G = 2.2, E12).
  page     -> measured on the RAW crop pixels, no resampling, paper = a plane through the paper pixels. Give env INK, ASPECT and the
              window exactly as they were given to prep (the builder docstring records them); the tool checks it can rebuild the scan.
env POSE="s,tilt,dx,dy" (default: the spec's fit), CUTS="x0,y0,x1,y1;..." centre lines in spec units (default: every long 4-point paper
poly of the shape), WIN / PL = half-width of the strip / where the ink plateau starts (R, default 0.08 / 0.05), CLEAR (0.06 R) =
distance kept from the cut's own ends, from other cuts and from the outline. Prints W at G = 1 (values as stored) and at G = 2.2
(linear light): the pair is a BRACKET, the photo's tone curve is not known. Only white lines inside solid ink. Writes nothing."""
import cv2, numpy as np, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit as F
N = 512; R0 = 220.0

def cuts_of(spec):
    out = []
    if os.environ.get("CUTS"):
        for c in os.environ["CUTS"].split(";"):
            x0, y0, x1, y1 = map(float, c.split(",")); out.append((np.array([x0, y0]), np.array([x1, y1])))
        return out
    for st in spec["steps"]:
        for it in st["items"] if st["role"] == "shape" else []:
            if it["t"] == "poly" and it.get("fill") == "paper" and len(it["pts"]) == 4:
                p = np.array(it["pts"], float); e1, e2 = np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[2] - p[1])
                if max(e1, e2) < 4 * min(e1, e2): continue
                out.append(((p[0] + p[3]) / 2, (p[1] + p[2]) / 2) if e1 > e2 else ((p[0] + p[1]) / 2, (p[2] + p[3]) / 2))
    return out

def prep_affine(page, crop, ink_thr, aspect, window, scan_png):
    """The affine of measure_radial.py (8x crop -> scan), rebuilt; returns raw grey crop, A, t."""
    x0, y0, x1, y1 = crop; c = cv2.imread(page)[y0:y1, x0:x1]
    g = cv2.cvtColor(cv2.resize(c, None, fx=8, fy=8, interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY).astype(np.float32)
    n = np.clip(g / cv2.GaussianBlur(cv2.dilate(g, np.ones((window,) * 2, np.uint8)), (0, 0), 60), 0, 1.2)
    cnts, _ = cv2.findContours((n < ink_thr).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hull = cv2.convexHull(np.vstack([k for k in cnts if cv2.contourArea(k) > 50])); (cx, cy), (MA, ma), ang = cv2.fitEllipse(hull)
    if aspect:
        ratio, ang = map(float, aspect.split(",")); t = np.deg2rad(ang); Rm = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
        A0 = Rm.T @ np.diag([1.0, 1.0 / ratio]) @ Rm; hp = hull.reshape(-1, 2).astype(np.float64) @ A0.T
        (ex, ey), er = cv2.minEnclosingCircle(hp.astype(np.float32)); cx, cy = np.linalg.inv(A0) @ np.array([ex, ey]); MA = 2 * er; ma = 2 * er * ratio
    t = np.deg2rad(ang); Rm = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]); A = Rm.T @ np.diag([2 * R0 / MA, 2 * R0 / ma]) @ Rm
    tv = np.array([N / 2, N / 2]) - A @ np.array([cx, cy])
    norm = np.clip(cv2.warpAffine(n, np.hstack([A, tv[:, None]]), (N, N), borderValue=1.0) * 255 / 1.05, 0, 255).astype(np.uint8)
    diff = float(np.abs(norm.astype(int) - cv2.imread(scan_png, 0)).mean())
    print(f"prep rebuilt: mean difference from the stored scan {diff:.2f} grey levels" + ("" if diff < 1 else "  <-- NOT the stored scan: wrong INK / ASPECT / window, do not trust"))
    return cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float64), A, tv

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); scan_png = sys.argv[1][:-5] + ".scan.png"; f = spec.get("fit", {})
    pose = [float(v) for v in os.environ["POSE"].split(",")] if os.environ.get("POSE") else [f["scale"], f["tilt"], *f["shift"]]
    s, rot, dx, dy = pose; Rs = R0 * s; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    win, pl, clear = (float(os.environ.get(k, d)) for k, d in (("WIN", 0.08), ("PL", 0.05), ("CLEAR", 0.06)))
    to_scan = lambda P: np.stack([N / 2 + dx + Rs * (P[..., 0] * cr - P[..., 1] * sr), N / 2 + dy + Rs * (P[..., 0] * sr + P[..., 1] * cr)], -1)
    def to_spec(Q): X = (Q[..., 0] - N / 2 - dx) / Rs; Y = (Q[..., 1] - N / 2 - dy) / Rs; return np.stack([X * cr + Y * sr, -X * sr + Y * cr], -1)
    def look(img, P): q = np.round(to_scan(P)).astype(int); okq = (q >= 0).all(-1) & (q < N).all(-1); q = np.clip(q, 0, N - 1); return np.where(okq, img[q[..., 1], q[..., 0]], 0)
    model = F.render(spec, pose) > 127; far_paper = cv2.distanceTransform((~model).astype(np.uint8), cv2.DIST_L2, 5) / Rs
    if len(sys.argv) > 2:
        gray, A, tv = prep_affine(sys.argv[2], spec["crop"], float(os.environ.get("INK", 0.80)), os.environ.get("ASPECT"), int(sys.argv[3]) if len(sys.argv) > 3 else 1, scan_png)
        h, w = gray.shape; yy, xx = np.mgrid[0:h, 0:w]; XY = to_spec(np.stack([8 * (xx + 0.5) - 0.5, 8 * (yy + 0.5) - 0.5], -1).reshape(-1, 2) @ A.T + tv)
        v = gray.ravel(); pap = look(far_paper, XY) >= 0.12; pap &= v > 0.93 * np.median(v[pap]); G_ = np.c_[xx.ravel(), yy.ravel(), np.ones(h * w)]
        v = v / (G_ @ np.linalg.lstsq(G_[pap], v[pap], rcond=None)[0]); vp = 1.0; Rpx = Rs / (8 * math.sqrt(abs(np.linalg.det(A)))); src = "raw crop"
    else:
        v = cv2.imread(scan_png, 0).astype(np.float64).ravel() * 1.05 / 255; yy, xx = np.mgrid[0:N, 0:N]; XY = to_spec(np.stack([xx, yy], -1).reshape(-1, 2).astype(float))
        vp = float(np.median(v[look(far_paper, XY) >= 0.12])); Rpx = Rs; src = "scan.png"
    cuts = cuts_of(spec); ds = 0.005; rows = []
    print(f"{src}: R = {Rpx:.1f} px, 1 px = {1 / Rpx:.4f} R, {len(cuts)} cuts, strip +-{win} R, ink plateau from {pl} R")
    for i, (a, b) in enumerate(cuts):
        ln = np.linalg.norm(b - a); u = (b - a) / ln; n = np.array([-u[1], u[0]]); m = model.astype(np.uint8).copy()
        qa, qb = to_scan(a), to_scan(b); cv2.line(m, tuple(int(round(x)) for x in qa), tuple(int(round(x)) for x in qb), 1, max(1, int(round(1.2 * pl * Rs))))   # own cut painted over
        dist = cv2.distanceTransform(m, cv2.DIST_L2, 5) / Rs; sg = np.arange(0, ln + ds, ds); ok = (sg >= clear) & (sg <= ln - clear)
        for dd in np.linspace(-win, win, 9): ok &= look(dist, a + sg[:, None] * u + dd * n) >= clear
        sc = (XY - a) @ u; d = (XY - a) @ n; sel = (sc >= 0) & (sc <= ln) & (np.abs(d) <= win) & ok[np.clip(np.round(sc / ds).astype(int), 0, len(sg) - 1)]
        if sel.sum() < 30 or (sel & (np.abs(d) >= pl)).sum() < 10: print(f"  cut {i}: no clear stretch (len {ok.sum() * ds:.2f} R), skipped"); continue
        o = []
        for G in (1.0, 2.2):
            L = np.clip(v, 1e-4, None) ** G; Li = np.median(L[sel & (np.abs(d) >= pl)]); e = (L[sel] - Li) / (vp ** G - Li); o.append(float(e.mean() * 2 * win))
            if G == 1.0: core = np.abs(d[sel]) < pl; off = float((e[core] * d[sel][core]).sum() / e[core].sum()); depth = float(max(e[np.round(d[sel] / 0.01) == k].mean() for k in np.unique(np.round(d[sel] / 0.01))))
        rows.append(o); print(f"  cut {i}: clear length {ok.sum() * ds:.2f} R, {int(sel.sum())} px | W {o[0]:.4f} (G=1)  {o[1]:.4f} (G=2.2) | centre {off:+.4f} R off the spec line | depth {depth:.2f}")
    if rows:
        r = np.array(rows); sd = r.std(0, ddof=1) if len(r) > 1 else [float("nan")] * 2
        print(f"W = {r[:, 0].mean():.4f} (G=1, sd over cuts {sd[0]:.4f})  ..  {r[:, 1].mean():.4f} (G=2.2, sd {sd[1]:.4f})  R; in pixels of this image {r[:, 0].mean() * Rpx:.2f} .. {r[:, 1].mean() * Rpx:.2f}")
        print("Word for the note: MEASURED - the width of the printed, photographed gap (ink spread included), not the designer's pen; an upper bound (E12).")
