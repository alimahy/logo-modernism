"""Book p.26, mark 7 (middle column) - four parallel stripes sweeping down from the upper right in an S; the upper two run into a disc
whose right half is solid and whose left half shows them again as rings, and leave to the left as two tails; the lower two pass under
the disc; Johannes Molzahn, 1920s (page caption 12).
pages/p013.jpeg crop 335,158,406,233; prep.py window 301, INK=0.5, ASPECT="1.052,0" (an estimate); the scan on disk is levelled by
SHEAR -3.0 deg, itself an ESTIMATE (no straight horizontal in the mark; logs/builderA.md - do NOT re-run prep).
63 x 67 px in the photo: ONE PHOTO PIXEL = 0.024 R = 5.3 px of the 512 frame; a stripe is about 3 photo pixels wide.

REBUILT 2026-12-06 by fixer2 after agents/DESIGN-RULES.md (was: half-disc + traced stripes and ring fields, 219 traced points).

DESIGNER LOGIC READ FROM THE SCAN (tools/arcfit.py at tol 2.5 frame px, then this model fitted to the scan; numbers in FIT below)
- ONE family of eight circles of EQUAL PITCH on the disc centre D (free model fit: 0.134 0.201 0.266 0.334 0.404 0.471 0.536 0.608 R,
  steps 0.065-0.072; arcfit's own radii for the outer four were flat-arc readings and up to 0.03 off).
- the straight parts of the eight stripe edges are TANGENTS to those eight circles, all on one side, all parallel (about 30 deg off
  the upright): the top stripe's upper edge passes 0.12 R from D - the innermost circle - and the second stripe's lower edge 0.345 R,
  the disc's own circle. The two upper stripes therefore run INTO the disc and come out on the left as the two rings.
- at the upper right the same eight edges bend round a second centre E on circles that are tangent to the same eight lines
  (radius = distance between the two normals minus the radius at D), and are cut off on the upright through E.
- the lower two stripes follow their D circles to the upright through D (the disc's diameter) and are cut there.
- left: a third centre F on D's level. The tails are arcs about F; the upper tail's upper edge is the F circle tangent to the disc's
  circle, the lower tail's lower edge the F circle tangent to the inner ring's outer circle (S-junctions on the line D-F), and the
  lower tail is one stripe pitch wide. One connecting arc (tangent to the inner ring and to the lower tail's upper F circle) lets
  the inner ring run out into the lower tail. Tails are cut on the upright through F.

SYSTEMS, NAMED BEFORE SCORING
 Stripe model (DESIGN-RULES 6): equal pitch r0 + k p (2 numbers) | eight free radii (8 numbers) | r0 = 1.5 p (1 number; named first,
 dropped when the fit gave r0 / p = 1.86: replaced by r0 = 2 p, i.e. radii 2 .. 9 pitches) | stripe angle free, or 30 deg (set square).
 Positions of D (x, y) and E (y) inside the frame (left/right sides = the uprights through F and E; top = top of the stripes' ends,
 bottom = lowest stripe under the disc), snapped to: S1 halves/quarters/eighths k/8 | S2 thirds/sixths k/6 | S3 module: frame / stripe = 21,
 over 12, not applicable | S4 root-2 .2929 .4142 .5 .5858 .7071 | S5 root-3 .2887 .4226 .5 .5774 .7113 | S6 golden .2361 .3820 .4472 .5279 .6180 .7639 |
 S7 sevenths k/7 (CONTROL).
Scores are computed live on every run (tools/verify_fill.py, POSE 1,0,0,0) and written into the first grid note and params.
FIT=1 python tools/builders/p026_07_stripes_half_disc.py  re-fits the numbers (Nelder-Mead on IoU against the scan) and prints them."""
import sys, os, math, json, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from builderA_lib import L, step, meta, r4
from fixer2_lib import *
from geom import cc2
ID = "p026-07"; SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); SHEAR = -3.0; PX = 0.024; POSE = "1,0,0,0"
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
BEFORE = dict(points=219, iou=0.9674, edge=0.057)
# fitted numbers: FIT=1 writes tools/builders/fixer2_p026_07_fit.json (Nelder-Mead on IoU against the scan); these are the starting values.
# kit / kit2: dx dy r0 p phi ex ey fa   (kit2 ignores r0 and phi: r0 = 2 p, phi = 30) ; free: dx dy phi ex ey fx fy o0..o7 f1 f2 f3 f4 rho
FIT = {"kit": [-0.2392, 0.283, 0.125, 0.0671, 30.4232, 0.7793, -0.0235, 0.187], "kit2": [-0.2392, 0.283, 0.132, 0.066, 30.0, 0.7793, -0.0235, 0.187],
       "free": [-0.2412, 0.2727, 30.1356, 0.7836, -0.0108, -0.7786, 0.2495, 0.1335, 0.2011, 0.2658, 0.3344, 0.4044, 0.4712, 0.536, 0.6081, 0.1668, 0.2355, 0.2949, 0.3606, 0.4]}
