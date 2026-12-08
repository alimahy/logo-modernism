"""Photo stretch of an n-fold mark (n >= 3), read from the second moments of its own ink (coach, RESEARCH 3, METHOD E11).
A drawn n-fold mark has equal second moments in every direction, so any inequality in the photo IS the stretch. Writes nothing.
usage: python tools/moment_aspect.py pages/pNNN.jpeg x0 y0 x1 y1 [window]   raw crop -> the ASPECT to give prep.py
       python tools/moment_aspect.py shapes/pFFF/<id>.scan.png              normalised scan -> the stretch LEFT in it (check only)
env INK (0.8; 0.5 for solid marks, as in prep)   MODE=binary|grey (binary: uneven ink cannot turn the axis)   RIN (0.75)
Prints JSON: rho = long / short diameter of the stretch; theta = its long axis (deg, x right, y down);
  ASPECT = "rho,theta-90", the convention of measure_radial.py (checked on a synthetic 1.10 stretch: residual 1.0002; theta
           itself gives 1.21). Raw crop only. NEVER pass the residual of a scan back to prep: two stretches do not add up.
  rho_in = the same for ink inside RIN x the mark radius. Scan only (a round cut of a stretched crop is biased toward 1):
           on a ringed mark it is the estimate the hull did not already make round.
  centroid (px of the image given); skew = third moments / size^3: near 0 for n >= 4, so a large value means stray ink, a
           neighbour in the crop or uneven light (n = 3 has a real third moment: p021-03 0.40).
Limits: n >= 3 and a really n-fold drawing only (never the 2-fold tomoe); crop tight - ink counts by r^2.
Noise (METHOD E11): 0.003 on five round marks; under 1.01 on a scan means nothing."""
import cv2, numpy as np, sys, json, os
def weights(dark, ink=0.8, mode='binary'):
    return (dark > 1 - ink).astype(np.float64) if mode == 'binary' else np.clip(dark, 0, 1).astype(np.float64)
def moments(w, rin=None, iters=4):
    """w: 2-D ink weight. Keeps a disc of 1.1 x the 98th-percentile ink radius round the centroid (iterated); rin cuts inside."""
    yy, xx = np.mgrid[0:w.shape[0], 0:w.shape[1]].astype(np.float64); m = w
    for _ in range(iters):
        s = m.sum(); cx, cy = (m * xx).sum() / s, (m * yy).sum() / s; r = np.hypot(xx - cx, yy - cy)
        r98 = np.percentile(r[w > 0.5], 98) if (w > 0.5).any() else r.max(); m = w * (r <= 1.1 * r98)
    if rin: m = w * (r <= rin * r98)
    dx, dy = xx - cx, yy - cy; s = m.sum()
    u20, u02, u11 = (m * dx * dx).sum() / s, (m * dy * dy).sum() / s, (m * dx * dy).sum() / s
    d = np.sqrt((u20 - u02) ** 2 + 4 * u11 ** 2); l1, l2 = (u20 + u02 + d) / 2, (u20 + u02 - d) / 2; sc = (l1 * l2) ** 0.25
    u30, u03, u21, u12 = (m * dx ** 3).sum() / s, (m * dy ** 3).sum() / s, (m * dx * dx * dy).sum() / s, (m * dx * dy * dy).sum() / s
    return dict(rho=float(np.sqrt(l1 / l2)), theta=float(0.5 * np.degrees(np.arctan2(2 * u11, u20 - u02))), cx=float(cx), cy=float(cy),
                r98=float(r98), skew=float(np.sqrt(u30 ** 2 + 3 * u21 ** 2 + 3 * u12 ** 2 + u03 ** 2) / sc ** 3))
def flatten_crop(f, x0, y0, x1, y1, win=1, S=8):          # same crop, 8x upsample and lighting flatten as measure_radial.py
    c = cv2.imread(f)[y0:y1, x0:x1]; g = cv2.cvtColor(cv2.resize(c, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg = cv2.GaussianBlur(cv2.dilate(g, np.ones((win, win), np.uint8)), (0, 0), 60); return 1 - np.clip(g / bg, 0, 1), S
def scan_dark(f): return 1 - np.clip(cv2.imread(f, 0).astype(np.float32) * 1.05 / 255, 0, 1)
if __name__ == '__main__':
    a = sys.argv[1:]; ink = float(os.environ.get('INK', 0.8)); mode = os.environ.get('MODE', 'binary'); raw = len(a) >= 5
    if raw: dark, S = flatten_crop(a[0], *map(int, a[1:5]), int(a[5]) if len(a) > 5 else 1)
    else: dark, S = scan_dark(a[0]), 1
    w = weights(dark, ink, mode); m = moments(w)
    out = dict(input='raw crop' if raw else 'normalised scan (residual, check only)', rho=round(m['rho'], 4), theta=round(m['theta'], 1))
    if raw: out['ASPECT'] = f"{m['rho']:.3f},{(m['theta'] - 90) % 180:.0f}"; out['centroid'] = [round(m['cx'] / S + int(a[1]), 1), round(m['cy'] / S + int(a[2]), 1)]
    else: out['rho_in'] = round(moments(w, rin=float(os.environ.get('RIN', 0.75)))['rho'], 4); out['centroid'] = [round(m['cx'], 1), round(m['cy'], 1)]
    out.update(skew=round(m['skew'], 4), mode=mode, ink=ink); print(json.dumps(out))
