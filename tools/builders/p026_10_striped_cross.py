"""Book p.26, mark 10 (middle column, Johannes Molzahn, 1920s): a solid bar crossed by a band of upright stripes, all inside a regular hexagon.
pages/p013.jpeg crop 330,474,408,560 (builderB's prep, window 301, INK=0.5, ASPECT 1.0334,171.04 borrowed from the ring of p026-14 - not re-run).
Rebuilt 2026-12-06 by fixer3 under agents/DESIGN-RULES.md: the snapped trace (3 polygons, 47 points, 27 measured ruling offsets) is replaced
by closed paths of straight lines that all lie on ruled lines of ONE lattice. No curve in this mark, so no arcs.

ONE SCAN PIXEL = 0.028 R = 6 px of the 512 px frame (mark about 72 px across).

DESIGNER LOGIC READ FROM THE TRACE (scratch run m10: builderB_common.snap_trace without |offset| pooling)
- three ruling directions only: upright, and the two slopes 30 degrees either side of level (an isometric lattice).
- the outermost rulings of the two slopes sit at 0.861 R, the uprights at 0.847 R: a regular hexagon with corners on the circle R = 1
  (side-to-centre distance a = root3/2 = 0.866). The uprights are 1.6 % short: builderB's borrowed ASPECT (1.5-2 % in this column), not bent into the model.
- the bar runs corner to corner on one slope, 0.254 R wide (edges at +-0.127), its ends cut by the hexagon.
- the upright stripes: right-hand edges at 0.118-0.127, 0.482-0.491, 0.831-0.847, left-hand edges at 0.215-0.237 and 0.594-0.609.
  So ONE pitch, ink about twice the gap, and the last stripe ends on the hexagon side.
- half-turn symmetry (best half-turn IoU of the scan with itself 0.965); no mirror. So: bar whole, one stripe group, repeat x2.

MODULE CHOSEN BEFORE SCORING (DESIGN-RULES 8): hexagon width across the sides / bar width = 1.722 / 0.254 = 6.8 -> n = 7:
unit u = a / 7 = 0.1237 R. Reading: bar half-width u; stripe edges at 1, 2, 4, 5, 7 u (ink 2 u, gap 1 u, pitch 3 u);
band edge on the other slope at 1 u, the edge that cuts the foot of the middle stripe at 2 u, foot strip under the outer gap 1/2 u.

SYSTEMS, NAMED BEFORE SCORING - each gives the four stripe edges (e1, e2, e4, e5) as fractions of a; bar half-width = band edge = e1, cut = e2, foot strip = e1/2:
  measured fractions 0.147 0.262 0.570 0.698
  FREE     measured values, 8 numbers (a 0.861, e 0.127 0.226 0.491 0.601, band 0.111, cut 0.256, foot 0.064)   <- the guard's baseline
  S1 halves/quarters/eighths 1/8 1/4 5/8 3/4 | S2 thirds/sixths 1/6 1/3 1/2 2/3 | S3 module n = 7: 1/7 2/7 4/7 5/7
  S4 root-2 0.1464 0.2929 0.5858 0.7071 | S5 root-3 0.1340 0.2887 0.5774 0.7113 | S6 golden 0.1459 0.2361 0.6180 0.7639
  S7 ninths (CONTROL) 1/9 2/9 5/9 6/9
RESULT (SYS=all, fixed pose 1, 0.77, 0.5, 0): free 0.941 / 0.35 | S3 module-7 0.898 / 0.70 | S4 root-2 0.887 | S5 root-3 0.870 | S6 golden 0.858 | S1 eighths 0.824 |
S7 ninths control 0.765 | S2 thirds 0.749.  The module of sevenths is the best system and far above the control, and every measured edge is within one scan
pixel of it - but it is 0.043 IoU below the free construction, OUTSIDE the guard (0.01). Diagnosis (scratch d10.py): with the 1.6 % stretch taken out S3 is 0.917
against 0.928-0.941; the rest is the white gaps, 0.10-0.11 R in the scan against 1 u = 0.124 (a 3.5 px white gap between blacks loses about a pixel to blur/ink spread).
So the sevenths fail the guard. SECOND TEST (after the advisor's review; the designer logic without the module): regular hexagon in the circle (a = root3/2), ONE bar width w (measured 0.254),
EQUAL PITCH = (a - w/2) / 2 so that the stripes' right-hand edges sit at w/2, half way, and on the hexagon side; white gap measured (0.1016); band edge measured (0.111); cut = w; foot strip = w/4.
Three measured numbers. Scores 0.934 / 0.39: INSIDE the guard (0.0068 under free, edge 0.04 higher) -> THIS IS DRAWN. With the band edge = w/2 too it scores 0.923 (outside); with gap = w/2 0.896 (outside).
The sevenths remain a reading of the same drawing with the gap rounded up to one unit."""
import math, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixer3_common import *
ID = "p026-10"; SCAN = scan_path(ID); A0 = math.sqrt(3) / 2; PX = 0.028
SYSTEMS = {
 "free": dict(a=0.861, e=(0.127, 0.226, 0.491, 0.601), band=0.111, cut=0.256, foot=0.064),
 "S1 eighths": (1 / 8, 1 / 4, 5 / 8, 3 / 4), "S2 thirds": (1 / 6, 1 / 3, 1 / 2, 2 / 3), "S3 module 7": (1 / 7, 2 / 7, 4 / 7, 5 / 7),
 "S4 root-2": (0.1464, 0.2929, 0.5858, 0.7071), "S5 root-3": (0.1340, 0.2887, 0.5774, 0.7113), "S6 golden": (0.1459, 0.2361, 0.6180, 0.7639),
 "S7 ninths (control)": (1 / 9, 2 / 9, 5 / 9, 6 / 9),
 "equal pitch": dict(a=A0, e=(0.127, 0.127 + 0.1016, 0.127 + (A0 - 0.127) / 2, 0.127 + (A0 - 0.127) / 2 + 0.1016), band=0.111, cut=0.254, foot=0.0635)}
