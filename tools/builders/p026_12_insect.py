"""Book p.26, mark 12 (right column, Wilhelm Deffke, 1920s): an insect in side view - lozenge head on its corner, body, three legs on feet and a front leg,
two wing blades, a drooping abdomen. pages/p013.jpeg crop 436,136,516,210 (builderB's prep, window 301, INK=0.5, ASPECT 1.0334,171.04 - not re-run).
Rebuilt 2026-12-06 by fixer3 under agents/DESIGN-RULES.md: the snapped trace (1 polygon, 56 points, 35 rulings in 5 directions on one crowded grid)
is replaced by closed paths of straight lines on ruled lines, one grid step per body part, and one tangent arc (the abdomen's shoulder).

ONE SCAN PIXEL = 0.025 R = 5.5 px of the 512 px frame (mark about 80 px across).

DESIGNER LOGIC READ FROM THE TRACE (scratch run m12: contour vertices and edge directions)
- NOT mirror-symmetric as a whole (best mirror IoU 0.48) - but the BODY WITH ITS THREE LEGS IS: axis = centre line of the middle leg (x = -0.173 R of the scan).
  Five pairs of slanted rulings cross that axis in a V or a roof at the same height left and right (pairs agree within 0.02 R = under one pixel):
  roof -0.339 (body top; its left line carried on is the upper edge of the upper wing), roof -0.193 (underside of head / of abdomen), roof 0.00 (the knees),
  V +0.239 (head's upper-right side / abdomen's front), V +0.44 (the peaks between the legs). The model origin is put ON that axis (the viewer mirrors through the origin).
- ONE slant for all of them: 48.5 degrees either side of level (long edges 47.6-49.6 and 130.1-131.8), not 45.
- ONE stroke weight for legs and feet: 0.136-0.141 R (front leg 0.148); legs 2-3-4 at ONE pitch 0.214 R.
- the abdomen is a slab tilted 4.9 degrees (top and bottom edges both 4.9); its back edge runs at 53.7 = the same slant turned by the same 4.9; the wing tips are cut on the same tilt.
- wings: two wedges; lower edge of the upper wing and upper edge of the lower wing are parallel (140.3 / 139.9), a white gap of 0.038 R = 1.5 px between them.
- the only curve: the rounded shoulder of the abdomen (top edge into back edge) - one fillet arc, tangent to both lines.

TESTS, NAMED BEFORE SCORING
 slant: 48.5 measured | 45 | rise 9 on 8 (48.37) | rise 6 on 5 (50.19) | 54 (pentagon)
 shoulder radius: 0 (corner) | 0.07 | w = 0.137 (the stroke weight) | 0.20
 divisions - the uprights (7 distances from the axis, fractions of the frame width) and levels (3, fractions of the frame height from the top) moved to the nearest value of:
   sixteenths | twenty-fourths | module = frame width / stroke = 1.80 / 0.137 = 13.1 -> n = 13, half modules, used on BOTH axes (levels counted from the foot line) |
   root-2 | root-3 | golden | CONTROLS twentieths, twenty-eighths, module n = 11
RESULT (SYS=all, fixed pose 1, 0, -38.5, -0.5; IoU / edge % R): free construction 0.955 / 0.29 | MODULE n = 13 with half modules 0.948 / 0.35 (0.946 / 0.37 with the tail upright on it too) - INSIDE THE GUARD (0.007 lower, edge 0.05 higher) |
golden 0.927 | twenty-fourths 0.924 | twenty-eighths CONTROL 0.917 | root-2 0.911 | root-3 0.900 | twentieths CONTROL 0.889 | sixteenths 0.878; neighbouring modules as controls: n = 11 0.907, 12 0.921, 14 0.918, 15 0.924.
So the module (= the stroke weight, 0.1385 R) is DRAWN for the nine uprights and levels of legs, feet and front leg: leg 1 module, gap 1/2, pitch 1 1/2, foot out to 3, foot 1 thick, gaps 3 1/2 high, front leg 3-4 modules left and 2 above ground. (The tail's inner upright would be 6 1/2 u but misses by 1.1 px: kept measured.)
Slant: 48.5 0.955 | 9 on 8 0.954 | 6 on 5 0.948 | 45 0.909 | 54 0.895 -> stays measured 48.5 (45 and 54 ruled out). Shoulder radius: 0 0.9549 | 0.07-0.2 0.9551 | 0.3 0.9544: the score does not decide; the
contour shows a 3.6 px chamfer there (other corners 1 px), drawn as one module, said plainly. Slanted rulings (5 heights, wings, abdomen) stay measured: 24 numbers."""
import math, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixer3_common import *
ID = "p026-12"; SCAN = scan_path(ID); PX = 0.025; AX = 0.173
M = dict(D=48.5, alpha=4.9, yE=-0.339, yC=-0.193, yB=0.0, yD=0.239, yA=0.44, w=0.137, x4l=0.146, x4r=0.282, xfe=0.417, yg=0.33, yf=0.685, yb=0.81,
         head=0.44, l1a=-0.555, l1b=-0.407, l1y=0.555, top=(0.418, -0.245), bot=(0.428, 0.277), back=(1.037, 0.036), xr=1.039, xl=0.928, tail=(0.985, 0.455), rs=0.137,
         w1=(140.1, 0.732, -0.800), w2=(140.1, 0.723, -0.750), w3=(143.1, 0.841, -0.718), tip1=(0.593, -0.845), tip2=(0.813, -0.752))
