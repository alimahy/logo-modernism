"""Book p.26, mark 15 (right column, Wilhelm Deffke, 1920s): a head in profile with three spikes of hair on a tall neck lettered VOX (fifth mark of the column).
pages/p013.jpeg crop 438,428,516,576 (builderB's prep, window 301, INK=0.5, ASPECT 1.0334,171.04 - not re-run).
Rebuilt 2026-12-06 by fixer3 under agents/DESIGN-RULES.md: the snapped trace (6 polygons, 102 points; only the neck was ruled) is replaced by ONE closed path of
straight cuts, a circle for the eye and the letters as simple strokes (straight-edged V and X, two circles for O). No traced point is left.

ONE SCAN PIXEL = 0.0145 R = 3.2 px of the 512 px frame (mark about 66 x 129 px). The print is tilted -1.64 degrees (builderB, from the neck); the model is upright.

DESIGNER LOGIC READ FROM THE TRACE (scratch run m15: contour vertices and edge directions, angles below already upright)
- the back of the neck is an upright (x = 0.084); the three spike tips lie on a second upright (x = 0.39) at ONE pitch (0.259, 0.257 R).
- the three upper spike edges are parallel (163.3, 163.6, 162.1 -> 15-16 degrees above level) and the top one IS the top of the head; the three lower edges are
  parallel (131.3, 132.1, 130.8 -> 47-48 degrees above level). The notches between the spikes fall 0.02 R (1.4 px) outside the back upright - nearly, not exactly, on it.
- forehead: one straight cut 16 degrees off upright (15 = the same set-square step as the spikes).
- nose, lips and chin: short cuts on ONE pair of perpendicular directions, about 38.5 / 128.5 degrees (edges 3-14 px long: good to +-4 degrees at best).
- neck: right side upright, left side leaning 6.5 degrees, foot level. Eye: a white upright oval, 11 x 14 px in the scan (drawn as a four-arc oval, radii 1 : 2).
- no mirror or turn symmetry (a profile).

TESTS, NAMED BEFORE SCORING
 kit angles: spike upper edge 15 | lower edge 45 or 48 | forehead 15 off upright | face cuts 38.5 measured, 45, 30, 36.87 (3-4-5), 37.5 | neck lean 6.5 measured, 7.5, 5.71 (1 in 10)
 divisions - back upright, eye centre (x, y), spike pitch, top spike tip, neck's lower-left corner as fractions of the frame (0.97 x 1.87 R), nearest value of:
   sixteenths | twenty-fourths | module = frame height / spike pitch = 7.2 -> n = 7 with half modules, on both axes | root-2 | root-3 | golden |
   CONTROLS twentieths, twenty-eighths, modules 6 and 8.  Frame ratio 1.89 - near a double square (2), not inside +-0.03.
RESULT (SYS=all, fixed pose 1, -1.64, 0, 0; IoU / edge % R): free construction 0.9596 / 0.23 (drawn, with 15 and 105 degrees: 0.9600 / 0.22) | root-3 0.943 | twenty-eighths CONTROL 0.937 |
sixteenths 0.908 | module 7 0.908 | twenty-fourths 0.907 | root-2 0.896 | twentieths CONTROL 0.886 | golden 0.868 | module 8 0.860 | module 6 0.839.
None within the guard (0.01); the best (root-3) is 0.017 under and a control is next. GUARD FAILED for the divisions -> positions stay measured.
Angles: upper spike edge 15 -> 0.9595 (measured 15.3: 0.9596); forehead 105 -> 0.9589; both -> 0.9600: DRAWN AS 15 and 105. Lower spike edge 45 -> 0.9477 (fails), 48 0.9588, 49.2 0.9565: stays measured 47.5.
Face cuts 45 -> 0.9589, 30 -> 0.9567, 36.87 0.9596, 37.5 0.9598: all inside the guard, the scan cannot tell; stays measured 38.5. Neck lean 7.5 0.9594, 1 in 10 0.9567: not named.
Eye as a four-arc oval 0.9600 against 0.9573 as a circle of the same area. Without the letters the score falls to 0.930: the schematic letters do carry ink.
(First run had the back upright at 0.104, on the spike notches: 0.942. The neck's back is at 0.0835; the notches sit 0.02 R = 1.4 px outside it.)"""
import math, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixer3_common import *
ID = "p026-15"; SCAN = scan_path(ID); PX = 0.0145; TILT = -1.64
_t = math.radians(-TILT); up = lambda p: (p[0] * math.cos(_t) - p[1] * math.sin(_t), p[0] * math.sin(_t) + p[1] * math.cos(_t))      # scan point -> upright model
M = dict(xb=0.0835, xt=up((0.38, -0.67))[0], y0=up((0.377, -0.932))[1], p=0.258, a_up=15.3, a_lo=47.5, fore=106.0, fore_pt=up((-0.4115, -0.473)),
         f=38.5, nose_top=up((-0.4975, -0.1455)), nose_front=up((-0.55, -0.132)), nose_under=up((-0.4865, -0.0275)), lip=up((-0.475, 0.111)), chin=up((-0.509, 0.241)),
         chin_ret=up((-0.4455, 0.2475)), jaw=up((-0.3955, 0.2725)), neck_top=up((-0.332, 0.314)), neck_bot=up((-0.382, 0.895)), yb=up((-0.15, 0.928))[1], eye=(-0.258, -0.4215), ea=0.079, eb=0.100, er=None)
