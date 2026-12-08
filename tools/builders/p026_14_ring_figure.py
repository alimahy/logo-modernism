"""Book p.26, mark 14 (right column, Wilhelm Deffke, 1920s): a straight-edged figure (head, shoulder block, arms, legs on feet) in a ring.
pages/p013.jpeg crop 436,330,516,414 (builderB's prep, window 301, INK=0.5; the ring itself normalised the scan - not re-run).
Rebuilt 2026-12-06 by fixer3 under agents/DESIGN-RULES.md: the snapped trace of the figure (1 polygon, 27 points, 18 measured rulings, not symmetric)
is replaced by HALF a figure made of straight lines on ruled lines, mirrored across the upright axis. Ring = two circles on one centre.

ONE SCAN PIXEL = 0.029 R = 6.4 px of the 512 px frame (ring 68 px across, figure 40 px).

DESIGNER LOGIC READ FROM THE TRACE (scratch run m14)
- mirror symmetry: the traced figure flipped onto itself scores IoU 0.950 about x = +0.025 R, and its vertices pair up left/right about +0.022 R (0.017-0.027), under one scan pixel; the ring's inner contour is off-centre by the same
  0.019 R, the outer contour by 0. Built on one centre and one axis; the pose carries the shift.
- the figure fills a SQUARE: 1.152 wide x 1.150 high (R units), half side H = 0.576.
- the legs are two crossing straight bars (an X): the inner edge of each leg runs on through the crotch point and comes out as the slanted side of the white notch
  under the opposite arm (same ruling within 0.001 R). One bar width 0.183 R (head 0.186 wide, feet 0.18-0.19 thick, arms 0.159 thick).
- measured, as fractions of the square's side (x from the axis, y from the top): x 0.081 0.169 0.330 (0.5 = side); y 0.150 0.377 0.515 0.840; crotch 0.629;
  leg bar measured along a level line 0.186; slope of the legs 58.5 degrees (traced edges 58.1-58.4 / 120.8-122.3; a 17 px edge is good to +-3 degrees).

MODULE CHOSEN BEFORE SCORING (DESIGN-RULES 8): square side / head width = 1.152 / 0.186 = 6.2 -> n = 6, half modules allowed = twelfths of the side.
SYSTEMS, NAMED BEFORE SCORING. Each replaces the nine fractions by the nearest value of its own set; H, the ring and the slope stay as in FREE.
  FREE measured values (the guard's baseline) | S1 eighths k/8 | S2 = S3 thirds, sixths and their halves k/12 (the module n = 6) | S4 root-2 | S5 root-3 | S6 golden
  CONTROLS of similar density: tenths k/10, fourteenths k/14.
Slope, tested apart on FREE: measured 58.5 | 60 (kit angle) | rise 5 on 3 (59.04) | rise 3 on 2 (56.31) | 54 (pentagon) | 45.
Inner ring radius, tested apart on FREE: measured 0.856 | 6/7 | 5/6 | 7/8 | root3/2.
RESULT (SYS=all, fixed pose 1, 0, 3.5, 0): free 0.917 / 0.47 | golden 0.895 | fourteenths CONTROL 0.889 | twelfths (module 6) 0.868 | root-2 0.865 | root-3 0.851 |
tenths CONTROL 0.847 | eighths 0.837. None within the guard (0.01); the best set (golden, the richest set) is matched by a control, so the scan cannot tell the systems apart.
GUARD FAILED for the divisions -> the figure keeps its measured rulings (11 numbers for the half). Two tidy values DO pass the guard and are drawn, worded 'drawn as':
the three uprights on 1, 2, 4 twelfths of the square (0.9152 with them, 0.9150 without), leg slope 60 degrees (0.9159 against 0.9166; rise 5 on 3 scores 0.9165, 3 on 2 0.9158, 54 fails 0.908, 45 fails 0.866) and inner radius 6/7 (0.9156; 5/6 0.882, 7/8 0.861, root3/2 0.891 fail)."""
import math, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixer3_common import *
ID = "p026-14"; SCAN = scan_path(ID); PX = 0.029
MEAS = dict(H=0.576, top=-0.700, x=(0.081, 0.169, 0.330), y=(0.150, 0.377, 0.515, 0.840), crotch=0.629, legw=0.186, slope=58.5, ri=0.856)
r2, r3, ph = math.sqrt(2), math.sqrt(3), (math.sqrt(5) - 1) / 2
SETS = {"S1 eighths": [k / 8 for k in range(9)], "S2 twelfths (module 6)": [k / 12 for k in range(13)],
        "S4 root-2": sorted([0, 1, .5, 1 / r2, r2 - 1, 1 - 1 / r2, (1 - 1 / r2) / 2, (r2 - 1) / 2, 1 / (2 * r2), .5 + 1 / (2 * r2), 2 - r2, (2 - r2) / 2 + .5, 0.0858]),
        "S5 root-3": sorted([0, 1, .5, 1 / r3, r3 / 2, 1 / (2 * r3), 1 - r3 / 2, 1 - 1 / r3, 1 - 1 / (2 * r3), (1 - r3 / 2) / 2, 1 / (4 * r3), r3 / 4, r3 - 1, 2 - r3 + 0.5]),
        "S6 golden": sorted([0, 1, .5, ph, ph ** 2, ph ** 3, ph ** 4, ph ** 5, 1 - ph ** 3, 1 - ph ** 4, 1 - ph ** 5, ph / 2, ph ** 2 / 2, 1 / math.sqrt(5), .5 + ph ** 3 / 2]),
        "tenths (control)": [k / 10 for k in range(11)], "fourteenths (control)": [k / 14 for k in range(15)]}
