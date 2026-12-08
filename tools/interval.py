"""Indifference interval of a fitted number: how far can it move before the fit notices?   Writes nothing in the project.
usage: python tools/interval.py tools/builders/<file>.py shapes/pFFF/<id>.scan.png line|fill [param ...]   (default params: FREE)
  env NOISE=<noise_floor from symmetrise.py> (required), POSE="s,tilt,dx,dy" (from fit.py), STEP=0.0025, SPAN=0.05 (scan this far
  either side, in R), SIG=4, PROFILE=1 prints every scanned point.
The builder must follow the fit.py contract (PARAMS, FREE as a real assignment, build(p), ends with finish()); imported with NOSAVE=1.
Numbers that the construction ties together must be tied in build() BEFORE this is run (scan k with t = 3k inside build, not k alone).
For each number: fix it at v, RE-FIT every other FREE number and the pose (warm-started from the neighbouring point), step outward
from the best fit. dloss is measured from the lowest point of the profile, with fit.py's blurred loss.
  strict  interval = where dloss <= NOISE/2,  lenient = where dloss <= NOISE;   h = half the strict width.
  chance = share of [0.05, 1] lying within +-h of ANY candidate of that tier = how often an arbitrary number would "hit" by luck.
  tiers (RESEARCH 2): T0 the same compass opening as another number of this builder (a = b) - T1 {1/2 1/3 2/3 1/4 3/4 1} -
         T2 the rest of snap.py's constants and its arithmetic relations (2b, 3b, 1 - b, b/sqrt3 ...). Tangencies and "passes
         through a point already drawn" are T0 too, but only build() can express them: tie them there, then scan what is left.
Word to use in the step note, per candidate (strict = inside the strict interval AND verifier not worse; lenient likewise):
  strict, and T0 or (T1 with chance(T1) <= 0.05)     -> "rule"
  strict otherwise, or lenient only                  -> "drawn as X; the scan cannot tell X from <fitted>"
  no candidate passes                                -> "measured from the scan: <fitted> R" (a measured opening)
'jagged' (the profile falls again by more than NOISE/8 after rising) or 'open_end' (an end of the interval lies beyond SPAN, typical when
two free numbers can stand in for each other): the interval is not measurable - no word is given; tie the number or use the zoom."""
import os, sys, json, math, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
os.environ["NOSAVE"] = "1"
import cv2, numpy as np
from scipy.optimize import minimize
import fit as F, snap as S
T1 = {k: S.CONST[k] for k in ("1/2", "1/3", "2/3", "1/4", "3/4", "1")}
T0 = ("= {o}",)
def coverage(vals, h, lo=0.05, hi=1.0):
    iv = sorted((max(lo, v - h), min(hi, v + h)) for v in vals if v + h > lo and v - h < hi); tot, end = 0.0, lo
    for a, b in iv:
        if b > end: tot += b - max(a, end); end = b
    return tot / (hi - lo)
def crossing(pts, lim):
    """pts: (value, dloss) walking outward from the minimum; linear interpolation of the first crossing of lim; None = not reached"""
    for (v0, d0), (v1, d1) in zip(pts, pts[1:]):
        if d1 > lim: return v0 + (v1 - v0) * (lim - d0) / max(1e-12, d1 - d0)
    return None
