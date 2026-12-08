"""Score a FILLED spec against the normalised crop. usage: python tools/verify_fill.py spec.json norm.png [overlay.png]
Fits scale/tilt/shift for best IoU. Reports IoU and edge = mean distance between the two outlines (% of R)."""
import cv2, numpy as np, json, sys, math
spec = json.load(open(sys.argv[1], encoding="utf-8")); norm = cv2.imread(sys.argv[2], 0); out = sys.argv[3] if len(sys.argv) > 3 else None
N = norm.shape[0]; R0 = 220.0; src = (norm < 0.62 * 243).astype(np.uint8)
def render(scale, rot, dx=0, dy=0):
    im = np.zeros((N, N), np.uint8); R = R0 * scale; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda p: (N / 2 + dx + R * (p[0] * cr - p[1] * sr), N / 2 + dy + R * (p[0] * sr + p[1] * cr))
    for s in spec["steps"]:
        if s["role"] != "shape": continue
        for it in s["items"]:
            v = 1 if it.get("fill") == "ink" else 0
            if it["t"] == "circle":
                ts = np.linspace(0, 2 * math.pi, 180); pts = [T((it["c"][0] + it["r"] * math.cos(t), it["c"][1] + it["r"] * math.sin(t))) for t in ts]
            elif it["t"] == "poly": pts = [T(p) for p in it["pts"]]
            elif it["t"] == "path":     # closed chain of arcs/lines; an arc runs a0 -> a1 (a1 < a0 when ccw)
                pts = []
                for g in it["segs"]:
                    if g["t"] == "line": pts += [T(g["a"]), T(g["b"])]
                    else: pts += [T((g["c"][0] + g["r"] * math.cos(t), g["c"][1] + g["r"] * math.sin(t))) for t in np.radians(np.linspace(g["a0"], g["a1"], max(6, int(abs(g["a1"] - g["a0"]) / 2))))]
            else: continue
            cv2.fillPoly(im, [np.round(np.array(pts) * 16).astype(np.int32)], v, cv2.LINE_8, 4)
    return im
iou = lambda m: float((m & src).sum() / max(1, (m | src).sum()))
import os
if os.environ.get("POSE"): s, r, dx, dy = map(float, os.environ["POSE"].split(","))
else:
    _, s, r = max(((iou(render(s, r)), s, r) for s in np.arange(0.96, 1.021, 0.005) for r in np.arange(-3, 3.1, 0.5)))
    _, dx, dy = max(((iou(render(s, r, dx, dy)), dx, dy) for dx in range(-3, 4) for dy in range(-3, 4)))
m = render(s, r, dx, dy); edge = lambda x: cv2.morphologyEx(x, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
em, es = edge(m), edge(src); d = (cv2.distanceTransform(1 - es, cv2.DIST_L2, 5)[em > 0].mean() + cv2.distanceTransform(1 - em, cv2.DIST_L2, 5)[es > 0].mean()) / 2
print(json.dumps(dict(iou=round(iou(m), 4), edge_pct=round(float(d / R0 * 100), 3), scale=round(float(s), 3), tilt=round(float(r), 2), shift=[round(float(dx), 1), round(float(dy), 1)])))
if out:
    g = cv2.cvtColor(norm, cv2.COLOR_GRAY2BGR); ov = g.copy()
    ov[(m > 0) & (src == 0)] = (60, 60, 230); ov[(m == 0) & (src > 0)] = (230, 140, 40)     # red = drawn but not in scan, blue = in scan but not drawn
    cv2.imwrite(out, np.hstack([g, ov, cv2.cvtColor(255 - m * 255, cv2.COLOR_GRAY2BGR)]))
