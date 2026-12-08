"""Rectify a RECTANGULAR mark photographed on a curved page (builderD, 2026-12-06, new file; for the p.32 H family).
prep.py fits an ellipse to the hull, which is wrong for a rectangle. Here the four outer corners of the ink are found
(extreme hull points along the two diagonals of the bounding box) and the quadrilateral is warped onto a rectangle of
wu x hu units in the usual 512 px scan (centre 256, 220 px = 1 R).  The outer size is therefore GIVEN, not verified:
only what lies inside the frame (weights, gaps, stubs) can be checked on the result.
usage: python tools/builderD_rectify.py pages/pNNN.jpeg x0 y0 x1 y1 wu hu out.scan.png [mod]   (wu, hu = full width/height in R)
With mod (module in R, H family only) the mark is warped as TWO quadrilaterals that meet on the middle of the centre stubs
(top and bottom): this takes out the bend of the page across the widest marks. The centre is then GIVEN too.
prints JSON: corners (page px), side lengths (page px)."""
import cv2, numpy as np, sys, json
f = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); wu, hu = float(sys.argv[6]), float(sys.argv[7]); out = sys.argv[8]
S = 8; im = cv2.imread(f); c = im[y0:y1, x0:x1]
g = cv2.cvtColor(cv2.resize(c, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY).astype(np.float32)
bg = cv2.GaussianBlur(cv2.dilate(g, np.ones((121, 121), np.uint8)), (0, 0), 40); n = np.clip(g / bg, 0, 1.2)
lo = float(np.percentile(n, 1)); hi = float(np.median(n)); n = np.clip((n - lo) / (hi - lo), 0, 1.2)            # stretch: darkest ink -> 0, paper -> 1
ink = (n < 0.5).astype(np.uint8)
k, l, st, ce = cv2.connectedComponentsWithStats(ink)
keep = np.isin(l, [i for i in range(1, k) if st[i, 4] > 40]).astype(np.uint8)
ys, xs = np.nonzero(keep); P = np.stack([xs, ys], 1).astype(np.float32)
bw, bh = xs.max() - xs.min(), ys.max() - ys.min(); u = P[:, 0] / bw; v = P[:, 1] / bh
q = np.float32([P[np.argmin(u + v)], P[np.argmax(u - v)], P[np.argmax(u + v)], P[np.argmin(u - v)]])      # tl, tr, br, bl (half-level edge)
R = 220.0; w, h = wu * R / 2, hu * R / 2
D = np.float32([[256 - w, 256 - h], [256 + w, 256 - h], [256 + w, 256 + h], [256 - w, 256 + h]])
if len(sys.argv) > 9:
    upx = bw / (wu / float(sys.argv[9])); mids = []
    for a, b, top in ((q[0], q[1], True), (q[3], q[2], False)):
        m = (a + b) / 2
        for _ in range(3):
            sel = (np.abs(P[:, 0] - m[0]) < 0.42 * upx) & (np.abs(P[:, 1] - m[1]) < 0.7 * upx); m = np.array([P[sel, 0].mean(), m[1]])
        sel = (np.abs(P[:, 0] - m[0]) < 0.3 * upx) & (np.abs(P[:, 1] - m[1]) < 0.7 * upx)
        mids.append(np.float32([m[0], P[sel, 1].min() if top else P[sel, 1].max()]))
    tm, bm = mids; norm = np.ones((512, 512), np.float32)
    ML = cv2.getPerspectiveTransform(np.float32([q[0], tm, bm, q[3]]), np.float32([D[0], [256, 256 - h], [256, 256 + h], D[3]]))
    MR = cv2.getPerspectiveTransform(np.float32([tm, q[1], q[2], bm]), np.float32([[256, 256 - h], D[1], D[2], [256, 256 + h]]))
    nl = cv2.warpPerspective(n, ML, (512, 512), borderValue=1.0, flags=cv2.INTER_AREA); nr = cv2.warpPerspective(n, MR, (512, 512), borderValue=1.0, flags=cv2.INTER_AREA)
    norm = np.hstack([nl[:, :256], nr[:, 256:]])
else:
    M = cv2.getPerspectiveTransform(q, D); norm = cv2.warpPerspective(n, M, (512, 512), borderValue=1.0, flags=cv2.INTER_AREA)
cv2.imwrite(out, np.clip(norm * 255 / 1.05, 0, 255).astype(np.uint8))
d = lambda a, b: float(np.hypot(*(q[a] - q[b]))) / S
print(json.dumps(dict(corners=[[round(float(p[0]) / S + x0, 2), round(float(p[1]) / S + y0, 2)] for p in q],
                      top=round(d(0, 1), 2), bottom=round(d(3, 2), 2), left=round(d(0, 3), 2), right=round(d(1, 2), 2))))
