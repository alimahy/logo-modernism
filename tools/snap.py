"""Tidy-ratio test: can a fitted number be replaced by a simple one without the fit noticing?   Writes nothing in the project.
usage: python tools/snap.py tools/builders/<file>.py shapes/pFFF/<id>.scan.png line|fill [param ...]     (default params: FREE, else all numeric PARAMS)
  env POSE="s,tilt,dx,dy" start pose (take it from fit.py), NOISE=<noise_floor from symmetrise.py> (optional), REFIT=1 also refits the
  other FREE params for each candidate (slower, fairer), WIN=0.05 relative search window.
The builder must follow the fit.py contract (PARAMS, build(p), ends with finish()); it is imported with NOSAVE=1.
For each param: candidates within the window from the tradition's set (1/2 1/3 1/4 1/8 1/10, tenths, p/q with q<=8,
sqrt2-1, 1/sqrt3, sqrt2/2, sqrt3/2, 2-sqrt3) and from RELATIONS to the other params (a=b, a=2b, a=3b, a=b/2, a=1-b, a=b/sqrt3 ...).
Prints baseline, then per candidate: loss, dloss (vs baseline, same blurred loss as fit.py, pose re-fitted), and the verifier
numbers of that candidate (spec dumped to a temp folder, tools/verify*.py run with the fitted POSE).
verdict 'tidy' = dloss <= NOISE/2 (if given, else <= 2% of baseline) AND verifier not worse than baseline by more than
0.003 IoU / 0.03 %R edge or chamfer: adopt it and say so in the step note.
verdict 'borderline' = same, but dloss between NOISE/2 and NOISE: the numbers cannot decide - look at the 12x raw zoom of the
feature this number controls (a hairline, a gap) and decide by eye; say in the note that you did."""
import os, sys, json, math, subprocess, tempfile, importlib.util
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
os.environ["NOSAVE"] = "1"
import cv2, numpy as np
from scipy.optimize import minimize
import fit as F
def load(path):
    src = open(path, encoding="utf-8").read()
    if "finish(" not in src: sys.exit("builder does not end with finish(): importing it would overwrite its spec. Not run.")
    sp = importlib.util.spec_from_file_location("b", path); B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B); return B
CONST = {"1/2": .5, "1/3": 1 / 3, "2/3": 2 / 3, "1/4": .25, "3/4": .75, "1/8": .125, "1/10": .1, "sqrt2-1": math.sqrt(2) - 1, "1/sqrt3": 1 / math.sqrt(3), "sqrt2/2": math.sqrt(.5),
         "sqrt3/2": math.sqrt(.75), "2-sqrt3": 2 - math.sqrt(3), "1": 1.0}
CONST.update({f"{p}/{q}": p / q for q in (5, 6, 7, 8) for p in range(1, q) if math.gcd(p, q) == 1}); CONST.update({f"{k}/10": k / 10 for k in (3, 7, 9)})
REL = {"= {o}": lambda v: v, "= 2*{o}": lambda v: 2 * v, "= 3*{o}": lambda v: 3 * v, "= {o}/2": lambda v: v / 2, "= {o}/3": lambda v: v / 3, "= 1-{o}": lambda v: 1 - v,
       "= {o}/sqrt3": lambda v: v / math.sqrt(3), "= {o}*sqrt2": lambda v: v * math.sqrt(2), "= {o}/sqrt2": lambda v: v / math.sqrt(2), "= (1-{o})/2": lambda v: (1 - v) / 2}