W2, GAP, BAND = 0.127, 0.1016, 0.111      # the three measured numbers of the drawn construction
POSE = (1, 0.77, 0.5, 0.0)          # tilt: snap_trace (median of the long edges); centre: best_shift on the chosen model, measured once
RESULTS = {}
def geo(name):
    s = SYSTEMS[name]
    if isinstance(s, dict): return dict(s)
    return dict(a=A0, e=tuple(f * A0 for f in s), band=s[0] * A0, cut=s[1] * A0, foot=s[0] * A0 / 2)
def shapes(g):
    a = g["a"]; e1, e2, e4, e5 = g["e"]; top = Ln(30, -a); tl = Ln(150, a); br = Ln(150, -a)
    bar = lp([X(Ln(30, -e1), tl), X(Ln(30, -e1), V(a)), X(V(a), Ln(30, a)) if False else (a, a / math.sqrt(3)), X(Ln(30, e1), br), X(Ln(30, e1), V(-a)), (-a, -a / math.sqrt(3))])
    s1 = lp([X(V(-e1), tl), X(tl, top), X(V(e1), top), X(V(e1), Ln(150, g["cut"])), X(V(-e1), Ln(150, g["cut"]))])
    comb = lp([X(V(e2), top), X(V(e4), top), X(V(e4), Ln(150, -g["foot"])), X(V(e5), Ln(150, -g["foot"])), X(V(e5), top), (a, -a / math.sqrt(3)),
               X(V(a), Ln(150, -g["band"])), X(V(e2), Ln(150, -g["band"]))])
    return bar, [s1, comb]