POSE = (1, 0, -38.5, -0.5)
RESULTS = {"free construction (all measured)": (0.9551, 0.294), "module of 13, half modules = DRAWN": (0.948, 0.347), "golden": (0.9269, 0.561), "twenty-fourths": (0.9241, 0.546), "twenty-eighths (control)": (0.9174, 0.604), "root-2": (0.9109, 0.658),
           "root-3": (0.9, 0.757), "twentieths (control)": (0.8885, 0.847), "sixteenths": (0.8781, 1.737), "module of 11 (control)": (0.9065, 0.694), "module of 12 (control)": (0.9208, 0.581), "module of 14 (control)": (0.918, 0.602), "module of 15 (control)": (0.9242, 0.546)}
SLANT = {"48.5 measured": (0.9551,), "rise 9 on 8": (0.954,), "rise 6 on 5": (0.9479,), "45": (0.9087,), "54": (0.8946,)}; RAD = {"0 (sharp corner)": (0.9549,), "0.07": (0.9551,), "0.137": (0.9551,), "0.20": (0.9551,), "0.30": (0.9544,)}
def geo(system=None, **kw):
    g = dict(M); g.update(kw)
    if system:
        Wf, top, Hf = 1.80, -0.86, 1.67; S = system_sets()
        if system.startswith("module"):
            u = Wf / int(system.split()[-1]) / 2; sx = lambda v: math.copysign(round(abs(v) / u) * u, v); sy = lambda v: g["yb"] - round((g["yb"] - v) / u) * u
        else:
            near = lambda f: min(S[system], key=lambda c: abs(c - f)); sx = lambda v: math.copysign(near(abs(v) / Wf) * Wf, v); sy = lambda v: top + near((v - top) / Hf) * Hf
        hw = sx(g["w"] / 2); g["w"] = 2 * hw
        for k in ("x4l", "x4r", "xfe", "l1a", "l1b"): g[k] = sx(g[k])      # the tail upright xl stays measured (6 1/2 u would miss it by 1.1 px)
        for k in ("yg", "yf", "l1y"): g[k] = sy(g[k])
    return g
