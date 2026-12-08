"""fit.py with an unbiased renderer (builder, 2026-12-06, new file; fit.py untouched).
Why: fit.py fills with cv2.fillPoly(..., LINE_AA), which paints about 0.65 px beyond every filled edge (measured on p025-02:
a bar nominally 10.0 px wide rendered 11.3 px). On 40-80 px mon that is under the photo blur; on a 216 px mark it made every
solid come out 0.006 R too thin. Here the shape is filled at 4x (LINE_8) and area-averaged down, so an edge lands within 0.12 px.
Same contract, loss, env (POSE, SIG, GAIN) and output as fit.py. For marks with hairlines next to solids use SIG=1.5: the default
SIG=4 compares a blurred model with the unblurred scan and trades hairline width against amplitude.
usage: python tools/fit_ss.py tools/builders/<file>.py shapes/pFFF/<id>.scan.png [rounds]
tools/interval_ss.py runs tools/interval.py with this renderer."""
import cv2, numpy as np, json, sys, math, os, importlib.util
from scipy.optimize import minimize
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import fit as _F
N = 512; R0 = 220.0; K = 4
flat, pts_of, darkness = _F.flat, _F.pts_of, _F.darkness
def render(spec, pose, aa=True):
    s, rot, dx, dy = pose; R = R0 * s * K; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot)); o = (K - 1) / 2.0     # pixel centres: x_big = K x + (K-1)/2
    T = lambda p: (K * (N / 2 + dx) + o + R * (p[0] * cr - p[1] * sr), K * (N / 2 + dy) + o + R * (p[0] * sr + p[1] * cr))
    im = np.zeros((N * K, N * K), np.uint8); w = max(1, int(round(spec["style"]["stroke"] * R)))
    for st in spec["steps"]:
        if st["role"] != "shape": continue
        for it in st["items"]:
            if it.get("fill"):
                P = pts_of(it, T, 1.0)
                if P: cv2.fillPoly(im, [np.round(np.array(P) * 16).astype(np.int32)], 255 if it["fill"] == "ink" else 0, cv2.LINE_8, 4)
            else:
                for g in flat([it]):
                    P = pts_of(g, T, 1.0)
                    if P: cv2.polylines(im, [np.round(np.array(P) * 16).astype(np.int32)], g["t"] == "circle", 255, w, cv2.LINE_8, 4)
    return cv2.resize(im, (N, N), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    spec_ = importlib.util.spec_from_file_location("b", sys.argv[1]); os.environ["NOSAVE"] = "1"; B = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(B)
    dark = darkness(cv2.imread(sys.argv[2], 0)); rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    SIG = float(os.environ.get("SIG", 4)); free = list(B.FREE); stepd = getattr(B, "STEP", {})
    pose0 = [float(v) for v in os.environ.get("POSE", "0.985,-1,0,0").split(",")]
    x0 = [B.PARAMS[k] for k in free] + pose0
    steps = [stepd.get(k, 3.0 if any(t in k for t in ("ang", "beta", "gamma", "alpha", "deg")) else max(0.02, 0.06 * abs(B.PARAMS[k]))) for k in free] + [0.012, 1.0, 2.0, 2.0]
    gain = float(os.environ.get("GAIN", 0))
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
