"""builderC, 2026-12-06 (new tool, only for the p031 hexagon-dot family; nothing else uses it).
Writes shapes/p031/p031-NN.scan.png for the 13 dot figures of pages/p015.jpeg and prints the measured dot size.
Input: <scratch>/lattice.json from the dot detection (per figure: page-pixel centre + 2x2 lattice matrix fitted to the dot centres).
Normalisation here is NOT prep.py's hull ellipse: the fitted lattice itself is mapped affinely onto the ideal triangular lattice
(guide circle R = 220 px at 512 px, like every other scan). Grey = min(R,G,B) after lighting flatten, so red dots read as ink.
usage: python tools/builderC_hexdots_scan.py <scratch dir>"""
import cv2, numpy as np, json, sys, math, os
S = sys.argv[1]; L = json.load(open(S + "/lattice.json")); page = cv2.imread("pages/p015.jpeg").astype(np.float32)
bg = cv2.GaussianBlur(cv2.dilate(page, np.ones((15, 15), np.uint8)), (0, 0), 8); flat = np.clip(page / bg, 0, 1).min(axis=2)
os.makedirs("shapes/p031", exist_ok=True); info = {}
for k in map(str, range(1, 14)):
    f = L[k]; M = np.array(f["M"]); c = np.array(f["center"]) + (0.5 / 6 - 0.5);   # detection ran on a 6x resize: pixel-centre offset
    th = 0 if f["flat"] else 30; n = 8 if k == "1" else 4
    B = np.array([[math.cos(math.radians(th)), math.cos(math.radians(th + 60))], [math.sin(math.radians(th)), math.sin(math.radians(th + 60))]]) / n   # unit coords per lattice step
    A = M @ np.linalg.inv(B) / 220.0                    # scan px offset -> page px offset
    W = np.c_[A, c - A @ np.array([256.0, 256.0])]
    img = cv2.warpAffine(flat, W, (512, 512), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderValue=1.0)
    cv2.imwrite(f"shapes/p031/p031-{int(k):02d}.scan.png", np.clip(img * 243, 0, 255).astype(np.uint8))
    P = np.array([c + M @ np.array([i, j]) for i, j, r in f["dots"]]); red = np.array([r for i, j, r in f["dots"]])
    area = abs(np.linalg.det(M)); mass = []
    for (x, y) in P:                                    # ink mass in a pitch-sized window = dot area x ink darkness (blur conserves it)
        xi, yi = int(round(x)), int(round(y)); w = flat[yi - 3:yi + 4, xi - 3:xi + 4]; mass.append(float((1 - w).sum()))
    mass = np.array(mass); pitch = math.sqrt(area / 0.866)
    info[k] = dict(crop=[int(P[:, 0].min() - 6), int(P[:, 1].min() - 6), int(P[:, 0].max() + 6), int(P[:, 1].max() + 6)], pitch_px=round(pitch, 2),
                   r_black=round(float(np.sqrt(np.median(mass[red == 0]) / 0.9 / math.pi) / pitch), 3), r_red=round(float(np.sqrt(np.median(mass[red == 1]) / 0.9 / math.pi) / pitch), 3),
                   res_mean_px=round(f["res_mean"], 2), res_max_px=round(f["res_max"], 2))
    print(k, info[k])
json.dump(info, open(S + "/scaninfo.json", "w"))
