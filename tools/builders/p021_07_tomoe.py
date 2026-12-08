"""Book p.21, mark 7 - two-comma swirl (futatsu-domoe). Each comma is ONE closed path of five arcs:
  back (Q)  ->  head (H)  ->  belly (K)  ->  tail-inside (G, a flatter arc that leaves K smoothly)  ->  rim (big circle)
The other comma's tail-inside G runs parallel to our back Q, a hairline w apart (Q and G are concentric).
v1 used one circle for belly+tail-inside and a free back circle: the optimiser closed the hairline (it is tiny in area).
Run with FIT=1 to optimise against the scan using a BLURRED comparison, so the hairline counts."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
PARAMS = dict(hx=0.01, hy=-0.445, rh=0.427, kx=0.0, ky=-0.216, rk=0.597, gamma=-159.0, rg=0.846, w=0.028)   # fitted 2026-12-05, rounded
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def cc(c0, r0, c1, r1, hint):
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]; D = math.hypot(dx, dy)
    x = (D * D + r0 * r0 - r1 * r1) / (2 * D); h = math.sqrt(max(0.0, r0 * r0 - x * x)); m = (c0[0] + x * dx / D, c0[1] + x * dy / D)
    return min([(m[0] - h * dy / D, m[1] + h * dx / D), (m[0] + h * dy / D, m[1] - h * dx / D)], key=lambda p: math.hypot(p[0] - hint[0], p[1] - hint[1]))
ang = lambda p, c: math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))
def seg(c, r, p0, p1, ccw):
    a0, a1 = ang(p0, c), ang(p1, c)
    if ccw:
        while a1 > a0: a1 -= 360
    else:
        while a1 < a0: a1 += 360
    s = arc(c, r, a0, a1)
    if ccw: s["ccw"] = True
    return s
def geometry(p):
    H = (p["hx"], p["hy"]); K1 = (p["kx"], p["ky"]); K2 = (-K1[0], -K1[1])            # K1 hollows the OTHER comma's tail; K2 is ours
    u = (math.cos(math.radians(p["gamma"])), math.sin(math.radians(p["gamma"])))
    S1 = (K1[0] + p["rk"] * u[0], K1[1] + p["rk"] * u[1])                                # where belly K1 hands over to the flatter arc G1
    G1 = (K1[0] + (p["rk"] - p["rg"]) * u[0], K1[1] + (p["rk"] - p["rg"]) * u[1])       # G1 touches K1 from outside-in at S1 (no corner)
    rq = p["rg"] - p["w"]                                                               # our back: same centre as G1, a hairline smaller
    TQ = cc((0, 0), 1, G1, rq, (0.2, -0.97))                                             # back meets the rim
    J = cc(G1, rq, H, p["rh"], (-0.33, -0.68))                                           # back meets the head
    P_ = cc(H, p["rh"], K2, p["rk"], (0.44, -0.24))                                      # head meets belly: the inner tip
    T1 = cc((0, 0), 1, G1, p["rg"], (0.2, -0.97))                                        # the other comma's tail tip
    neg = lambda q: (-q[0], -q[1])
    return dict(H=H, K1=K1, K2=K2, S1=S1, S2=neg(S1), G1=G1, G2=neg(G1), rq=rq, TQ=TQ, J=J, P=P_, T1=T1, T2=neg(T1))
def comma(p, flip=False):
    g = geometry(p)
    segs = [seg(g["G1"], g["rq"], g["TQ"], g["J"], True), seg(g["H"], p["rh"], g["J"], g["P"], True),
            seg(g["K2"], p["rk"], g["P"], g["S2"], False), seg(g["G2"], p["rg"], g["S2"], g["T2"], False), seg((0, 0), 1, g["T2"], g["TQ"], True)]
    if flip:
        for s in segs: s["c"] = [-s["c"][0], -s["c"][1]]; s["a0"] += 180; s["a1"] += 180
    return {"t": "path", "segs": segs, "closed": True}
def sample(path, n=3.0):
    pts = []
    for s in path["segs"]:
        k = max(4, int(abs(s["a1"] - s["a0"]) / n))
        for i in range(k): 
            a = math.radians(s["a0"] + (s["a1"] - s["a0"]) * i / k); pts.append((s["c"][0] + s["r"] * math.cos(a), s["c"][1] + s["r"] * math.sin(a)))
    return pts
if os.environ.get("FIT"):
    import cv2, numpy as np
    from scipy.optimize import minimize
    norm = cv2.imread(sys.argv[1], 0); N = norm.shape[0]; src = (norm < 0.62 * 243).astype(np.uint8)
    nf = norm.astype(np.float32); lo, hi = np.percentile(nf, 5), np.percentile(nf[nf > 150], 50); dark = np.clip((hi - nf) / (hi - lo), 0, 1)   # 1 = ink, 0 = paper
    SIG = float(os.environ.get("SIG", 4))
    keys = list(PARAMS); x0 = [PARAMS[k] for k in keys] + [0.985, 0.0, 0.0]
    def render(x):
        p = dict(zip(keys, x)); s, dx, dy = x[len(keys):]; im = np.zeros((N, N), np.uint8)
        for f in (False, True):
            pts = np.array(sample(comma(p, f), 2.0)) * 220 * s + [N / 2 + dx, N / 2 + dy]
            cv2.fillPoly(im, [np.round(pts * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
        return im
    def loss(x):
        try: m = render(x)
        except Exception: return 1.0
        return float(((cv2.GaussianBlur(m.astype(np.float32), (0, 0), SIG) - dark) ** 2).mean())      # blurred like the photo, so hairlines register
    best = None
    for start in range(3):
        r = minimize(loss, x0, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5, maxiter=4000, initial_simplex=None))
        x0 = list(r.x)
        if best is None or r.fun < best.fun: best = r
    out = dict(zip(keys, [round(float(v), 4) for v in best.x])); m = render(best.x); print(json.dumps(dict(iou=round(float((m & src).sum() / (m | src).sum()), 4), loss=round(float(best.fun), 5), pose=[round(float(v), 3) for v in best.x[len(keys):]], params=out)))
    sys.exit()
p = PARAMS; g = geometry(p); R2 = lambda q: [round(-q[0], 5), round(-q[1], 5)]; L = lambda q: [round(q[0], 5), round(q[1], 5)]
steps = [
 step("grid", "Outer circle", "R = 1. The mark has half-turn symmetry: everything is drawn once and turned 180°.", [circle([0, 0], 1)]),
 step("grid", "Two heads", f"Radius {p['rh']:.2f} R, centred {math.hypot(p['hx'], p['hy']):.2f} R either side of the middle - they miss each other by {2 * (math.hypot(p['hx'], p['hy']) - p['rh']):.2f} R.",
      [line(L(g["H"]), R2(g["H"])), circle(g["H"], p["rh"]), circle(R2(g["H"]), p["rh"]), dot(L(g["H"])), dot(R2(g["H"]))]),
 step("grid", "Belly circles", f"Radius {p['rk']:.2f} R: each hollows out the inside of a tail around the other head.",
      [circle(g["K1"], p["rk"]), circle(g["K2"], p["rk"]), dot(L(g["K1"])), dot(L(g["K2"]))]),
 step("grid", "Tail circles", f"Radius {p['rg']:.2f} R, touching the belly circle from outside-in, so the tail thins smoothly until it meets the rim in a point.",
      [circle(g["G1"], p["rg"]), circle(g["G2"], p["rg"]), dot(L(g["S1"])), dot(L(g["S2"]))]),
 step("grid", "Back circles", f"Same centres, {p['w']:.3f} R smaller: the hairline between one comma's back and the other's tail.",
      [circle(g["G1"], g["rq"]), circle(g["G2"], g["rq"])]),
 step("grid", "Key points", "Tail tip, inner tip, head-to-back joint - and their twins.", [dot(L(q)) for k in ("T2", "P", "J") for q in (g[k], R2(g[k]))]),
 step("shape", "First comma", "Back, head, belly, tail, rim: five arcs, one closed line.", [ink(comma(p))]),
 step("shape", "Second comma", "The same shape turned 180°.", [ink(comma(p, True))]),
]
spec = {"id": "p021-07", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": [545, 245, 642, 340], "index": 7,
        "name": "Two-comma swirl (futatsu-domoe)", "caption": "Example of Japanese mon — family crests dating back to the 12th century",
        "family": "arcs", "symmetry": 2, "style": {"stroke": 0.008, "fill": True}, "status": "confirmed", "params": p, "steps": steps}
save(spec, os.environ.get("OUT") or os.path.join(os.path.dirname(__file__), "..", "..", "shapes", "p021", "p021-07.json"))