def build(name="equal pitch"):
    g = geo(name); a = g["a"]; bar, unit = shapes(g); e1, e2, e4, e5 = g["e"]; u = a / 7; mod = name.startswith("S3")
    T = RESULTS
    tab = "; ".join(f"{k} {v[0]:.3f} / {v[1]:.2f}" for k, v in T.items()) if T else "(not scored yet)"
    hexv = [P(1, -90 + 60 * k) for k in range(6)]
    g1 = step("grid", "Frame circle, centre, upright axis",
        f"The frame is a circle R = 1 round the whole mark, with its centre and the upright centre line. System chosen: a regular hexagon in the circle, three ruling directions, ONE bar width and ONE stripe pitch - straight lines only, three measured numbers (bar width {2 * W2:.3f} R, white gap {GAP:.4f} R, band edge {BAND:.3f} R). "
        f"It is inside the guard (IoU 0.007 under the version with all eight edges measured). Also tried: a module of one seventh of the hexagon's side-to-centre distance (u = {u:.4f} R; n = 7 picked before scoring from hexagon width / bar width = 6.8) - bar 2 u, stripes 2 u, gaps 1 u, pitch 3 u. It puts every edge within one scan pixel and beats the control (ninths) by far, "
        f"but scores 0.043 IoU under the all-measured version (guard: 0.01), mostly because the white gaps print 0.10 R wide, not 0.124. So the sevenths are shown as a reading, not used for the ink. Seven division systems tried, scored against the scan at one fixed pose (IoU / edge % R): {tab}. "
        f"The old snapped trace scored 0.930 / 0.41 with 27 measured numbers; that score was circular (the trace came from the same scan). "
        f"One scan pixel = {PX} R. The scan is about 1.6 % taller than wide (builderB borrowed the aspect correction from another mark); the model is kept regular and that stretch is left in the score.",
        [circle([0, 0], 1), line([0, -1.08], [0, 1.08]), dot([0, 0])])
    ticks = [arc(hexv[k], 1, ang_of(hexv[(k + 1) % 6], hexv[k]) - 7, ang_of(hexv[(k + 1) % 6], hexv[k]) + 7) for k in range(5)]
    g2 = step("grid", "Hexagon: the radius stepped six times round the circle",
        "Compass kept at R: from the top point, step round the circle - six steps come back to the start. Joining the marks gives the regular hexagon, corner up; its sides are root3/2 = 0.866 R from the centre. "
        "The three corner-to-corner lines are the centre lines of the three bar directions: upright, and 30 degrees either side of level. Measured in the scan: sloping sides 0.861 R from the centre, upright sides 0.847 R (the 1.6 % stretch).",
        ticks + [line(hexv[k], hexv[(k + 1) % 6]) for k in range(6)] + [line(hexv[k], hexv[k + 3]) for k in range(3)])
    ray = [(k * 0.16 * math.cos(math.radians(40)), k * 0.16 * math.sin(math.radians(40))) for k in range(8)]; drv = (a - ray[7][0], -ray[7][1])
    par = [line(r5(ray[k]), r5((k * u, 0))) for k in range(1, 8)]
    g3 = step("grid", "Module: the side-to-centre distance cut in seven (a reading)",
        f"Ruler and compass: on a slanted ray from the centre step seven equal compass openings; join the seventh mark to the middle of the hexagon's right side; parallels through the other marks cut the level line in seven equal parts. "
        f"u = a / 7 = {u:.4f} R = {u / PX:.1f} scan pixels. Why seven: the hexagon is 6.8 bar-widths wide, so the bar reads as 2 u and the hexagon as 14 u. The rulings of the next steps are NOT drawn on these units but by the bar-width-and-pitch rule; each lies within one scan pixel (0.028 R) of a whole or half unit.",
        [line([0, 0], r5(ray[7])), line([0, 0], r5((a, 0)))] + par + [dot(r5((k * u, 0))) for k in range(1, 8)])
    g4 = step("grid", "Bar: two rulings either side of the corner-to-corner line",
        f"Parallel to the corner-to-corner line that falls to the right, {e1:.3f} R each side (measured; 1 u = {u:.3f}): the bar is {2 * e1:.3f} R wide. This one width is used again for every stripe.",
        [clip_line(Ln(30, -e1), 0.95), clip_line(Ln(30, e1), 0.95)])
    ug = [clip_line(V(x), 1.0) for x in (-e1, e1, e2, e4, e5)]; ug = [line([l["a"][0], -1.02], [l["a"][0], 0.1]) for l in ug]
    g5 = step("grid", "Upright rulings of the stripes",
        f"Rule: the middle stripe is the bar's width, centred; the distance from its right edge to the hexagon's side is halved (two equal arcs, join the crossings) - that is the pitch, {(a - e1) / 2:.3f} R. Each further stripe starts one measured white gap ({GAP:.4f} R) after the last. "
        f"Uprights at {', '.join(f'{v:+.3f}' for v in (-e1, e1, e2, e4, e5))} R; measured in the scan -0.137 +0.118 +0.215 +0.482 +0.594 above and 0.137 0.237 0.500 0.609 below (the scan is 1.6 % narrow). The hexagon's own side closes the last stripe. "
        f"Reading: -1, +1, +2, +4, +5 u = {', '.join(f'{k * u:+.3f}' for k in (-1, 1, 2, 4, 5))} R, side at 7 u - ink 2 u, gap 1 u, one pitch of 3 u, every stripe as wide as the bar. "
        f"As drawn: pitch {e4 - e1:.3f} R; ink {2 * e1:.3f}, {e4 - e2:.3f}, {a - e5:.3f}; gaps {e2 - e1:.3f}, {e5 - e4:.3f} (about one scan pixel narrower than 1 u, which is why the sevenths fail the guard).",
        ug + [rot_item(l, 180) for l in ug])
    sl = [clip_line(Ln(150, g["cut"]), 0.8), clip_line(Ln(150, -g["foot"]), 0.95), clip_line(Ln(150, -g["band"]), 0.95)]
    g6 = step("grid", "Rulings on the other slope: where the stripes are cut",
        f"Three parallels to the second sloping centre line: {g['cut']:.3f} R above it (cuts the foot of the middle stripe), {g['foot']:.3f} R below it (top of the foot strip that joins the two outer stripes) "
        f"and {g['band']:.3f} R below it (the band's lower edge, measured). Rule: the first is one bar width (measured 0.256), so it meets the bar's edge exactly at the middle stripe's left corner; the second is a quarter of the bar width (measured 0.064). Reading: 2 u, 1/2 u and 1 u = {2 * u:.3f}, {u / 2:.3f}, {u:.3f} - with those values the cut meets the bar's edge exactly at the middle stripe's left corner, and the band's edge meets it exactly on the upright 2 u. "
        f"The half unit is the weakest reading: 0.06 R is two scan pixels.",
        sl + [rot_item(l, 180) for l in sl])
    for st in (g5, g6): st["unit"] = len(st["items"]) // 2; st["repeat"] = {"n": 2}
    s1 = step("shape", "Bar", "The solid bar: between its two rulings, from corner to corner of the hexagon; each end is cut by the two hexagon sides that meet at that corner. Six straight edges, all on ruled lines.", [bar])
    s2 = step("shape", "Stripe group, then its half turn",
        "Upper group. Middle stripe: from the hexagon's top corner down between its two uprights to the sloping cut. Then one piece: two stripes under the hexagon's upper-right side, joined along the band's lower edge by the foot strip. "
        "Every corner is the crossing of two ruled lines; no traced point is left. The lower group is the same piece turned half round the centre. Not modelled: a one-pixel bridge the scan shows across the mouth of each white gap (blur or a hairline - the scan cannot tell).",
        unit + [rot_item(it, 180) for it in unit])
    s2["unit"] = 2; s2["repeat"] = {"n": 2}
    arcs, lines, pts = 0, sum(len(it["segs"]) for it in [bar] + unit * 2), 0
    prm = dict(kind="geometric: straight lines on an isometric lattice (DESIGN-RULES rebuild by fixer3)", system='regular hexagon, one bar width, equal stripe pitch (3 measured numbers)', reading='module n = 7 (outside the guard)', passed_guard=True, measured_numbers=3, module_n=7, unit_R=round(u, 5), pose=",".join(str(v) for v in POSE), scan_pixel_R=PX,
               geometry={k: (list(v) if isinstance(v, tuple) else v) for k, v in g.items()}, lines=lines, arcs=0, traced_points=0, before="5 steps, 3 polygons, 47 points, 27 measured ruling offsets; IoU 0.9297 edge 0.409 (circular)",
               scores={k: dict(iou=v[0], edge_pct=v[1]) for k, v in RESULTS.items()}, half_turn_iou_of_scan=0.965, stretch_note="scan 1.6 % taller than wide (borrowed ASPECT); model kept regular")
    return meta(ID, [330, 474, 408, 560], 10, "Bar crossed by a striped band (Molzahn)", "bars on a 60 degree lattice in a hexagon", 2, prm, [g1, g2, g3, g4, g5, g6, s1, s2])
RESULTS = {'all eight values measured': (0.9408, 0.35), 'one bar width + equal pitch, 3 measured numbers (drawn)': (0.934, 0.393), 'module of sevenths': (0.8982, 0.70), 'root-2': (0.8868, 0.804), 'root-3': (0.8704, 0.905), 'golden': (0.8575, 1.133), 'eighths': (0.8241, 1.38), 'ninths (control)': (0.765, 1.912), 'thirds': (0.7494, 2.108)}
if __name__ == "__main__":
    if os.environ.get("SYS") == "all":
        RESULTS = {}
        sp = build("free"); dx, dy, _ = best_shift(sp, SCAN, POSE[1]); print("best shift for free", dx, dy); pose = (1, POSE[1], dx, dy)
        for k in SYSTEMS: print(k, score(build(k), SCAN, pose), "own best shift", best_shift(build(k), SCAN, POSE[1], rng=3, c0=(dx, dy)))
    else:
        finalize(build(os.environ.get("SYS") or "equal pitch"), "shapes/p026/p026-10.json", SCAN, POSE)