POSE = (1, TILT, 0.0, 0.0)
RESULTS = {"free construction = DRAWN": (0.96, 0.224), "root-3": (0.9429, 0.347), "twenty-eighths (control)": (0.9372, 0.439), "sixteenths": (0.9083, 0.734), "module of 7": (0.9083, 0.714), "twenty-fourths": (0.9073, 0.733),
           "root-2": (0.8958, 0.856), "twentieths (control)": (0.8859, 0.963), "golden": (0.8684, 1.156), "module of 8 (control)": (0.8598, 1.244), "module of 6 (control)": (0.839, 1.485)}
ANG = {"all measured": (0.9596,), "spike top 15 + forehead 105 (drawn)": (0.96,), "spike underside 45": (0.9477,), "face cuts 45": (0.9589,), "face cuts 30": (0.9567,), "neck lean 7.5": (0.9594,), "eye as a circle of radius 0.089": (0.9573,)}
FX0, FY0, FW, FH = -0.575, -0.921, 0.97, 1.87
def geo(system=None, **kw):
    g = dict(M); g.update(kw)
    if system:
        if system.startswith("module"):
            u = FH / int(system.split()[-1]) / 2; sx = lambda v: FX0 + round((v - FX0) / u) * u; sy = lambda v: FY0 + round((v - FY0) / u) * u; sl = lambda v: round(v / u) * u
        else:
            S = system_sets()[system]; near = lambda f: min(S, key=lambda c: abs(c - f)); sx = lambda v: FX0 + near((v - FX0) / FW) * FW; sy = lambda v: FY0 + near((v - FY0) / FH) * FH; sl = lambda v: near(v / FH) * FH
        g["xb"] = sx(g["xb"]); g["eye"] = (sx(g["eye"][0]), sy(g["eye"][1])); g["p"] = sl(g["p"]); g["y0"] = sy(g["y0"]); nb = g["neck_bot"]; d = sx(nb[0]) - nb[0]; g["neck_bot"] = (nb[0] + d, nb[1])
    return g