POSE = (1, 0, 3.5, 0.0)
RESULTS = {"free, measured slope and ring": (0.9166, 0.466), "golden": (0.8954, 0.637), "fourteenths (control)": (0.8885, 0.708), "twelfths = module of six": (0.8683, 0.872), "root-2": (0.865, 0.919), "root-3": (0.8509, 0.964), "tenths (control)": (0.8474, 1.059), "eighths": (0.8366, 1.151)}
SLOPES = {"58.5 measured": (0.9166,), "60": (0.9159,), "rise 5 on 3": (0.9165,), "rise 3 on 2": (0.9158,), "54": (0.9075,), "45": (0.8656,)}; RINGS = {"0.856 measured": (0.9166,), "6/7": (0.9156,), "5/6": (0.8817,), "7/8": (0.861,), "root3/2": (0.8907,)}
DRAWN = dict(slope=60.0, ri=6 / 7, x=[1 / 12, 2 / 12, 4 / 12])
def geo(name, slope=None, ri=None, x=None):
    g = json.loads(json.dumps(MEAS))
    if name != "free":
        near = lambda v: min(SETS[name], key=lambda c: abs(c - v))
        g["x"] = [near(v) for v in g["x"]]; g["y"] = [near(v) for v in g["y"]]; g["crotch"] = near(g["crotch"]); g["legw"] = near(g["legw"])
    if slope: g["slope"] = slope
    if ri: g["ri"] = ri
    if x: g["x"] = list(x)
    return g
def half(g):
    """right half of the figure, clockwise from the top of the axis; every corner is a crossing of two ruled lines"""
    H = g["H"]; S = 2 * H; t = g["top"]; h1, h2, h3 = (f * S for f in g["x"]); y1, y2, y3, y4 = (t + f * S for f in g["y"]); y5 = t + S; yc = t + g["crotch"] * S; q = g["slope"]
    inner = thru(q, (0, yc)); outer = thru(q, (g["legw"] * S, yc)); other = thru(180 - q, (0, yc))       # leg bar edges; the opposite leg's inner edge carried on
    pts = [(0, t), (h1, t), (h1, y1), (h3, y1), (h3, y2), (H, y2), (H, y3), (h2, y3), X(V(h2), other), X(other, outer), X(outer, Hz(y4)), (H, y4), (H, y5), X(inner, Hz(y5)), (0, yc)]
    return lp(pts), dict(H=H, S=S, t=t, hx=(h1, h2, h3), ys=(y1, y2, y3, y4, y5), yc=yc, inner=inner, outer=outer, other=other, pts=pts)
