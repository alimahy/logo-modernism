"""verify.py with one fix (fixer, 2026-12-05): the drawn mask is rasterised at 255 and thresholded, so every arc is really in the mask.
verify.py draws colour 1 anti-aliased; most pixels of a 1-px line round to 0, so `missed` and `chamfer` are inflated and depend on the
pose by chance. Same metrics, same arguments, POSE honoured. Scale search widened to 0.93-1.0.
usage: python tools/verify2.py spec.json norm.png [out_overlay.png]
Fits scale/tilt/shift (photo tilt, stroke-centre offset), then reports
  chamfer : mean distance (in % of R) from drawn centre-lines to scan ink and from scan ink-skeleton to drawn lines
  extra   : share of drawn line that has NO scan ink under it (invented geometry, e.g. a ring that isn't there)
  missed  : share of scan ink with no drawn line near it."""
import cv2, numpy as np, json, sys, math
spec = json.load(open(sys.argv[1], encoding="utf-8")); norm = cv2.imread(sys.argv[2], 0); out = sys.argv[3] if len(sys.argv) > 3 else None
N = norm.shape[0]; R0 = 220.0
dark = 1 - norm.astype(np.float32) / 243
src = (dark > 0.22).astype(np.uint8)
dt_src = cv2.distanceTransform(1 - src, cv2.DIST_L2, 5)
# ridge of the ink = pixels that are local darkness maxima -> approximates the stroke centre-line
bl = cv2.GaussianBlur(dark, (0, 0), 1.5); ridge = ((bl >= cv2.dilate(bl, np.ones((3, 3))) - 1e-4) | (cv2.erode(src, np.ones((3,3)))>0)) & (src > 0)
ridge = cv2.erode(src, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
def flat(items):
    for it in items:
        if it["t"] == "path": yield from flat(it["segs"])
        else: yield it
def render(scale, rot, dx=0, dy=0, w=1, anchor=False):
    im = np.zeros((N, N), np.uint8); R = R0 * scale; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda p: (N / 2 + dx + R * (p[0] * cr - p[1] * sr), N / 2 + dy + R * (p[0] * sr + p[1] * cr))
    for s in spec["steps"]:
        if s["role"] != "shape" or (anchor and s.get("secondary")): continue
        for it in flat(s["items"]):
            if it["t"] == "circle": a0, a1 = 0, 360
            if it["t"] in ("circle", "arc"):
                if it["t"] == "arc": a0, a1 = it["a0"], it["a1"]
                ts = np.radians(np.linspace(a0, a1, max(8, int(abs(a1 - a0) / 2))))
                pts = np.array([T((it["c"][0] + it["r"] * math.cos(t), it["c"][1] + it["r"] * math.sin(t))) for t in ts])
            elif it["t"] == "line": pts = np.array([T(it["a"]), T(it["b"])])
            else: continue
            cv2.polylines(im, [np.round(pts * 16).astype(np.int32)], False, 255, w, cv2.LINE_AA, 4)
    return (im > 100).astype(np.uint8)   # verify.py drew colour 1 with LINE_AA: partly covered pixels rounded to 0 and whole arcs vanished
def metrics(m):
    dt_m = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
    d1 = dt_src[m > 0]; d2 = dt_m[ridge > 0]
    return dict(chamfer=round(float((d1.mean() + d2.mean()) / 2 / R0 * 100), 3), extra=round(float((d1 > 3).mean()), 3), missed=round(float((d2 > 5).mean()), 3))
import os
ch = lambda *a: metrics(render(*a))["chamfer"]
if os.environ.get("POSE"): s, r, dx, dy = map(float, os.environ["POSE"].split(",")); sh = (0, dx, dy)
else:
    _, s, r = min(((ch(s, r), s, r) for s in np.arange(0.93, 1.0, 0.005) for r in np.arange(-2, 1.1, 0.5)))
    sh = min(((ch(s, r, dx, dy), dx, dy) for dx in range(-2, 3) for dy in range(-2, 3)))
res = metrics(render(s, r, sh[1], sh[2])); res.update(scale=round(float(s), 3), tilt=round(float(r), 2), shift=[round(float(sh[1]), 1), round(float(sh[2]), 1)])
print(json.dumps(res))
if out:
    w = max(1, int(round(spec["style"]["stroke"] * R0 * s)))
    m = render(s, r, sh[1], sh[2], w); ov = cv2.cvtColor(norm, cv2.COLOR_GRAY2BGR); ov[m > 0] = (0.3 * ov[m > 0] + 0.7 * np.array([40, 40, 230])).astype(np.uint8)
    clean = 255 - m * 255
    Z = lambda x: cv2.resize(x, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)[0:512, 256:768]   # zoom on the top edge
    row1 = np.hstack([cv2.cvtColor(norm, cv2.COLOR_GRAY2BGR), ov, cv2.cvtColor(clean, cv2.COLOR_GRAY2BGR)])
    row2 = np.hstack([Z(cv2.cvtColor(norm, cv2.COLOR_GRAY2BGR)), Z(ov), Z(cv2.cvtColor(clean, cv2.COLOR_GRAY2BGR))])
    cv2.imwrite(out, np.vstack([row1, row2]))