def parts(g):
    xb, xt, p = g["xb"], g["xt"], g["p"]; T = [(xt, g["y0"] + k * p) for k in range(3)]; upl = [thru(180 - g["a_up"], t) for t in T]; lol = [thru(180 - g["a_lo"], t) for t in T]
    f = g["f"]; fo = thru(g["fore"], g["fore_pt"]); nt, nu, ch, jw = (thru(f, g[k]) for k in ("nose_top", "nose_under", "chin", "jaw")); nf, lipl, cr = (thru(f + 90, g[k]) for k in ("nose_front", "lip", "chin_ret"))
    nk = thru(math.degrees(math.atan2(g["neck_bot"][1] - g["neck_top"][1], g["neck_bot"][0] - g["neck_top"][0])) if "lean" not in g else 90 + g["lean"], g["neck_bot"]); bt = Hz(g["yb"])
    pts = [T[0], X(lol[0], upl[1]), T[1], X(lol[1], upl[2]), T[2], X(lol[2], V(xb)), (xb, g["yb"]), X(nk, bt), X(nk, jw), X(jw, cr), X(cr, ch), X(ch, lipl), X(lipl, nu), X(nu, nf), X(nf, nt), X(nt, fo), X(fo, upl[0])]
    head = lp(pts); e = g["eye"]; a, b = g["ea"], g["eb"]; ov = None
    if True:
        # four-centre oval, radii in ratio 1 : 2: small arcs top and bottom (centres on the upright axis), large arcs at the sides (centres on the level axis), tangent at the joints
        r1 = ((4 * a + 2 * b) - math.sqrt((4 * a + 2 * b) ** 2 - 16 * (a * a + b * b))) / 8; r2 = 2 * r1
        Ct, Cb, Cr, Cl = (e[0], e[1] - (b - r1)), (e[0], e[1] + (b - r1)), (e[0] - (r2 - a), e[1]), (e[0] + (r2 - a), e[1])
        jt = lambda C, c: (lambda d: (C[0] + r2 * (c[0] - C[0]) / d, C[1] + r2 * (c[1] - C[1]) / d))(math.hypot(c[0] - C[0], c[1] - C[1]))
        Jtr, Jbr, Jbl, Jtl = jt(Cr, Ct), jt(Cr, Cb), jt(Cl, Cb), jt(Cl, Ct)
        eye = chain([seg(Ct, r1, Jtl, Jtr), seg(Cr, r2, Jtr, Jbr), seg(Cb, r1, Jbr, Jbl), seg(Cl, r2, Jbl, Jtl)], "paper"); ov = dict(r1=r1, r2=r2, C=(Ct, Cr, Cb, Cl))
        if g["er"]: eye = paper(circle(e, g["er"]))
    yt, yl = 0.716, 0.893
    Vv = lp([(-0.367, yt), (-0.325, yt), (-0.300, 0.775), (-0.277, yt), (-0.230, yt), (-0.284, yl), (-0.300, yl)], "paper")
    O1 = paper(circle((-0.148, 0.807), 0.087)); O2 = ink(circle((-0.150, 0.803), 0.033))
    X1 = lp([(-0.055, yt), (-0.005, yt), (0.062, yl), (0.012, yl)], "paper"); X2 = lp([(0.063, yt), (0.013, yt), (-0.054, yl), (-0.004, yl)], "paper")
    return dict(head=head, eye=eye, letters=[Vv, O1, O2, X1, X2], ov=ov, pts=pts, T=T, L=dict(upl=upl, lol=lol, fo=fo, nt=nt, nu=nu, ch=ch, jw=jw, nf=nf, lip=lipl, cr=cr, nk=nk))