def parts(g):
    D = g["D"]; al = g["alpha"]; R_ = lambda y: thru(D, (0, y)); L_ = lambda y: thru(180 - D, (0, y))        # R_: falls to the right, L_: falls to the left
    E, C, B = R_(g["yE"]), R_(g["yC"]), R_(g["yB"]); Dp, Ap = L_(g["yD"]), L_(g["yA"]); hw = g["w"] / 2
    T = (0, g["yE"]); N = X(E, Dp); K = X(Ap, C); J = X(Ap, B); R4 = X(B, V(g["x4r"]))
    body = lp([T, N, K, J, R4, (g["x4r"], g["yf"]), (g["xfe"], g["yf"]), (g["xfe"], g["yb"]), (g["x4l"], g["yb"]), (g["x4l"], g["yg"]), (hw, g["yg"]), (hw, g["yb"]), (0, g["yb"])])
    Dl, Cl = R_(g["yD"]), L_(g["yC"]); Df = (Dl[0], Dl[1] + g["head"]); Cf = (Cl[0], Cl[1] + g["head"])
    head = lp([X(Dl, Cl), X(Dl, Cf), X(Df, Cf), X(Df, Cl)]); hc = X(Dl, Cl); hcen = [(a + b) / 2 for a, b in zip(X(Dl, Cl), X(Df, Cf))]
    leg1 = lp([(g["l1a"], hcen[1]), (g["l1b"], hcen[1]), (g["l1b"], g["l1y"]), (g["l1a"], g["l1y"])])
    top = thru(al, g["top"]); bot = thru(al, g["bot"]); back = thru(D + al, g["back"]); tail = thru(al, g["tail"])
    u1 = (math.cos(math.radians(al)), math.sin(math.radians(al))); u2 = (math.cos(math.radians(D + al)), math.sin(math.radians(D + al)))
    pre = [N, X(Dp, top)]; post = [X(back, V(g["xr"])), X(V(g["xr"]), tail), X(V(g["xl"]), tail), X(V(g["xl"]), bot), X(C, bot), K, (0, K[1]), (0, N[1])]
    if g["rs"] > 0:
        p1, p2, c, cw = fillet(top, back, g["rs"], u1, u2); P_ = pre + [p1]; segs = [line(r5(P_[i]), r5(P_[i + 1])) for i in range(len(P_) - 1)] + [seg(c, g["rs"], p1, p2, ccw=not cw)]
        Q_ = [p2] + post + [N]; segs += [line(r5(Q_[i]), r5(Q_[i + 1])) for i in range(len(Q_) - 1)]
        a0 = segs[len(P_) - 1]; pt = lambda a: [round(c[0] + g["rs"] * math.cos(math.radians(a)), 5), round(c[1] + g["rs"] * math.sin(math.radians(a)), 5)]
        segs[len(P_) - 2]["b"] = pt(a0["a0"]); segs[len(P_)]["a"] = pt(a0["a1"]); abd = chain(segs); fc = c
    else: abd = lp(pre + [X(top, back)] + post); fc = None
    W1, W2, W3 = (thru(q, (x, y)) for q, x, y in (g["w1"], g["w2"], g["w3"])); t1, t2 = thru(al, g["tip1"]), thru(al, g["tip2"]); El = L_(g["yE"])
    wing1 = lp([T, X(El, t1), X(W1, t1), X(W1, E)]); wing2 = lp([X(W2, E), X(W2, t2), X(W3, t2), X(W3, E)])
    return dict(body=body, head=head, leg1=leg1, abd=abd, wing1=wing1, wing2=wing2, fc=fc, lines=dict(E=E, C=C, B=B, Dp=Dp, Ap=Ap, Df=Df, Cf=Cf, top=top, bot=bot, back=back, tail=tail, W1=W1, W2=W2, W3=W3, t1=t1, t2=t2), pts=dict(T=T, N=N, K=K, J=J, R4=R4))