FITFILE = os.path.join(HERE, "fixer2_p026_07_fit.json")
if os.path.exists(FITFILE) and not os.environ.get("FIT"): FIT.update(json.load(open(FITFILE)))
def numbers(kind, v=None):
    v = list(v if v is not None else FIT[kind])
    if kind == "free":
        dx, dy, phi, ex, ey, fx, fy = v[:7]; o = v[7:15]; f1, f2, f3, f4, rho = v[15:20]
    else:
        dx, dy, r0, p, phi, ex, ey, fa = v
        if kind == "kit2": r0 = 2 * p; phi = 30.0
        o = [r0 + k * p for k in range(8)]; fy = dy; f1, f2, f3, f4 = fa, fa + p, fa + 2 * p, fa + 3 * p; fx = dx - (f1 + o[3]); rho = o[3]      # F: on D's level, its first circle tangent to the disc's circle
    return dict(D=(dx, dy), E=(ex, ey), F=(fx, fy), phi=phi, o=o, f=[f1, f2, f3, f4], rho=rho, kind=kind)
def geometry(n):
    D, E, F, o = n["D"], n["E"], n["F"], n["o"]; ph = math.radians(n["phi"]); nv = (math.cos(ph), math.sin(ph)); dperp = (E[0] - D[0]) * nv[0] + (E[1] - D[1]) * nv[1]
    rE = [dperp - x for x in o]; T = [(D[0] + x * nv[0], D[1] + x * nv[1]) for x in o]; Uu = [(E[0] - r * nv[0], E[1] - r * nv[1]) for r in rE]
    f1, f2, f3, f4 = n["f"]; rho = n["rho"]
    C4 = max(cc2(D, rho - o[1], F, rho + f3), key=lambda q: q[1]); un = lambda a, b: ((a[0] - b[0]) / math.hypot(a[0] - b[0], a[1] - b[1]), (a[1] - b[1]) / math.hypot(a[0] - b[0], a[1] - b[1]))
    w = un(D, C4); X2 = (D[0] + o[1] * w[0], D[1] + o[1] * w[1]); w = un(C4, F); TF = (F[0] + f3 * w[0], F[1] + f3 * w[1])
    X1 = max(cc2(F, f4, D, o[1]), key=lambda q: q[1]); X3 = max(cc2(F, f2, D, o[3]), key=lambda q: q[1]); w = un(F, D); TD = (D[0] + o[3] * w[0], D[1] + o[3] * w[1]); TD2 = (F[0] - f1 * w[0], F[1] - f1 * w[1])
    return dict(nv=nv, dperp=dperp, rE=rE, T=T, U=Uu, C4=C4, X1=X1, X2=X2, X3=X3, TF=TF, TD=TD, TD2=TD2)
def shapes(n):
    G = geometry(n); D, E, F, o = n["D"], n["E"], n["F"], n["o"]; rE, T, Uu = G["rE"], G["T"], G["U"]; f1, f2, f3, f4 = n["f"]; top = lambda k: (E[0], E[1] - rE[k]); bot = lambda k: (D[0], D[1] + o[k])
    def band(a, b, under):
        s = [ln(T[a], Uu[a]), arc_pp(E, rE[a], Uu[a], top(a)), ln(top(a), top(b)), arc_pp(E, rE[b], top(b), Uu[b], ccw=True), ln(Uu[b], T[b])]
        if under: return pth([arc_pp(D, o[a], bot(a), T[a], ccw=True)] + s + [arc_pp(D, o[b], T[b], bot(b)), ln(bot(b), bot(a))])
        return pth(s + [ln(T[b], T[a])])
    half = pth([arc_pp(D, o[3], (D[0], D[1] - o[3]), (D[0], D[1] + o[3])), ln((D[0], D[1] + o[3]), (D[0], D[1] - o[3]))])
    ring = lambda a, b: pth([arc_pp(D, o[b], bot(b), (D[0], D[1] - o[b])), ln((D[0], D[1] - o[b]), (D[0], D[1] - o[a])), arc_pp(D, o[a], (D[0], D[1] - o[a]), bot(a), ccw=True), ln(bot(a), bot(b))])
    e = lambda r: (F[0], F[1] + r)
    low = pth([arc_pp(F, f4, e(f4), G["X1"], ccw=True), arc_pp(D, o[1], G["X1"], G["X2"]), arc_pp(G["C4"], n["rho"], G["X2"], G["TF"], ccw=True), arc_pp(F, f3, G["TF"], e(f3)), ln(e(f3), e(f4))])
    upp = pth([arc_pp(F, f2, e(f2), G["X3"], ccw=True), arc_pp(D, o[3], G["X3"], G["TD"])] + ([ln(G["TD"], G["TD2"])] if math.hypot(G["TD"][0] - G["TD2"][0], G["TD"][1] - G["TD2"][1]) > 1e-6 else []) + [arc_pp(F, f1, G["TD2"], e(f1)), ln(e(f1), e(f2))])
    return dict(under=[band(4, 5, True), band(6, 7, True)], into=[band(0, 1, False), band(2, 3, False)], disc=[half, ring(0, 1), ring(2, 3)], tails=[upp, low]), G