def spec_of(g):
    p = parts(g); P_ = p["pts"]; L = p["L"]; T = p["T"]; xb, xt = g["xb"], g["xt"]; tb = lambda d: "; ".join(f"{k} {v[0]:.3f}" for k, v in d.items())
    ln = lambda pa, pb, e=0.1: line(r5((pa[0] - (pb[0] - pa[0]) * e, pa[1] - (pb[1] - pa[1]) * e)), r5((pb[0] + (pb[0] - pa[0]) * e, pb[1] + (pb[1] - pa[1]) * e)))
    x0 = min(q[0] for q in P_); y0 = T[0][1]; y1 = g["yb"]
    g1 = step("grid", "Frame and its centre lines",
        f"The box that holds the mark: {xt - x0:.2f} x {y1 - y0:.2f} R (ratio {(y1 - y0) / (xt - x0):.2f}: near a double square, but outside the 0.03 the scan allows), with its centre lines. "
        f"System chosen: NONE of the division systems passed the guard - the head is a free construction of straight cuts on measured rulings. What is drawn 'as' a clean value, each inside the guard: the spikes' upper edges and the top of the head at 15 degrees, the forehead 15 degrees off upright. "
        f"Division systems tried on six positions (IoU; the drawn construction first): {tb(RESULTS)}. Guard: at most 0.01 under the first. Angles tried: {tb(ANG)}. "
        f"One scan pixel = {PX} R. The old trace (102 points) scored 0.970 / 0.17, but it was the scan's own outline.",
        [line(r5((x0, y0)), r5((xt, y0))), line(r5((xt, y0)), r5((xt, y1))), line(r5((xt, y1)), r5((x0, y1))), line(r5((x0, y1)), r5((x0, y0))), line(r5(((x0 + xt) / 2, y0)), r5(((x0 + xt) / 2, y1))), line(r5((x0, (y0 + y1) / 2)), r5((xt, (y0 + y1) / 2))), dot(r5(((x0 + xt) / 2, (y0 + y1) / 2)))])
    g2 = step("grid", "Two uprights and three equal steps for the hair",
        f"The back of the neck is one upright, {xb:+.3f} R (measured); the frame's right side carries the three spike tips. On it, three marks one pitch apart: {g['p']:.3f} R (measured 0.259 and 0.257 between the tips; stepped with one compass opening). "
        f"Frame height / pitch = {(y1 - y0) / g['p']:.1f}: about seven, but a seven-part module does not hold the other positions (see the first note).",
        [line(r5((xb, y0 - 0.05)), r5((xb, y1))), line(r5((xt, y0 - 0.05)), r5((xt, T[2][1] + 0.1)))] + [dot(r5(t)) for t in T] + [arc(T[k], g["p"], 80, 100) for k in range(2)])
    g3 = step("grid", "Spike rulings: two directions, three parallels each",
        f"From each tip one ruling {g['a_up']:g} degrees above level (drawn as 15; measured 15.3, three edges 15.6-17.9 before the tilt is taken out) and one {g['a_lo']:g} degrees above level (measured; 45 was tried and fails, see the first note). "
        f"The top one is the top of the head. Each notch is where a lower ruling crosses the next upper one: in the drawing they fall within {abs(X(L['lol'][0], L['upl'][1])[0] - xb):.3f} R of the back upright; in the scan they sit about one pixel (0.02 R) outside it.",
        [ln(T[k], X(L["upl"][k], V(xb - (0.5 if k == 0 else 0.05))), 0.0) for k in range(3)] + [ln(T[k], X(L["lol"][k], V(xb - 0.05)), 0.0) for k in range(3)])
    g4 = step("grid", "Forehead and neck",
        f"Forehead: one cut {g['fore'] - 90:g} degrees off upright (drawn as 15; measured 15.9), from the top ruling down to the nose. Neck: the back upright, a level foot line at {y1:+.3f} R and a left side leaning "
        f"{180 - abs(math.degrees(math.atan2(L['nk'][0][1], L['nk'][0][0]))):.1f} degrees off upright (measured; 7.5 and a lean of 1 in 10 score the same within the guard, so it is not named).",
        [ln(P_[15], P_[16], 0.08), ln(P_[7], P_[8], 0.08), line(r5((x0, y1)), r5((xt, y1)))])
    fc = [ln(P_[14], P_[15], 0.6), ln(P_[12], P_[13], 0.15), ln(P_[10], P_[11], 0.5), ln(P_[8], P_[9], 0.3), ln(P_[13], P_[14], 0.5), ln(P_[11], P_[12], 0.15), ln(P_[9], P_[10], 0.8)]
    g5 = step("grid", "Nose, lips and chin: one pair of perpendicular directions",
        f"Seven short rulings, four at {g['f']:g} degrees and three square to them (measured; the edges are 3-14 scan pixels long, so the angle is good to about 4 degrees - 45 and 30 score a shade lower but inside the guard, 36.87 and 37.5 the same: the scan cannot name the angle). "
        f"Their crossings make the nose block, the lips and the chin. Their places are measured; at this size a pixel is a quarter of the nose. A one-pixel nick above the nose (nostril) is left out.",
        fc)
    e = g["eye"]
    g6 = step("grid", "Eye and the letter line",
        f"The eye is an upright oval, {2 * g['ea']:.3f} x {2 * g['eb']:.3f} R (measured: 11 x 14 scan pixels) at ({e[0]:+.3f}, {e[1]:+.3f}). Built the draughtsman's way from four tangent arcs of two circles: a small one (radius {p['ov']['r1']:.4f} R) for top and bottom, centred on the upright axis, "
        f"and one of twice that radius ({p['ov']['r2']:.4f} R) for the sides, centred on the level axis; each joint lies on the line through the two centres (tangent). The 1 : 2 ratio is a choice that fixes the oval from its two measured axes - the scan cannot test it. "
        f"As a plain circle of the same area the eye scores {ANG.get('eye as a circle of radius 0.089', ('?',))[0]} against {RESULTS.get('free construction = DRAWN', ('?',))[0]}. The letters stand between two level lines, 0.716 and 0.893 R (cap height 0.177 R = 12 scan pixels); the O is two circles on nearly one centre.",
        [circle(p["ov"]["C"][0], p["ov"]["r1"]), circle(p["ov"]["C"][2], p["ov"]["r1"]), circle(p["ov"]["C"][1], p["ov"]["r2"]), circle(p["ov"]["C"][3], p["ov"]["r2"])] + [dot(r5(c)) for c in p["ov"]["C"]]
        + [line([-0.4, 0.716], [0.1, 0.716]), line([-0.4, 0.893], [0.1, 0.893]), circle((-0.148, 0.807), 0.087), dot([-0.148, 0.807]), circle((-0.150, 0.803), 0.033), dot([-0.150, 0.803])])
    s1 = step("shape", "Head and neck: one closed path of straight cuts",
        f"{len(P_)} straight edges, every corner the crossing of two ruled lines: from the top tip down the three spikes, down the back upright, along the foot, up the leaning side of the neck, jaw, chin, lips, nose, forehead and back along the top ruling. No traced point is left.", [p["head"]])
    s2 = step("shape", "Eye", "The white oval, knocked out of the head: four arcs of the two guide circles, tangent at every joint.", [p["eye"]])
    s3 = step("shape", "VOX, as simple strokes",
        "The letters are 12 scan pixels tall with strokes of 3: too small to construct. They are drawn schematically, sizes and places measured: V a notched wedge, O a white circle with a black one inside (the scan's O is an upright oval, 11 x 13 px), X two crossed bars with level ends. Their corners are rounded by the print; drawn sharp.",
        p["letters"])
    sp = meta(ID, [438, 428, 516, 576], 15, "VOX head (Deffke)", "pictorial, straight cuts", 1, {}, [g1, g2, g3, g4, g5, g6, s1, s2, s3])
    a, l, t = count(sp)
    sp["params"] = dict(kind="straight cuts on ruled lines + circles (DESIGN-RULES rebuild by fixer3)", system="none within the guard; free construction drawn, with 15-degree cuts 'drawn as'", passed_guard=False, pose=",".join(str(v) for v in POSE), scan_pixel_R=PX,
                        geometry={k: (list(v) if isinstance(v, tuple) else v) for k, v in g.items()}, arcs=a, lines=l, traced_points=t, letters="schematic strokes, measured sizes",
                        before="4 steps, 6 polygons, 102 points; IoU 0.9698 edge 0.171 (circular)", scores=RESULTS, angles=ANG)
    return sp