if __name__ == "__main__":
    if not os.environ.get("NOISE"): sys.exit("NOISE=<noise_floor from tools/symmetrise.py> is required")
    bpath, scan, kind = sys.argv[1:4]; B = S.load(bpath)
    if not getattr(B, "FREE", None) and not sys.argv[4:]: sys.exit("builder has no FREE list (is it inside a comment?) - name the params")
    free_all = list(getattr(B, "FREE", None) or sys.argv[4:]); names = sys.argv[4:] or free_all
    dark = F.darkness(cv2.imread(scan, 0)); SIG = float(os.environ.get("SIG", 4)); noise = float(os.environ["NOISE"])
    STEP = float(os.environ.get("STEP", 0.0025)); SPAN = float(os.environ.get("SPAN", 0.05)); pose0 = [float(v) for v in os.environ.get("POSE", "0.985,-1,0,0").split(",")]
    def loss_of(p, pose):
        try: m = cv2.GaussianBlur(F.render(B.build(p), pose).astype(np.float32) / 255, (0, 0), SIG)
        except Exception: return 9.0
        a = float((m * dark).sum() / max(1e-6, (m * m).sum())); return float(((a * m - dark) ** 2).mean())
    def refit(p, others, pose, scale=1.0, rounds=2):
        x0 = [p[k] for k in others] + list(pose); st = [scale * max(0.01, 0.04 * abs(p[k])) for k in others] + [scale * s for s in (0.012, 1.0, 2.0, 2.0)]; res = None
        def f(x): q = dict(p); q.update(zip(others, x[:len(others)])); return loss_of(q, x[len(others):])
        for _ in range(rounds):
            sim = np.array([x0] + [[x0[j] + (st[j] if j == i else 0) for j in range(len(x0))] for i in range(len(x0))])
            r = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=3e-4, fatol=1e-6, maxiter=150 * len(x0), initial_simplex=sim)); x0 = list(r.x); st = [s * 0.5 for s in st]
            if res is None or r.fun < res.fun: res = r
        q = dict(p); q.update(zip(others, res.x[:len(others)])); return float(res.fun), q, list(res.x[len(others):])
    tmp = tempfile.mkdtemp(prefix="interval_"); vpy = ("verify2.py" if os.path.exists(os.path.join(here, "verify2.py")) else "verify.py") if kind == "line" else "verify_fill.py"
    def verify(p, pose):
        out = os.path.join(tmp, "c.json"); json.dump(B.build(p), open(out, "w", encoding="utf-8")); env = dict(os.environ); env["POSE"] = ",".join(f"{v:.3f}" for v in pose)
        r = subprocess.run([sys.executable, os.path.join(here, vpy), out, scan], capture_output=True, text=True, env=env)
        m = json.loads(r.stdout.strip().splitlines()[-1]); return {k: m[k] for k in ("iou", "edge_pct", "chamfer", "extra", "missed") if k in m}
    def worse(v, v0): return (v0.get("iou", 0) - v.get("iou", 0) > 0.003) or any(v.get(k, 0) - v0.get(k, 0) > 0.03 for k in ("edge_pct", "chamfer"))
    L0, p0, poseb = refit(dict(B.PARAMS), free_all, pose0, 1.0, 4); v0 = verify(p0, poseb)
    print(json.dumps(dict(best_fit=dict(loss=round(L0, 6), params={k: round(p0[k], 4) for k in free_all}, pose=[round(v, 3) for v in poseb], verify=v0, verifier=vpy, noise=noise))), flush=True)
    for k in names:
        others = [x for x in free_all if x != k]; side = {}
        for sg in (-1, 1):
            pts = [(p0[k], L0, p0, poseb)]; p, pose = dict(p0), list(poseb)
            for i in range(1, int(round(SPAN / STEP)) + 1):
                if (p0[k] + sg * i * STEP) * p0[k] <= 0: break            # a width or radius does not change sign
                p = dict(p); p[k] = p0[k] + sg * i * STEP; L, p, pose = refit(p, others, pose, 0.5, 1); pts.append((p[k], L, p, pose))
                if L - L0 > 1.5 * noise: break
            side[sg] = pts
        Lmin = min(q[1] for s in side.values() for q in s); prof = sorted({round(q[0], 5): q for s in side.values() for q in s}.values()); vmin = min(prof, key=lambda q: q[1])[0]
        walk = lambda sg: [(q[0], q[1] - Lmin) for q in (prof if sg > 0 else prof[::-1]) if (q[0] - vmin) * sg >= -1e-9]
        iv = {}
        for nm, lim in (("strict", noise / 2), ("lenient", noise)):
            lo, hi = crossing(walk(-1), lim), crossing(walk(1), lim); iv[nm] = (lo, hi)
        jag = any(max(d for _, d in w[:i + 1]) - w[i][1] > noise / 8 for sg in (-1, 1) for w in [walk(sg)] for i in range(len(w)))
        lo, hi = iv["strict"]; open_ = lo is None or hi is None; lo_ = prof[0][0] if lo is None else lo; hi_ = prof[-1][0] if hi is None else hi; h = (hi_ - lo_) / 2
        rels = {}
        for o in free_all:
            if o != k: rels.update({n.format(o=o): (fn(p0[o]), 0 if n in T0 else 2) for n, fn in S.REL.items() if 0.02 < fn(p0[o]) < 1.5})
        cands = {n: (c, 1 if n in T1 else 2) for n, c in S.CONST.items()}; cands.update(rels)
        ch = {f"T{t}": round(coverage([c for c, tt in cands.values() if tt == t], h), 3) for t in (0, 1)}; ch["all"] = round(coverage([c for c, _ in cands.values()], h), 3)
        llo, lhi = iv["lenient"]; llo_ = prof[0][0] if llo is None else llo; lhi_ = prof[-1][0] if lhi is None else lhi
        if os.environ.get("PROFILE"): print(json.dumps(dict(param=k, profile=[[round(q[0], 4), round(q[1] - Lmin, 6)] for q in prof])))
        print(json.dumps(dict(param=k, fitted=round(vmin, 4), strict=[round(lo_, 4), round(hi_, 4)], lenient=[round(llo_, 4), round(lhi_, 4)], h=round(h, 4),
                              open_end=open_, jagged=jag, pass_share_of_scanned=round(sum(1 for q in prof if q[1] - Lmin <= noise / 2) / len(prof), 2), points=len(prof), chance=ch)), flush=True)
        inside = sorted(((n, c, t) for n, (c, t) in cands.items() if llo_ <= c <= lhi_), key=lambda x: (x[2], abs(x[1] - vmin))); word = None
        for n, c, t in inside[:8]:
            p = dict(p0); p[k] = c; near = min(prof, key=lambda q: abs(q[0] - c)); L, q, pose = refit(p, others, near[3], 0.5, 1); vv = verify(q, pose); dl = L - Lmin; vok = not worse(vv, v0); ok = dl <= noise / 2 and vok
            w = "rule" if ok and (t == 0 or (t == 1 and ch["T1"] <= 0.05)) else f"drawn as {n}; the scan cannot tell it from {vmin:.3f}" if dl <= noise and vok else "no: verifier worse" if not vok else "no"
            if open_ or jag: w = "not decidable (interval not measurable)"
            word = word or (w if dl <= noise and vok else None)
            print(json.dumps(dict(param=k, candidate=n, tier=f"T{t}", tidy_value=round(c, 5), dloss=round(dl, 6), verify=vv, word=w)), flush=True)
        bad = "interval not measurable (" + ("jagged" if jag else "open end: the fit does not notice this number within the span") + "): tie it to a construction in build() or decide in the 12x zoom"
        print(json.dumps(dict(param=k, note_word=bad if (open_ or jag) else word or f"measured from the scan: {vmin:.3f} R (+-{h:.3f})")), flush=True)