def spec_of(g):
    p = parts(g); L = p["lines"]; D = g["D"]; hw = g["w"] / 2
    tb = lambda d: "; ".join(f"{k} {v[0]:.3f}" for k, v in d.items())
    ln = lambda l, pa, pb, e=0.06: (lambda a, b: line(r5((a[0] - (b[0] - a[0]) * e, a[1] - (b[1] - a[1]) * e)), r5((b[0] + (b[0] - a[0]) * e, b[1] + (b[1] - a[1]) * e))))(pa, pb)
    x0, x1, y0, y1 = -0.762, g["xr"], -0.86, g["yb"]
    g1 = step("grid", "Frame and the body's axis",
        f"The box that holds the mark ({x1 - x0:.2f} x {y1 - y0:.2f} R, measured; no clean ratio: 1.08) and one upright: the centre line of the middle leg. The body and its three legs are mirror-symmetric about that line "
        f"(the whole insect is not: mirror IoU 0.48), so the drawing's origin is put on it. System chosen: a square MODULE of one thirteenth of the frame width = the stroke weight ({1.8 / 13:.4f} R; n = 13 picked before scoring from frame width / leg thickness = 13.1), with half modules, for every upright and level of legs, feet and front leg. "
        f"It is inside the guard (IoU 0.007 under the all-measured construction) and beats its neighbours 11, 12, 14, 15 and the other systems. The slanted rulings keep one measured slant and measured heights. Scores against the scan, one fixed pose (IoU): {tb(RESULTS)}. "
        f"Guard: at most 0.01 under the first. One scan pixel = {PX} R. The old snapped trace scored 0.971 / 0.16, but it was the scan's own outline (56 points).",
        [line([x0, y0], [x1, y0]), line([x1, y0], [x1, y1]), line([x1, y1], [x0, y1]), line([x0, y1], [x0, y0]), line([0, y0], [0, y1]), dot([0, 0])])
    u = 1.8 / 13
    g1b = step("grid", "Module: the frame width cut in thirteen",
        f"Ruler and compass: step thirteen equal openings along a slanted ray from the frame's lower-left corner, join the last mark to the lower-right corner, draw parallels - thirteen equal parts of {u:.4f} R, the thickness of one leg. "
        f"Counted from the body's axis the frame's sides fall at 5 1/2 modules to the left and 7 1/2 to the right (measured -0.762 and +1.039 R; the module gives {-5.5 * u:.3f} and {7.5 * u:+.3f}), so the half-module lines carry the legs. "
        f"Why thirteen: frame width / leg thickness = 1.80 / 0.137 = 13.1, decided before any position was compared.",
        [line(r5((x0 + k * u, y1)), r5((x0 + k * u, y1 + (0.07 if k % 13 == 0 else 0.04)))) for k in range(14)])
    ys = [g[k] for k in ("yE", "yC", "yB", "yD", "yA")]; ex = 0.62 * math.tan(math.radians(D))
    sl = [line([0, round(g[k], 5)], r5((0.62, g[k] + ex))) for k in ("yE", "yC", "yB")] + [line([0, round(g[k], 5)], r5((0.62, g[k] - ex))) for k in ("yD", "yA")] + [dot([0, round(v, 5)]) for v in ys]
    g2 = step("grid", "Body: five slanted rulings from the axis, then mirrored",
        f"All at ONE slant, {D:g} degrees from level (measured on eight long edges, 47.6-49.6; not 45 - tried on the same model, IoU: {tb(SLANT)}). Three fall away from the axis like a roof, from {g['yE']:+.3f}, {g['yC']:+.3f} and {g['yB']:+.3f} R; "
        f"two rise away from it like a V, from {g['yD']:+.3f} and {g['yA']:+.3f} R (measured heights; in the scan each left/right pair agrees within 0.02 R). Their crossings are every corner of the body: the roof, the two side notches, the peaks between the legs and the knees. "
        f"The slant is close to a rise of 9 on 8; the scan cannot tell that from 48.5 or from 6 on 5.",
        sl + [mirror_x(i) for i in sl])
    ug = [line(r5((x, g["yg"] - 0.06)), r5((x, g["yb"]))) for x in (hw, g["x4l"], g["x4r"])] + [line(r5((0, y)), r5((g["xfe"], y))) for y in (g["yg"], g["yf"], g["yb"])] + [line(r5((g["xfe"], g["yf"] - 0.05)), r5((g["xfe"], g["yb"])))]
    g3 = step("grid", "Legs and feet: uprights and levels, then mirrored",
        f"On the module u = {1.8 / 13:.4f} R (drawn as; measured values in brackets): middle leg on the axis, 1 u thick ({M['w']}); a gap of 1/2 u; the next leg from 1 to 2 u off the axis ({M['x4l']}-{M['x4r']}), so the leg pitch is 1 1/2 u; the foot reaches 3 u ({M['xfe']}). "
        f"Levels counted up from the ground line ({g['yb']:+.2f} R, measured): top of the foot 1 u ({M['yb'] - M['yf']:.3f} R measured), top of the gaps 3 1/2 u ({M['yb'] - M['yg']:.3f}). Every value is within 0.6 scan pixel of the measurement. One weight for legs and feet, one pitch.",
        ug + [mirror_x(i) for i in ug])
    hp = [g_["a"] for g_ in p["head"]["segs"]]
    g4 = step("grid", "Head: a lozenge on its corner, and the front leg",
        f"Two of the head's sides are body rulings carried on to the left (the V from {g['yD']:+.3f} and the roof from {g['yC']:+.3f}); the other two are parallels {g['head']:.2f} R away (measured 0.44 and 0.43: equal sides, about three stroke weights). "
        f"Because the slant is {D:g} and not 45 degrees the sides meet at {180 - 2 * D:g} and {2 * D:g} degrees: a lozenge, not a true square. The front leg on the module: uprights 3 and 4 u left of the axis (measured {M['l1b']} and {M['l1a']} R: it prints 0.148 thick, a little fatter than 1 u), ending 2 u above the ground (measured {M['yb'] - M['l1y']:.3f} R).",
        [ln(L["Df"], hp[1], hp[2], 0.12), ln(L["Cf"], hp[2], hp[3], 0.12), ln(None, hp[0], hp[1], 0.0), ln(None, hp[0], hp[3], 0.0), line(r5((g["l1a"], 0.15)), r5((g["l1a"], g["l1y"]))), line(r5((g["l1b"], 0.15)), r5((g["l1b"], g["l1y"]))), line(r5((g["l1a"] - 0.05, g["l1y"])), r5((g["l1b"] + 0.05, g["l1y"])))])
    A = p["abd"]["segs"]; al = g["alpha"]
    ab = [clip_seg(L["top"], 0.25, 1.1), clip_seg(L["bot"], 0.3, 1.1), clip_seg(L["tail"], 0.85, 1.1), ln(L["back"], X(L["top"], L["back"]), X(L["back"], V(g["xr"])), 0.25), line(r5((g["xr"], -0.1)), r5((g["xr"], 0.55))), line(r5((g["xl"], 0.25)), r5((g["xl"], 0.55)))]
    if p["fc"]: ab += [circle(p["fc"], g["rs"]), dot(r5(p["fc"]))]
    g5 = step("grid", "Abdomen: a slab tilted 4.9 degrees, one rounded shoulder",
        f"Top and bottom edges are parallel, both tilted {al:g} degrees (measured 4.9 and 4.9), {abs(L['bot'][1] - L['top'][1]):.3f} R apart. The back edge runs at {D + al:g} degrees - the body's slant turned by the same tilt (measured 53.7). "
        f"Two uprights make the hanging tip, {g['xr'] - g['xl']:.3f} R wide, cut off on the same tilt. The shoulder between top and back is rounded: a circle of radius {g['rs']:.3f} R tangent to both lines (centre {g['rs']:.3f} R from each). "
        f"Radius tried on the same model (IoU): {tb(RAD)} - the score does not decide between a sharp corner and a round one. The traced outline shows the corner cut over 3.6 scan pixels where the other corners lose 1, so it is drawn round, radius = one module; that radius is a choice, not a measurement.",
        ab)
    wg = [ln(L["W1"], X(L["W1"], L["E"]), X(L["W1"], L["t1"])), ln(L["W2"], X(L["W2"], L["E"]), X(L["W2"], L["t2"])), ln(L["W3"], X(L["W3"], L["E"]), X(L["W3"], L["t2"])), ln(L["t1"], X(thru(180 - D, (0, g["yE"])), L["t1"]), X(L["W1"], L["t1"]), 0.3), ln(L["t2"], X(L["W2"], L["t2"]), X(L["W3"], L["t2"]), 0.8)]
    g6 = step("grid", "Wings: three rulings fanned from the body's roof",
        f"The upper wing's top edge is already there: the left roof line of the body carried on upward. Three more rulings: {g['w1'][0]:g} degrees (underside of the upper wing), a parallel {abs(L['W1'][1] - L['W2'][1]):.3f} R below it "
        f"(top of the lower wing; the white gap is about 1.5 scan pixels) and {g['w3'][0]:g} degrees (underside of the lower wing). Both tips are cut on the abdomen's {al:g}-degree tilt (traced 2-10 degrees on edges 3-6 pixels long). All measured; the fan angles (8.6 and 3 degrees) match no kit angle.",
        wg)
    for st in (g2, g3): st["unit"] = len(st["items"]) // 2; st["repeat"] = {"mirror": 90}
    s1 = step("shape", "Half the body with its legs, then its mirror image",
        "Right half, one closed path of 13 straight edges: from the roof's top down the roof line to the side notch, on to the peak, back along the V to the knee, down the outer leg, round the foot, up the leg, across the gap, down and up the middle leg's half. Every corner is the crossing of two ruled lines. "
        "The left half is its mirror image. The tops of the two white gaps are drawn square; the scan shows them slightly pointed (one pixel).", [p["body"], mirror_x(p["body"])])
    s1["unit"] = 1; s1["repeat"] = {"mirror": 90}
    s2 = step("shape", "Head and front leg", "The head: the lozenge between its four rulings (it overlaps the body's left notch, as in the print). The front leg: a bar from inside the head down to its foot line.", [p["head"], p["leg1"]])
    s3 = step("shape", "Abdomen", "From the body's right notch up the V line to the tilted top edge, along it, round the shoulder arc (tangent at both ends), down the back edge, the upright, round the hanging tip, back along the tilted underside and up the roof line to the peak. Small corners rounded by blur in the scan are drawn sharp.", [p["abd"]])
    s4 = step("shape", "Wings", "Upper wing: between the roof line and the first fan ruling, from the body to the tilted tip cut. Lower wing: between the parallel and the third ruling. Both start on the body's right roof line.", [p["wing1"], p["wing2"]])
    sp = meta(ID, [436, 136, 516, 210], 12, "Insect (Deffke)", "pictorial, straight-edged; body mirrored on its axis", 1, {}, [g1, g1b, g2, g3, g4, g5, g6, s1, s2, s3, s4])
    a, l, t = count(sp)
    sp["params"] = dict(kind="straight lines on ruled lines + one tangent arc (DESIGN-RULES rebuild by fixer3)", system="module n = 13 (= stroke weight) with half modules for uprights and levels; slanted rulings measured", passed_guard=True, measured_numbers=24, pose=",".join(str(v) for v in POSE), scan_pixel_R=PX,
                        body_axis_x_in_scan_R=-AX, geometry={k: (list(v) if isinstance(v, tuple) else v) for k, v in g.items()}, arcs=a, lines=l, traced_points=t,
                        before="7 steps, 1 polygon of 56 points, 35 measured rulings in 5 directions; IoU 0.9712 edge 0.161 (circular)", scores=RESULTS, slant=SLANT, shoulder_radius=RAD, mirror_iou_whole_mark=0.48)
    return sp
def clip_seg(l, xa, xb): return line(r5(X(l, V(xa))), r5(X(l, V(xb))))
def build(system="module 13", **kw): return spec_of(geo(system, **kw))
if __name__ == "__main__":
    if os.environ.get("SYS") == "all":
        sp = build(None); dx, dy, i = best_shift(sp, SCAN, 0, rng=5, c0=(-38, 0)); print("best shift", dx, dy, i); pose = (1, 0, dx, dy)
        for t_ in (-1, -0.5, 0.5, 1): print("tilt", t_, score(sp, SCAN, (1, t_, dx, dy)))
        print("drawn", score(sp, SCAN, pose))
        for k in list(system_sets()) + ["module 13", "module 11"]: print(repr(k), score(build(k), SCAN, pose))
        for k, q in (("48.5", 48.5), ("45", 45), ("9 on 8", math.degrees(math.atan2(9, 8))), ("6 on 5", math.degrees(math.atan2(6, 5))), ("54", 54)): print("slant", k, score(build(D=q), SCAN, pose))
        for r in (0, 0.07, 0.137, 0.2): print("rs", r, score(build(rs=r), SCAN, pose))
    else: finalize(build(), "shapes/p026/p026-12.json", SCAN, POSE)