if __name__ == "__main__":
    bpath, scan, kind = sys.argv[1:4]; B = load(bpath); names = sys.argv[4:] or list(getattr(B, "FREE", [])) or [k for k, v in B.PARAMS.items() if isinstance(v, (int, float))]
    dark = F.darkness(cv2.imread(scan, 0)); SIG = float(os.environ.get("SIG", 4)); WIN = float(os.environ.get("WIN", 0.05)); free_all = list(getattr(B, "FREE", []) or names)
    pose0 = [float(v) for v in os.environ.get("POSE", "0.985,-1,0,0").split(",")]; noise = float(os.environ["NOISE"]) if os.environ.get("NOISE") else None
    def loss_of(p, pose):
        try: m = cv2.GaussianBlur(F.render(B.build(p), pose).astype(np.float32) / 255, (0, 0), SIG)
        except Exception: return 9.0
        a = float((m * dark).sum() / max(1e-6, (m * m).sum())); return float(((a * m - dark) ** 2).mean())
    def best(p, others):
        """re-fit pose (and `others` when REFIT) with p's remaining values fixed"""
        x0 = [p[k] for k in others] + list(pose0); st = [max(0.01, 0.04 * abs(p[k])) for k in others] + [0.012, 1.0, 2.0, 2.0]; res = None
        def f(x): q = dict(p); q.update(zip(others, x[:len(others)])); return loss_of(q, x[len(others):])
        for _ in range(3):
            sim = np.array([x0] + [[x0[j] + (st[j] if j == i else 0) for j in range(len(x0))] for i in range(len(x0))])
            r = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-8, maxiter=2500, initial_simplex=sim)); x0 = list(r.x); st = [s * 0.5 for s in st]
            if res is None or r.fun < res.fun: res = r
        q = dict(p); q.update(zip(others, res.x[:len(others)])); return float(res.fun), q, list(res.x[len(others):])
    tmp = tempfile.mkdtemp(prefix="snap_")
    def verify(p, pose):
        out = os.path.join(tmp, "c.json"); json.dump(B.build(p), open(out, "w", encoding="utf-8")); env = dict(os.environ); env["POSE"] = ",".join(f"{v:.3f}" for v in pose)
        r = subprocess.run([sys.executable, os.path.join(here, "verify.py" if kind == "line" else "verify_fill.py"), out, scan], capture_output=True, text=True, env=env)
        m = json.loads(r.stdout.strip().splitlines()[-1]); return {k: m[k] for k in ("iou", "edge_pct", "chamfer", "extra", "missed") if k in m}
    def worse(v, v0): return (v0.get("iou", 0) - v.get("iou", 0) > 0.003) or any(v.get(k, 0) - v0.get(k, 0) > 0.03 for k in ("edge_pct", "chamfer"))
    refit = bool(os.environ.get("REFIT"))
    L0, p0, pose_b = best(dict(B.PARAMS), [k for k in free_all if refit]); v0 = verify(p0, pose_b)
    print(json.dumps(dict(baseline=dict(loss=round(L0, 6), verify=v0, pose=[round(v, 3) for v in pose_b], noise=noise, refit=refit))))
    for k in names:
        v = B.PARAMS[k]; win = max(WIN * abs(v), 0.004); cands = {n: c for n, c in CONST.items() if abs(c - v) <= win}
        for o, ov in B.PARAMS.items():
            if o != k and isinstance(ov, (int, float)): cands.update({n.format(o=o): fn(ov) for n, fn in REL.items() if abs(fn(ov) - v) <= win})
        if not cands: print(json.dumps(dict(param=k, value=v, candidates="none within window")))
        for n, c in sorted(cands.items(), key=lambda kv: abs(kv[1] - v)):
            p = dict(B.PARAMS); p[k] = c; L, q, pose = best(p, [x for x in free_all if refit and x != k and not n.startswith("=")]); vv = verify(q, pose); dl = L - L0
            lim = noise if noise is not None else 0.02 * L0; okv = not worse(vv, v0)
            verdict = "keep fitted" if (dl > lim or not okv) else ("borderline" if noise is not None and dl > 0.5 * noise else "tidy")
            print(json.dumps(dict(param=k, value=v, candidate=n, tidy_value=round(c, 5), loss=round(L, 6), dloss=round(dl, 6), dloss_pct=round(100 * dl / L0, 1), verify=vv, verdict=verdict)), flush=True)
