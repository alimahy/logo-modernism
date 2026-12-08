"""Free-form marks: turn a normalised scan into closed outline items (no construction claimed).
usage: python tools/trace.py shapes/pFFF/<id>.scan.png [eps_px=1.2] [min_area_px=30] [thr=128]  -> prints JSON list of items
Each outer ink contour becomes {"t":"poly","pts":[...],"fill":"ink"}; each hole in it {"t":"poly",...,"fill":"paper"}, painted
in that order (islands inside holes follow as ink again). Coordinates are unit coords: (px-256)/220, y down.
Use for hand-drawn / pictorial marks or parts of marks; label the step honestly ("traced from the scan"). Where a part IS
geometric (a ring, a bar, a disc) replace its traced poly with the real circle / line construction."""
import sys, json, cv2
f = sys.argv[1]; eps = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2; amin = float(sys.argv[3]) if len(sys.argv) > 3 else 30
thr = int(sys.argv[4]) if len(sys.argv) > 4 else 128
g = cv2.imread(f, 0); g = cv2.GaussianBlur(g, (0, 0), 1.0); ink = (g < thr).astype("uint8") * 255
cs, h = cv2.findContours(ink, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
def depth(i):
    d = 0
    while h[0][i][3] != -1: i = h[0][i][3]; d += 1
    return d
out = []
for i in sorted(range(len(cs)), key=lambda i: (depth(i), -cv2.contourArea(cs[i]))):
    if cv2.contourArea(cs[i]) < amin: continue
    p = cv2.approxPolyDP(cs[i], eps, True).reshape(-1, 2)
    if len(p) < 3: continue
    out.append({"t": "poly", "pts": [[round((x - 256) / 220, 4), round((y - 256) / 220, 4)] for x, y in p.tolist()], "fill": "ink" if depth(i) % 2 == 0 else "paper"})
print(json.dumps(out))
