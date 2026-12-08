"""Flat silhouette of a COLOUR, shaded logo (builderD, 2026-12-06, new file; for the p.35 flat studies).
The usual prep.py reads darkness; a shaded colour logo has light, saturated parts and grey cast shadows, so that fails.
Here every pixel is compared with the paper colour (median of the crop border) in Lab:
  mode chroma : silhouette = strongly coloured pixels (cast shadows and grey wordmarks drop out)
  mode any    : silhouette = anything that differs from the paper (needed for black / grey logos; shadows come along)
The largest blobs are kept, the smallest enclosing circle (or, with `fitcircle`, the least-squares circle of the hull) becomes R:
  <out>.scan.png : the photo crop, grey, in the usual 512 px frame (256 centre, 220 px = R) - for the viewer overlay
  <out>.mask.png : the silhouette, black on white, same frame - input for tools/trace.py and tools/verify_fill.py
  <out>.light.png: (any mode) light pixels INSIDE the silhouette, black on white - for knock-outs
No ellipse normalisation: the photo's page distortion stays in (about 1-3 % on this spread).
usage: python tools/builderD_silhouette.py pages/pNNN.jpeg x0 y0 x1 y1 out_prefix chroma|any [thr] [fitcircle] [fill] [keep=N]"""
import cv2, numpy as np, sys, json
f = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); out, mode = sys.argv[6], sys.argv[7]
thr = float(sys.argv[8]) if len(sys.argv) > 8 else 18.0; fitc = "fitcircle" in sys.argv; keep = next((int(a[5:]) for a in sys.argv if a.startswith("keep=")), 99)
S = 8; im = cv2.imread(f); big = cv2.resize(im[y0:y1, x0:x1], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
lab = cv2.cvtColor(big.astype(np.float32) / 255, cv2.COLOR_BGR2Lab); b = 6
edge = np.concatenate([lab[:b].reshape(-1, 3), lab[-b:].reshape(-1, 3), lab[:, :b].reshape(-1, 3), lab[:, -b:].reshape(-1, 3)]); paper = np.median(edge, 0)
dc = np.hypot(lab[..., 1] - paper[1], lab[..., 2] - paper[2]); dl = paper[0] - lab[..., 0]
d = dc if mode == "chroma" else np.sqrt(dc ** 2 + dl ** 2)
m = cv2.GaussianBlur(d, (0, 0), 2) > thr
k, l, st, ce = cv2.connectedComponentsWithStats(m.astype(np.uint8)); order = sorted(range(1, k), key=lambda i: -st[i, 4]); big_a = st[order[0], 4]
m = np.isin(l, [i for i in order[:keep] if st[i, 4] > 0.01 * big_a]).astype(np.uint8)
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
if "fill" in sys.argv: cv2.drawContours(m, cs, -1, 1, -1)          # main silhouette only: close every hole
hull = cv2.convexHull(np.vstack(cs)).reshape(-1, 2).astype(np.float64)
(cx, cy), r = cv2.minEnclosingCircle(hull.astype(np.float32))
if fitc:     # least-squares circle through the hull points (resampled evenly) - for marks whose silhouette IS a disc
    P = np.vstack([np.linspace(hull[i], hull[(i + 1) % len(hull)], 20) for i in range(len(hull))]); A = np.c_[2 * P, np.ones(len(P))]; sol = np.linalg.lstsq(A, (P ** 2).sum(1), rcond=None)[0]
    cx, cy = sol[0], sol[1]; r = float(np.sqrt(sol[2] + cx * cx + cy * cy)); res = np.hypot(P[:, 0] - cx, P[:, 1] - cy) / r - 1
    for _ in range(8):       # the hull of a broken disc lies ON or INSIDE the true circle: refit on the outermost points only
        Q = P[res > -0.012]; A = np.c_[2 * Q, np.ones(len(Q))]; sol = np.linalg.lstsq(A, (Q ** 2).sum(1), rcond=None)[0]
        cx, cy = sol[0], sol[1]; r = float(np.sqrt(sol[2] + cx * cx + cy * cy)); res = np.hypot(P[:, 0] - cx, P[:, 1] - cy) / r - 1
    arc_share = float((res > -0.012).mean()); res = res[res > -0.012]
sc = 220.0 / r; M = np.float32([[sc, 0, 256 - sc * cx], [0, sc, 256 - sc * cy]])
g = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY).astype(np.float32); g = np.clip(g / np.median(np.concatenate([g[:b].ravel(), g[-b:].ravel()])), 0, 1.05)
cv2.imwrite(out + ".scan.png", np.clip(cv2.warpAffine(g, M, (512, 512), borderValue=1.0, flags=cv2.INTER_AREA) * 243, 0, 255).astype(np.uint8))
W = lambda a: 255 - cv2.warpAffine((a * 255).astype(np.uint8), M, (512, 512), borderValue=0, flags=cv2.INTER_AREA)
cv2.imwrite(out + ".mask.png", W(m))
if mode == "any":
    inner = cv2.erode(m, np.ones((9, 9), np.uint8)); Lin = lab[..., 0][inner > 0]; cut = (np.percentile(Lin, 15) + np.percentile(Lin, 90)) / 2
    cv2.imwrite(out + ".light.png", W(((cv2.GaussianBlur(lab[..., 0], (0, 0), 2) > cut) & (inner > 0)).astype(np.uint8)))
print(json.dumps(dict(centre=[round(cx / S + x0, 2), round(cy / S + y0, 2)], r_px=round(r / S, 2), mode=mode, thr=thr,
                      **({"circle_rms_pct": round(float(np.sqrt((res ** 2).mean()) * 100), 2), "circle_max_pct": round(float(np.abs(res).max() * 100), 2), "hull_share_on_circle": round(arc_share, 2)} if fitc else {}))))