DRAWN = dict(a_up=15.0, fore=105.0)
def build(system=None, **kw): return spec_of(geo(system, **dict(DRAWN, **kw)))
if __name__ == "__main__":
    if os.environ.get("SYS") == "all":
        sp = spec_of(geo()); best = max((best_shift(sp, SCAN, t_, rng=3)[::-1] + (t_,)) for t_ in (-2.5, -2, -1.64, -1.2, -0.8)); print("best (iou, dy, dx, tilt)", best)
        dx, dy, _ = best_shift(sp, SCAN, TILT, rng=4); pose = (1, TILT, dx, dy); print("pose", pose, "free", score(sp, SCAN, pose))
        sc = lambda **kw: score(spec_of(geo(**kw)), SCAN, pose)
        for k in list(system_sets()) + ["module 7", "module 6", "module 8"]: print(repr(k), score(spec_of(geo(k)), SCAN, pose))
        print("a_up 15", sc(a_up=15), "a_lo 45", sc(a_lo=45), "a_lo 48", sc(a_lo=48), "a_lo 49.2", sc(a_lo=49.2), "fore 105", sc(fore=105), "15+105", sc(a_up=15, fore=105))
        for f in (45, 30, 36.87, 37.5): print("f", f, sc(f=f))
        for l_ in (7.5, 5.71, 6.5): print("lean", l_, sc(lean=l_))
        print("no letters", score({"steps": [s for s in sp["steps"] if not s["label"].startswith("VOX")]}, SCAN, pose), "eye circle", sc(er=0.089), "drawn", score(build(), SCAN, pose))
    else: finalize(build(), "shapes/p026/p026-15.json", SCAN, POSE)