def raster(items):
    im = np.zeros((512, 512), np.uint8)
    for it in items:
        pts = []
        for g in it["segs"]:
            if g["t"] == "line": pts += [g["a"], g["b"]]
            else: pts += [(g["c"][0] + g["r"] * math.cos(t), g["c"][1] + g["r"] * math.sin(t)) for t in np.radians(np.linspace(g["a0"], g["a1"], max(6, int(abs(g["a1"] - g["a0"]) / 2))))]
        cv2.fillPoly(im, [np.round((np.array(pts) * 220 + 256) * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
    return im
def frame_of(n, G): return (n["F"][0], n["E"][1] - G["rE"][0], n["E"][0], n["D"][1] + n["o"][7])
SYSTEMS = {"S1 quarters + eighths": [k / 8 for k in range(1, 8)], "S2 thirds + sixths": [k / 6 for k in range(1, 6)], "S4 root-2": [.2929, .4142, .5, .5858, .7071], "S5 root-3": [.2887, .4226, .5, .5774, .7113],
           "S6 golden": [.2361, .3820, .4472, .5279, .6180, .7639], "S7 sevenths (control)": [k / 7 for k in range(1, 7)]}
def snapped(sysname):
    """D (x, y) and E (y) moved to the nearest division of the frame; everything else as drawn"""
    v = list(FIT[DRAWN]); n = numbers(DRAWN); G = geometry(n); x0, y0, x1, y1 = frame_of(n, G); S = SYSTEMS[sysname]; miss = 0
    for i, (lo, hi) in ((0, (x0, x1)), (1, (y0, y1)), (6, (y0, y1))):
        fr = (v[i] - lo) / (hi - lo); t = min(S, key=lambda s: abs(s - fr)); miss = max(miss, abs(t - fr) * (hi - lo)); v[i] = lo + t * (hi - lo)
    return numbers(DRAWN, v), miss
def spec_of(n, note1="x", extra=None):
    sh, G = shapes(n); D, E, F, o = n["D"], n["E"], n["F"], n["o"]; rE = G["rE"]; nv = G["nv"]; f = n["f"]; x0, y0, x1, y1 = frame_of(n, G); p = o[1] - o[0]
    a_t = n["phi"] + 180
    steps = [
        step("grid", "Frame and the three uprights", note1, [L((x0, y0), (x1, y0)), L((x1, y0), (x1, y1)), L((x1, y1), (x0, y1)), L((x0, y1), (x0, y0)), L((D[0], y0), (D[0], y1)), gdot(D), gdot(E), gdot(F)]),
        step("grid", "Eight circles of equal pitch on the disc centre",
             f"Compass on D. Eight circles, radii {', '.join(f'{x:.3f}' for x in o)} R: equal steps of p = {p:.4f} R (under three photo pixels) - ink and gap the same width; the first radius is {o[0] / p:.2f} pitches. "
             f"Fitted one by one, the eight radii come out at {', '.join(f'{x:.3f}' for x in FIT['free'][7:15])} R: steps between 0.065 and 0.072, every radius within {max(abs(a - b) for a, b in zip(FIT['free'][7:15], o)):.3f} R of its place (one photo pixel = {PX} R). "
             f"So: drawn as equal pitch (the fit with a free first radius gives {FIT['kit'][2] / FIT['kit'][3]:.2f} pitches for it; whether the scan can tell that from 2 is in the scores of the frame note). "
             f"The fourth circle is the disc itself.", [gcirc(D, x) for x in o]),
        step("grid", "Stripe direction: one normal, eight tangents",
             f"A radius is drawn from D at {n['phi']:.1f} degrees below the level, to the right (30 is the set-square angle; fitted freely it comes out at {FIT['kit'][4]:.1f} degrees). Where it cuts the eight circles, the eight stripe edges leave as tangents, square to it - "
             f"rule: tangent = perpendicular to the radius at the point of contact. A parallel radius through E, on the far side, receives them. The innermost and outermost tangents are drawn.",
             [L(D, (D[0] + (o[7] + 0.06) * nv[0], D[1] + (o[7] + 0.06) * nv[1])), L(E, (E[0] - (rE[0] + 0.06) * nv[0], E[1] - (rE[0] + 0.06) * nv[1])), L(G["T"][0], G["U"][0]), L(G["T"][7], G["U"][7])]),
        step("grid", "Right centre E: eight arcs tangent to the same lines",
             f"Compass on E, {G['dperp']:.3f} R from D measured across the stripes. Each stripe edge that left D's circle of radius r meets E's circle of radius {G['dperp']:.3f} - r: {', '.join(f'{x:.3f}' for x in rE)} R "
             f"(rule: two circles on opposite sides of a common tangent - the radii add up to the distance between the normals). The arcs turn the stripes level and stop on the upright through E, the frame's right side.",
             [garc(E, r, a_t - 6, 276) for r in rE]),
        step("grid", "Left centre F: four tail circles of the same pitch",
             f"F lies on D's level, {D[0] - F[0]:.3f} R to the left. Four circles about F, one pitch apart: {', '.join(f'{x:.3f}' for x in f)} R (first radius measured). The first is tangent to the disc's circle - rule: the radii add up to the distance D-F, which is how F is placed - "
             f"so the upper tail's upper edge flows out of the disc in an S. First and second circle bound the upper tail, third and fourth the lower one: tail, gap and tail are one pitch each. "
             f"One more circle, of the disc's own radius {n['rho']:.3f} R, is placed tangent to the inner ring (inside) and to the {f[2]:.3f} circle (outside): its centre is where arcs of {n['rho'] - o[1]:.3f} R about D and {n['rho'] + f[2]:.3f} R about F cross. It leads the inner ring out into the lower tail.",
             [L(F, D), gcirc(F, f[0]), gcirc(F, f[1]), gcirc(F, f[2]), gcirc(F, f[3]), gcirc(G["C4"], n["rho"]), gdot(G["C4"])]),
        step("shape", "Two stripes under the disc", "Each is a closed path: from the cut on D's upright, round D's circle to the tangent point, straight up the tangent, round E's circle to the cut on E's upright, and back along the next circle and tangent. Six arcs and lines each, every joint a computed tangent point.", sh["under"]),
        step("shape", "Two stripes into the disc", "The upper two stripes, from their cuts on E's upright down their tangents to the points where they touch D's four inner circles - inside the solid half of the disc.", sh["into"]),
        step("shape", "Disc: solid half and two rings", f"Right of the diameter the disc is solid ({o[3]:.3f} R). Left of it the two stripes show again as half rings between the first and second, and the third and fourth circle; the white between them is paper.", sh["disc"]),
        step("shape", "Two tails", "Upper tail: between the first and second F circle, from the disc's circle to the cut on F's upright; its upper edge flows out of the disc's circle (S-junction on the line D-F). "
             "Lower tail: between the third and fourth F circle; it crosses the outer ring, its lower edge ends on the inner ring's outer circle (computed crossing) and its upper edge joins that ring by the connecting arc - so the inner ring runs out into the lower tail and the outer ring into the upper one.", sh["tails"]),
    ]
    P = dict(rebuilt="fixer2 2026-12-06, DESIGN-RULES", pose=POSE, shear_deg=SHEAR, photo_pixel_R=PX, D=[r4(D[0]), r4(D[1])], E=[r4(E[0]), r4(E[1])], F=[r4(F[0]), r4(F[1])], phi_deg=n["phi"], radii_D=[r4(x) for x in o], pitch=r4(p),
             radii_E=[r4(x) for x in rE], radii_F=[r4(x) for x in f], connecting_radius=r4(n["rho"]), frame=[r4(v) for v in (x0, y0, x1, y1)], before=BEFORE)
    if extra: P.update(extra)
    return meta(ID, 26, "pages/p013.jpeg", [335, 158, 406, 233], 7, "Stripes round a half-disc (Molzahn)", CAP, "equal-pitch circles on three centres, common tangents", 1, P, steps)
if __name__ == "__main__":
    if os.environ.get("FIT"):
        from scipy.optimize import minimize
        src = (cv2.imread(SCAN, 0) < 0.62 * 243).astype(np.uint8)
        def cost(v, kind):
            try: sh, _ = shapes(numbers(kind, v)); m = raster(sum(sh.values(), []))
            except Exception: return 1.0
            return 1 - float((m & src).sum()) / max(1, (m | src).sum())
        out = {}
        for kind in ("kit", "kit2", "free"):
            x = np.array(FIT[kind]); sc = np.where(np.abs(x) > 5, 1.0, 0.01)
            for _ in range(3): r = minimize(lambda z: cost(x + z * sc, kind), np.zeros(len(x)), method="Nelder-Mead", options=dict(xatol=0.03, fatol=1e-5, maxiter=6000, initial_simplex=np.vstack([np.zeros(len(x))] + [np.eye(len(x))[i] * 1.5 for i in range(len(x))]))); x = x + r.x * sc
            print(kind, "IoU", round(1 - r.fun, 4), [round(float(t), 4) for t in x]); out[kind] = [round(float(t), 4) for t in x]
        json.dump(out, open(FITFILE, "w"), indent=1)
        sys.exit()
    res = {}; miss = {}
    for k in ("free", "kit", "kit2"): m = score_spec(spec_of(numbers(k)), SCAN, POSE); res[k] = (m["iou"], m["edge_pct"]); print(k, res[k])
    fr = res["free"]; ok = lambda v: v[0] >= fr[0] - 0.01 and v[1] <= fr[1] + 0.15
    DRAWN = "kit2" if ok(res["kit2"]) else "kit" if ok(res["kit"]) else "free"; guard = DRAWN != "free"
    for k in SYSTEMS: n_, ms = snapped(k); m = score_spec(spec_of(n_), SCAN, POSE); res[k] = (m["iou"], m["edge_pct"]); miss[k] = ms; print(k, res[k], round(ms / PX, 2))
    kt = res[DRAWN]; n = numbers(DRAWN); G = geometry(n); x0, y0, x1, y1 = frame_of(n, G); fx_, fy_, fe = (n["D"][0] - x0) / (x1 - x0), (n["D"][1] - y0) / (y1 - y0), (n["E"][1] - y0) / (y1 - y0)
    what = {"kit2": "six measured numbers - the centres D and E, the pitch, the first tail radius - with the first radius drawn as two pitches and the stripe angle as 30 degrees",
            "kit": "eight measured numbers - the centres D and E, the first radius, the pitch, the stripe angle, the first tail radius", "free": "every radius measured on its own (20 numbers); equal pitch did not pass the guard"}[DRAWN]
    note1 = (f"The frame: the upright through E (right) on which the stripes are cut, the upright on which the tails are cut (left), the top of the stripe ends and the bottom of the lowest stripe - {x1 - x0:.2f} by {y1 - y0:.2f} R. The third upright is the disc's diameter through D. "
             f"System chosen: a CONSTRUCTION, not a proportion - eight circles of equal pitch on D, the stripe edges as their common tangents with eight circles on E, the tails on four circles of the same pitch about F. Drawn with {what}. "
             f"Scores against the scan (IoU / edge % R, fixed pose): old traced outline {BEFORE['iou']:.3f} / {BEFORE['edge']:.2f}; this construction with every radius free (20 numbers) {fr[0]:.3f} / {fr[1]:.2f}; equal pitch, free first radius and angle (8 numbers) {res['kit'][0]:.3f} / {res['kit'][1]:.2f}; "
             f"first radius = two pitches and 30 degrees (6 numbers) {res['kit2'][0]:.3f} / {res['kit2'][1]:.2f}. Drawn: the simplest of these inside the guard (IoU at most 0.01 lower, edge at most 0.15 higher than the free fit). "
             f"Then the centres were tried on divisions of the frame (D sits {fx_:.3f} across and {fy_:.3f} down, E {fe:.3f} down): "
             + "; ".join(f"{k[3:]} {res[k][0]:.3f} / {res[k][1]:.2f} (worst move {miss[k] / PX:.1f} photo px)" for k in SYSTEMS)
             + ". A module was not tried (frame / stripe = 23, over 12). None comes near the drawing, the control included: with stripes this thin a centre moved by two photo pixels ruins the fit, so the centres stay measured. "
             f"The scan's level is itself an estimate (the page was sheared about 3 degrees; this mark has no straight horizontal), so angles here carry a degree or two.")
    spec = spec_of(n, note1, dict(scores={k: dict(iou=v[0], edge_pct=v[1]) for k, v in res.items()}, drawn=DRAWN, passed_guard=bool(guard), numbers=FIT))
    write(spec, "shapes/p026/" + ID + ".json", SCAN, POSE, "the levelled scan, fixed pose")
