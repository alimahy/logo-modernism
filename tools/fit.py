"""Generic fitter. A builder module exposes PARAMS (dict), FREE (names to optimise), optional STEP (dict of simplex steps)
and build(p) -> spec.  usage: python tools/fit.py tools/builders/<file>.py shapes/pFFF/<id>.scan.png [rounds]
Loss = mean squared difference between the BLURRED render and the scan darkness (so hairlines and thin strokes count).
Pose (scale, tilt, dx, dy) is fitted too. Prints fitted params + POSE string for verify*.py."""
import cv2, numpy as np, json, sys, math, os, importlib.util
from scipy.optimize import minimize
N = 512; R0 = 220.0
def flat(items):
    for it in items:
        if it["t"] == "path" and not it.get("fill"): yield from flat(it["segs"])
        else: yield it
def pts_of(it, T, step=2.0):
    if it["t"] == "circle": return [T((it["c"][0] + it["r"] * math.cos(t), it["c"][1] + it["r"] * math.sin(t))) for t in np.linspace(0, 2 * math.pi, 120)]
    if it["t"] == "arc": return [T((it["c"][0] + it["r"] * math.cos(t), it["c"][1] + it["r"] * math.sin(t))) for t in np.radians(np.linspace(it["a0"], it["a1"], max(6, int(abs(it["a1"] - it["a0"]) / step))))]
    if it["t"] == "line": return [T(it["a"]), T(it["b"])]
    if it["t"] == "poly": return [T(p) for p in it["pts"]]
    if it["t"] == "path":
        out = []
        for g in it["segs"]: out += pts_of(g, T, step)
        return out
    return []
def render(spec, pose, aa=True):
    s, rot, dx, dy = pose; R = R0 * s; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    T = lambda p: (N / 2 + dx + R * (p[0] * cr - p[1] * sr), N / 2 + dy + R * (p[0] * sr + p[1] * cr))
    im = np.zeros((N, N), np.uint8); w = max(1, int(round(spec["style"]["stroke"] * R)))
    for st in spec["steps"]:
        if st["role"] != "shape": continue
        for it in st["items"]:
            if it.get("fill"):
                P = pts_of(it, T)
                if P: cv2.fillPoly(im, [np.round(np.array(P) * 16).astype(np.int32)], 255 if it["fill"] == "ink" else 0, cv2.LINE_AA, 4)
            else:
                for g in flat([it]):
                    P = pts_of(g, T)
                    if P: cv2.polylines(im, [np.round(np.array(P) * 16).astype(np.int32)], g["t"] == "circle", 255, w, cv2.LINE_AA, 4)
    return im
def darkness(norm):
    nf = norm.astype(np.float32); lo = np.percentile(nf, 3); hi = np.median(nf[nf > (lo + nf.max()) / 2]); return np.clip((hi - nf) / max(1, hi - lo), 0, 1)
if __name__ == "__main__":
    spec_ = importlib.util.spec_from_file_location("b", sys.argv[1]); os.environ["NOSAVE"] = "1"; B = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(B)
    dark = darkness(cv2.imread(sys.argv[2], 0)); rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    SIG = float(os.environ.get("SIG", 4)); free = list(B.FREE); stepd = getattr(B, "STEP", {})
    pose0 = [float(v) for v in os.environ.get("POSE", "0.985,-1,0,0").split(",")]
    x0 = [B.PARAMS[k] for k in free] + pose0
    steps = [stepd.get(k, 3.0 if any(t in k for t in ("ang", "beta", "gamma", "alpha", "deg")) else max(0.02, 0.06 * abs(B.PARAMS[k]))) for k in free] + [0.012, 1.0, 2.0, 2.0]
    gain = float(os.environ.get("GAIN", 0))   # 0 = solve amplitude per evaluation (thin strokes never reach full black in a blurred photo)
    def loss(x):
        p = dict(B.PARAMS); p.update(zip(free, x[:len(free)]))
        try: m = cv2.GaussianBlur(render(B.build(p), x[len(free):]).astype(np.float32) / 255, (0, 0), SIG)
        except Exception: return 9.0
        a = gain or float((m * dark).sum() / max(1e-6, (m * m).sum()))
        return float(((a * m - dark) ** 2).mean())
    best = None
    for r in range(rounds):
        sim = np.array([x0] + [[x0[j] + (steps[j] if j == i else 0) for j in range(len(x0))] for i in range(len(x0))])
        res = minimize(loss, x0, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-7, maxiter=3000, initial_simplex=sim)); x0 = list(res.x); steps = [s * 0.5 for s in steps]
        if best is None or res.fun < best.fun: best = res
    k = len(free); print(json.dumps(dict(loss=round(float(best.fun), 5), params={n: round(float(v), 4) for n, v in zip(free, best.x[:k])})))
    print("POSE=" + ",".join(f"{v:.3f}" for v in best.x[k:]))