def build(name="free", slope=None, ri=None, drawn=False):
    xs = DRAWN["x"] if drawn else None
    if drawn: slope, ri = DRAWN["slope"], DRAWN["ri"]
    g = geo(name, slope, ri, xs); hp, d = half(g); H, S, t = d["H"], d["S"], d["t"]; h1, h2, h3 = d["hx"]; y1, y2, y3, y4, y5 = d["ys"]; yc = d["yc"]; RI = g["ri"]; m = S / 12
    tab = "; ".join(f"{k} {v[0]:.3f} / {v[1]:.2f}" for k, v in RESULTS.items()); stab = "; ".join(f"{k} {v[0]:.3f}" for k, v in SLOPES.items()); rtab = "; ".join(f"{k} {v[0]:.3f}" for k, v in RINGS.items())
    g1 = step("grid", "Ring: two circles on one centre, and the upright axis",
        f"Frame circle R = 1 and a second circle from the same centre, radius drawn as 6/7 = {RI:.3f} R (measured 0.856; ring weight 1/7 R = {(1 - RI) / PX:.1f} scan pixels). Inner radius tried on the same model (IoU): {rtab} - 6/7 is within the guard of the measured value, the others are not. In the scan the inner edge sits 0.02 R right of the outer one (under one pixel); the model is concentric. "
        f"The upright centre line is the figure's mirror axis. System chosen for the figure: NONE passed the guard - it is a free construction of straight lines, half a figure mirrored, inside a square; only the uprights sit on a division (1, 2, 4, 6 twelfths of the square's side, inside the guard), the levels and the legs are measured (8 measured numbers for the half). Five systems and two controls were tried on all nine positions; each swaps the measured positions for the nearest value of its own set. "
        f"Scored against the scan at one fixed pose (IoU / edge % R): {tab}. Guard: IoU at most 0.01 under 'free'. The best set (golden, the set with the most values to choose from) is matched by the fourteenths control, so the scan cannot tell these systems apart. One scan pixel = {PX} R. The old trace (27 points, not symmetric) scored 0.921 / 0.46.",
        [circle([0, 0], 1), circle([0, 0], RI), line([0, -1.08], [0, 1.08]), dot([0, 0])])
    g2 = step("grid", "The figure's square, cut in six",
        f"The figure fills a square of side {S:.3f} R (measured {S:.3f} wide x 1.150 high), top edge {-t:.3f} R above the centre, so it stands {-(t + H):.3f} R high in the ring. "
        f"The side divided in six (step six equal compass openings along a slanted ray, join the last to the corner, draw parallels) gives a module of {S / 6:.3f} R - the head is one module wide (measured 0.186 against {S / 6:.3f}). "
        f"A reading: with half modules ({m:.3f} R) the uprights of the next step sit at 1, 2, 4 and 6 half modules from the axis, all within half a scan pixel, and with them on the module the score is unchanged (0.9152) - so the uprights are DRAWN on it; the level lines and the crotch do not land on it (IoU 0.868 against 0.917 with everything on twelfths) and stay measured.",
        [lp([(-H, t), (H, t), (H, t + S), (-H, t + S)], fill=None)["segs"][k] for k in range(4)] + [line(r5((-H + k * S / 6, t)), r5((-H + k * S / 6, t - 0.04))) for k in range(1, 6)])
    g3 = step("grid", "Uprights of half the figure",
        f"Three uprights right of the axis at 1, 2 and 4 half modules = {h1:.3f}, {h2:.3f}, {h3:.3f} R (measured 0.093, 0.195, 0.380): the side of the head, the notch under the arm, the side of the shoulder block. The square's own side closes the arm and the foot.",
        [line(r5((x, t)), r5((x, t + S))) for x in (h1, h2, h3)] + [line(r5((-x, t)), r5((-x, t + S))) for x in (h1, h2, h3)])
    g4 = step("grid", "Level lines",
        f"Four level lines at {', '.join(f'{v:+.3f}' for v in (y1, y2, y3, y4))} R (measured): under the head, top of the arms, underside of the arms, top of the feet. From the top of the square that is "
        f"{', '.join(f'{(v - t) / m:.1f}' for v in (y1, y2, y3, y4))} half modules - only the last is a clean whole number within the scan's grain.",
        [line(r5((-H, v)), r5((H, v))) for v in (y1, y2, y3, y4)])
    ext = lambda l, ya, yb: line(r5(X(l, Hz(ya))), r5(X(l, Hz(yb))))
    lg = [dot(r5((0, yc))), ext(d["inner"], y2, y5), ext(d["outer"], y2, y5)]
    g5 = step("grid", "Legs: two crossing bars",
        f"The legs are an X of two straight bars. Rule: the inner edge of each leg runs on through the crotch point on the axis ({yc:+.3f} R, measured) and its far end is the slanted side of the notch under the opposite arm - one ruling serves both. "
        f"The second edge is parallel, {g['legw'] * S:.3f} R to the side along a level line (bar {g['legw'] * S * math.sin(math.radians(g['slope'])):.3f} R thick, measured; the head is 0.186 wide). "
        f"Slope drawn as {g['slope']:g} degrees (set-square angle; measured 58.5). Tried on the same model (IoU): {stab}. A leg edge is 17 scan pixels long, good to about 3 degrees: the scan cannot tell 60 from a rise of 5 on 3 or 3 on 2; it does rule out 54 and 45.",
        lg + [mirror_x(i) for i in lg])
    for st in (g3, g5): st["unit"] = len(st["items"]) // 2; st["repeat"] = {"mirror": 90}
    s1 = step("shape", "Ring", "Solid between the two circles.", [ink(circle([0, 0], 1)), paper(circle([0, 0], RI))])
    s2 = step("shape", "Half the figure, then its mirror image",
        "Right half, one closed path of 15 straight edges, every corner the crossing of two ruled lines: down from the top of the axis - head, shoulder block, arm, up into the notch, down the leg's outer edge, foot, back up the leg's inner edge to the crotch and up the axis. "
        "The left half is its mirror image. No traced point is left.", [hp, mirror_x(hp)])
    s2["unit"] = 1; s2["repeat"] = {"mirror": 90}
    prm = dict(kind="ring + mirrored straight-line figure (DESIGN-RULES rebuild by fixer3)", system="none within the guard; free construction drawn" if name == "free" else name, best_system="module n = 6 with half modules (twelfths of the figure's square)", passed_guard=False, drawn_as=dict(leg_slope_deg=60, inner_radius="6/7", uprights="1, 2, 4, 6 twelfths of the square"), figure_flip_iou=0.950,
               pose=",".join(str(v) for v in POSE), scan_pixel_R=PX, geometry=g, lines=2 * len(hp["segs"]), arcs=2, traced_points=0, mirror_axis_offset_R=0.022,
               before="8 steps, ring + 1 polygon of 27 points, 18 measured rulings; IoU 0.9208 edge 0.459 (circular)", scores={k: dict(iou=v[0], edge_pct=v[1]) for k, v in RESULTS.items()}, slopes=SLOPES, inner_radius=RINGS)
    return meta(ID, [436, 330, 516, 414], 14, "Figure in a ring (Deffke)", "ring + figure on a square", 1, prm, [g1, g2, g3, g4, g5, s1, s2])
if __name__ == "__main__":
    if os.environ.get("SYS") == "all":
        sp = build("free"); dx, dy, _ = best_shift(sp, SCAN, 0); print("best shift for free", dx, dy); pose = (1, 0, dx, dy)
        for k in ["free"] + list(SETS): print(repr(k), score(build(k), SCAN, pose), {a: [round(v, 4) for v in (b if isinstance(b, list) else [b])] for a, b in geo(k).items() if a in ("x", "y", "crotch", "legw")})
        for k, q in (("58.5", 58.5), ("60", 60), ("5 on 3", math.degrees(math.atan2(5, 3))), ("3 on 2", math.degrees(math.atan2(3, 2))), ("54", 54), ("45", 45)): print("slope", k, score(build("free", slope=q), SCAN, pose))
        for k, v in (("0.856", .856), ("6/7", 6 / 7), ("5/6", 5 / 6), ("7/8", 7 / 8), ("root3/2", r3 / 2)): print("ri", k, score(build("free", ri=v), SCAN, pose))
    else: finalize(build(os.environ.get("SYS") or "free", drawn=not os.environ.get("SYS")), "shapes/p026/p026-14.json", SCAN, POSE)
