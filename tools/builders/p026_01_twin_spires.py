"""Book p.26, mark 1 (left column, top) - twin spires over a bar and a wave, Karl Schulpig, 1920s (page caption 12).
pages/p013.jpeg crop 247,67,301,157; prep.py window 301, INK=0.5, ASPECT="1.069,8.5" (the stretch of the round mark p026-04 in
the same column; BORROWED, so every height/width ratio and every slope here carries about 3 % / 1-2 deg). 46 x 83 photo px: 1 px = 0.023 R.
REBUILT 2026-12-06 by fixer1 after agents/DESIGN-RULES.md: no traced polygon left. Run: python tools/builders/p026_01_twin_spires.py

MEASURED (scratch runs m01.py / w01.py, tools/arcfit.py --thr 150 at tol 2.3 on a levelled, mirror-averaged copy):
- the scan on disk is still sheared: the body agrees best with its own mirror image after a further -2.5 deg of levelling
  (builderA took out -1.3). The scan is NOT changed; lengths were read on a levelled scratch copy, and the drawing is level.
- body, mirror axis at x = 0 (0.036 R right of the scan centre): bar x = +-0.568, y = 0.357 .. 0.559; walls outer +-0.494, inner
  +-0.276; both shoulders level (-0.022 / -0.013); spire apex (+-0.185, -1.00) (lines extended; the print's tip is blunt);
  outer notch (0, -0.452); inner peak (+-0.181, -0.333); inner V (0, 0.205); slanted edges 17.5 / 18.6 / 18.6 / 16.5 deg off vertical.
- wave: a band between two pairs of concentric circles. Free fit (6 numbers) C1 (-0.253, 0.243) r 0.459 / +0.203, C2 (0.273, 1.287)
  r 0.507 / 0.710: edge rms 0.003 R. With half-turn symmetry (5 numbers: centre (0.011, 0.740), line of centres at 63.2 deg, inner
  radius 0.481, thickness 0.203): rms 0.003 R as well - the wave IS half-turn symmetric and of constant thickness.
DESIGNER LOGIC (hypothesis written before scoring): ONE stroke weight t. Bar height 0.202, wave 0.203, slanted strokes 0.207 square
across, walls 0.218 = t / cos(slope) (a slanted stroke cut level). The window is the outer outline moved straight down by t / sin(slope).
SYSTEMS, NAMED BEFORE SCORING. Each snaps the logic model's six lengths (as fractions of the bar width W: spire axis 0.163, inner
wall 0.243, stroke 0.181, apex to bar foot 1.374, bar foot to wave centre 0.159, wave centre-line radius 0.513) and two angles
(spire slope 18.1 deg = tan 0.326; wave line of centres 63.2 deg) to its own nearest values:
  S1 halves/quarters/eighths k/8 | S2 thirds/sixths k/6 | S3 module n = 12 (thirds x quarters; frame / stroke = 5.4 gives no whole n,
  so this n is a choice, said) | S4 root-2 (22.5, 67.5 deg) | S5 root-3 (15, 60 deg) | S6 golden (18, 72 deg) | S7 sevenths k/7 (CONTROL).
Guard: IoU not more than 0.01 below, edge not more than 0.15 % R above the free fit. Scores are computed at every run (verify_fill,
fixed pose) and written into the first grid note and params.scores."""
import sys, os, math, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fixer1_lib import *
ID = "p026-01"; ROOT = os.path.join(HERE, ".."); SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); OUT = os.path.join(ROOT, "shapes", "p026", ID + ".json")
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
PX = 0.023; AX = 0.0364; POSE = f"1,0,{AX * R0:.1f},0"; RESID_SHEAR = -2.5; OVER = 0.004
# ---- free fit: every number measured
FREE = dict(W2=0.568, yb0=0.357, yb1=0.559, xo=0.494, yso=-0.022, xi=0.276, ysi=-0.013, apex=(0.185, -1.0), notch=-0.452, peak=(0.181, -0.333), vy=0.205, floor=0.360,
            C1=(-0.253, 0.243), C2=(0.273, 1.287), r1=0.459, tw=0.203, r2i=0.507, xl=-0.573, xr=0.560)
# ---- logic model: one stroke weight, slope, half-turn wave. Lengths in R
LOGIC = dict(W2=0.5676, yb1=0.559, a=0.185, xi=0.276, t=0.205, tan=0.326, H=1.559, gm=0.181, rm=0.5825, phi=63.2, mx=0.011)
def derive(L):
    k = L["tan"]; th = math.atan(k); t = L["t"]; a = L["a"]; ya = L["yb1"] - L["H"]; d = t / math.sin(th); xo = L["xi"] + t / math.cos(th); W2 = L["W2"]
    M = (L["mx"], L["yb1"] + L["gm"]); r1 = L["rm"] - t / 2; ph = math.radians(L["phi"]); h = (L["rm"] * math.cos(ph), L["rm"] * math.sin(ph))
    return dict(W2=W2, yb0=L["yb1"] - t, yb1=L["yb1"], xo=xo, yso=ya + (xo - a) / k, xi=L["xi"], ysi=ya + d + (L["xi"] - a) / k, apex=(a, ya), notch=ya + a / k, peak=(a, ya + d), vy=ya + a / k + d,
                floor=L["yb1"] - t, C1=(M[0] - h[0], M[1] - h[1]), C2=(M[0] + h[0], M[1] + h[1]), r1=r1, tw=t, r2i=r1, xl=-W2, xr=W2)
k8 = [i / 8 for i in range(9)]; k6 = [i / 6 for i in range(7)]; k12 = [i / 12 for i in range(13)]; k7 = [i / 7 for i in range(8)]
SETS = {"S1 quarters and eighths": (k8, None, None), "S2 thirds and sixths": (k6, None, None), "S3 module n = 12": (k12, None, None),
        "S4 root-2": ([0, .1464, .2071, .2929, .3536, .4142, .5, .7071, 1], 22.5, 67.5), "S5 root-3": ([0, .1340, .2887, .4330, .5, .5774, .8660, 1], 15, 60),
        "S6 golden": ([0, .0902, .1459, .2361, .3820, .4472, .5, .6180, 1], 18, 72), "S7 sevenths (control)": (k7, None, None)}
def snapped(name):
    S, th, ph = SETS[name]; W = 2 * LOGIC["W2"]; sn = lambda v: min((i + s for i in (0, 1) for s in S if i + s > 0), key=lambda c: abs(v - c))
    L = dict(LOGIC); fr = {}
    for key in ("a", "xi", "t", "H", "gm", "rm"): fr[key] = sn(LOGIC[key] / W); L[key] = fr[key] * W
    L["tan"] = math.tan(math.radians(th)) if th else sn(LOGIC["tan"]); L["phi"] = ph if ph else math.degrees(math.atan(1 / sn(1 / math.tan(math.radians(LOGIC["phi"])))))
    fr["tan"] = L["tan"]; fr["phi"] = L["phi"]; return L, fr
def wave_geo(g):
    C1, C2, r1, t, r2i = g["C1"], g["C2"], g["r1"], g["tw"], g["r2i"]; D = math.hypot(C2[0] - C1[0], C2[1] - C1[1]); r2o = r2i + t
    Jt = tangent_pt(C1, r1, C2, r2o); Jb = tangent_pt(C1, r1 + t, C2, r2i)
    TL = circle_x(C1, r1, g["xl"], C1[1] + r1); BL = circle_x(C1, r1 + t, g["xl"], C1[1] + r1); TR = circle_x(C2, r2o, g["xr"], C2[1] - r2o); BR = circle_x(C2, r2i, g["xr"], C2[1] - r2o)
    return dict(C1=C1, C2=C2, r1=r1, r1o=r1 + t, r2i=r2i, r2o=r2o, Jt=Jt, Jb=Jb, TL=TL, BL=BL, TR=TR, BR=BR, gapD=D - r1 - r2o)
def shapes(g):
    a, ya = g["apex"]; W2 = g["W2"]
    half = rpath([(OVER, g["notch"]), (-a, ya), (-g["xo"], g["yso"]), (-g["xo"], g["yb0"]), (-W2, g["yb0"]), (-W2, g["yb1"]), (OVER, g["yb1"])])
    hole = rpath([(OVER, g["vy"]), (OVER, g["floor"]), (-g["xi"], g["floor"]), (-g["xi"], g["ysi"]), (-g["peak"][0], g["peak"][1])], "paper")
    w = wave_geo(g)
    wave = chain(w["TL"], [("A", w["C1"], w["r1"], w["Jt"], True), ("A", w["C2"], w["r2o"], w["TR"], False), ("L", w["BR"]),
                           ("A", w["C2"], w["r2i"], w["Jb"], True), ("A", w["C1"], w["r1o"], w["BL"], False), ("L", w["TL"])])
    return [half, hole], wave, w
def spec_of(g, grid):
    unit, wave, w = shapes(g)
    steps = grid + [step("shape", "Half of the spires", "The left half as one closed outline of straight lines: up the notch to the apex, down the slanted edge to the shoulder, down the wall, round the bar. "
                         "The window is cut out with the same slopes. The right half is the mirror image across the axis. The apex is drawn sharp; in the print it is blunt by about one pixel.",
                         unit + [mirror_item(u) for u in unit], unit=2, repeat={"mirror": 90}),
                    step("shape", "Wave", "One closed path of four arcs and two short verticals: the upper edge runs on the inner circle of the left pair and the outer circle of the right pair, the lower edge the other way round. "
                         "The joints lie on the line of centres, so the arcs meet without a kink. The ends are cut plumb under the ends of the bar.", [wave])]
    return meta(ID, 26, "pages/p013.jpeg", [247, 67, 301, 157], 1, "Twin spires over a wave (Schulpig)", CAP, "lines + tangent arcs, mirror unit", 2, {}, steps), w
def run():
    lv = level(SCAN, RESID_SHEAR, os.path.join(tempfile.gettempdir(), "fixer1_p026_01_level.png"))
    V = {"free fit (lines and arcs, 25 measured numbers)": (FREE, None), "one stroke weight (11 measured numbers)": (derive(LOGIC), None),
         "one stroke weight, spire axes on the thirds (10 numbers)": (derive(dict(LOGIC, a=2 * LOGIC["W2"] / 6)), None)}
    for n in SETS: L, fr = snapped(n); V[n] = (derive(L), fr)
    sc = {}
    for n, (g, fr) in V.items():
        try: s, _ = spec_of(g, []); m = score(s, SCAN, POSE); m2 = score(s, lv, POSE); sc[n] = (m["iou"], m["edge_pct"], m2["iou"], m2["edge_pct"])
        except Exception as e: sc[n] = (0.0, 9.99, 0.0, 9.99); print("variant failed", n, repr(e)[:120])
        print(f"{n:48s} disk {sc[n][0]:.4f} {sc[n][1]:.3f}   levelled {sc[n][2]:.4f} {sc[n][3]:.3f}", {k: round(v, 4) for k, v in fr.items()} if fr else "")
    return V, sc
def build():
    V, sc = run(); names = list(V); fn, ln, tn = names[0], names[1], names[2]; f = sc[fn]
    ok = lambda n: sc[n][0] >= f[0] - 0.01 and sc[n][1] <= f[1] + 0.15
    passing = [n for n in names[3:] if ok(n)]; ctrl = "S7 sevenths (control)"
    chosen = tn if ok(tn) else (ln if ok(ln) else fn); thirds = chosen == tn
    g = V[chosen][0]; L = LOGIC; W = 2 * L["W2"]; th = math.degrees(math.atan(L["tan"])); a, ya = g["apex"]; W2 = g["W2"]; unit, wave, w = shapes(g)
    ybot = w["C1"][1] + w["r1o"]; fh = ybot - ya
    tbl = "; ".join(f"{n.split(' (')[0]} {sc[n][0]:.3f} / {sc[n][1]:.2f}" for n in names[3:])
    note1 = (f"The frame is the box of the whole mark: the bar's width W = {W:.3f} R across, from the spire tips down to the foot of the wave, {fh:.2f} R high (ratio {fh / W:.2f}; the scan's stretch is borrowed from a neighbour, so this is known to about 3 % and cannot be told from root-3, 1.73, or 5 : 3). "
             f"The spires mirror across the vertical axis. System chosen: {'none - the free fit of lines and arcs' if chosen == fn else 'ONE STROKE WEIGHT' + (', spire axes on the thirds of the width' if thirds else '')}"
             f"{', every other place measured - no full proportional system passes the guard' if not passing else ''}. "
             f"Scores (IoU / edge % R against the scan, fixed pose): free fit of lines and arcs {f[0]:.3f} / {f[1]:.2f}; one stroke weight {sc[ln][0]:.3f} / {sc[ln][1]:.2f}; the same with the spire axes moved onto the thirds {sc[tn][0]:.3f} / {sc[tn][1]:.2f}; then six systems and a control, each snapping the six lengths and two angles to its own values: {tbl}. "
             f"Guard: IoU at most 0.01 below and edge at most 0.15 above the free fit. {'Within it: ' + ', '.join(passing) + '.' if passing else 'None is within it.'} "
             f"{'The sevenths control scores ' + ('inside' if min(sc[n][0] for n in names[2:-1]) <= sc[ctrl][0] <= max(sc[n][0] for n in names[2:-1]) else 'outside') + ' the range of the six systems.'} "
             f"The scan on disk still leans: its horizontals slope {abs(RESID_SHEAR)} degrees, and the level drawing does not follow that. On a levelled copy the free fit scores {f[2]:.3f} / {f[3]:.2f} and the drawn version {sc[chosen][2]:.3f} / {sc[chosen][3]:.2f}: "
             f"{f[2] - sc[chosen][2]:.3f} lower, against {f[0] - sc[chosen][0]:.3f} lower on the scan on disk. So the guard verdict is MARGINAL: inside on the scan as stored, {'just outside' if f[2] - sc[chosen][2] > 0.01 else 'inside'} on the levelled copy. The old traced outline scored 0.949 / 0.31. One photo pixel = {PX} R.")
    X = W2 + 0.05
    g1 = step("grid", "Frame and mirror axis", note1, [LN((-W2, ya), (W2, ya)), LN((W2, ya), (W2, ybot)), LN((W2, ybot), (-W2, ybot)), LN((-W2, ybot), (-W2, ya)), LN((0, ya - 0.06), (0, ybot + 0.06)), dot((0, 0))])
    # thirds of the width by ruler: diagonal of the frame and a line from the other top corner to the middle of the foot cross at 1/3
    third = W / 6; cross_l = (-third, ya + fh * 2 / 3)
    g2 = step("grid", "Spire axes: the width in thirds",
              f"Ruler construction: a diagonal of the frame and a line from the other top corner to the middle of the foot cross one third of the way across. The plumb lines through the two crossings stand {third:.3f} R each side of the axis. "
              f"The spire tips measure {L['a']:.3f} R from the axis ({L['a'] / W:.3f} W; a third gives {1 / 6:.3f} W) - {abs(L['a'] - third) / PX:.1f} photo pixel away. The ink USES the thirds: with the tips moved onto them the drawing stays within the guard ({sc[tn][0]:.3f} / {sc[tn][1]:.2f}). "
              f"Worded 'drawn as on the thirds', not as a rule: one match is not proof - a random place lands this close to a third or a sixth about one time in six.",
              [LN((-W2, ybot), (W2, ya)), LN((-W2, ya), (0, ybot)), dot(cross_l), LN((-third, ya - 0.05), (-third, ybot)), LN((W2, ybot), (-W2, ya)), LN((W2, ya), (0, ybot)), dot((third, cross_l[1])), LN((third, ya - 0.05), (third, ybot))]) if thirds else step("grid", "Spire axes",
              f"Two plumb lines {L['a']:.3f} R each side of the axis, measured: the spire tips stand on them. A third of the width would be {third:.3f} R ({abs(L['a'] - third) / PX:.1f} photo pixel away); with the tips moved there the drawing scores {sc[tn][0]:.3f} / {sc[tn][1]:.2f}, outside the guard, so the thirds are not drawn.",
              [LN((-a, ya - 0.05), (-a, ybot)), LN((a, ya - 0.05), (a, ybot)), dot((-a, ya)), dot((a, ya))])
    d = g["peak"][1] - ya; ext = 0.08; k = L["tan"]
    def slope(p, sgn, y1): return LN((p[0] - sgn * ext * k, p[1] - ext), (p[0] + sgn * (y1 - p[1]) * k, y1))
    half_g = [dot((-a, ya)), slope((-a, ya), -1, g["yso"]), slope((-a, ya), 1, g["notch"]), dot((-a, ya + d)), slope((-a, ya + d), -1, g["ysi"]), slope((-a, ya + d), 1, g["vy"])]
    g3 = step("grid", "Slopes of one spire, and the same lines one stroke lower",
              f"From the apex two rules fall away at the same slope, {th:.1f} degrees off the plumb (measured on four edges: 17.5, 18.6, 18.6, 16.5; a slope of 1 in 3 is 18.4 and a 36-degree point is 18 - the scan cannot tell these apart, and its borrowed stretch adds a degree of doubt). "
              f"The window's edges are the same two rules moved straight down by {d:.3f} R, which leaves a slanted stroke {L['t']:.3f} R thick measured square across. The inner rules meet on the axis in the notch and the V.",
              half_g + [mirror_item(i) for i in half_g], unit=len(half_g), repeat={"mirror": 90})
    g4 = step("grid", "Walls and bar: one stroke weight",
              f"Logic found: ONE stroke weight, {L['t']:.3f} R (about {L['t'] / PX:.0f} photo pixels). Measured: bar {FREE['yb1'] - FREE['yb0']:.3f}, wave 0.203, slanted strokes 0.207 square across, walls {FREE['xo'] - FREE['xi']:.3f} - the walls are the slanted strokes cut level, {L['t']:.3f} / cos {th:.0f} = {g['xo'] - g['xi']:.3f}. "
              f"So both shoulders sit on one level ({g['yso']:+.3f} R; measured {FREE['yso']:+.3f} and {FREE['ysi']:+.3f}). The inner wall face stands {g['xi']:.3f} R from the axis, measured ({g['xi'] / W:.3f} W; a quarter of the width is within {abs(g['xi'] - W / 4) / PX:.1f} pixel - drawn as measured). "
              f"The bar is the full width, one stroke high; its top is also the floor of the window.",
              [LN((-g["xi"], g["yso"] - 0.1), (-g["xi"], g["yb1"])), LN((-g["xo"], g["yso"] - 0.1), (-g["xo"], g["yb1"])), LN((g["xi"], g["yso"] - 0.1), (g["xi"], g["yb1"])), LN((g["xo"], g["yso"] - 0.1), (g["xo"], g["yb1"])),
               LN((-X, g["yso"]), (X, g["yso"])), LN((-X, g["yb0"]), (X, g["yb0"])), LN((-X, g["yb1"]), (X, g["yb1"]))])
    M = ((w["C1"][0] + w["C2"][0]) / 2, (w["C1"][1] + w["C2"][1]) / 2)
    g5 = step("grid", "Wave: two pairs of circles on two centres",
              f"The wave is a band of the same stroke weight between concentric circles: radii {w['r1']:.3f} and {w['r1o']:.3f} R about a centre up on the left, the same two radii about a centre down on the right. "
              f"The two centres are {2 * L['rm']:.3f} R apart - a small circle plus a large one - so each small circle touches the other centre's large circle, and the two touching points lie on the line of centres (rule: tangent arcs). "
              f"That line slopes {L['phi']:.1f} degrees and its middle lies {L['mx']:.3f} R (half a pixel) beside the axis, {L['gm']:.3f} R under the bar: the wave is its own half-turn (edge points of the scan leave 0.003 R, an eighth of a pixel, with or without that symmetry). "
              f"The circle through the middle of the band has radius {L['rm']:.3f} R; half the bar width is {W2:.3f} (0.6 pixel less): drawn as measured.",
              [circ(w["C1"], w["r1"]), circ(w["C1"], w["r1o"]), garc(w["C2"], w["r2i"], 190, 350), garc(w["C2"], w["r2o"], 190, 350), dot(w["C1"]), dot(w["C2"]), LN(w["C1"], w["C2"]), dot(M)])
    s, w = spec_of(g, [g1, g2, g3, g4, g5]); c = count(s)
    s["params"] = dict(kind="rebuilt as lines and tangent arcs (DESIGN-RULES)", photo_pixel_R=PX, axis_offset=AX, shear_deg_builderA=-1.3, residual_shear_deg=RESID_SHEAR, system=chosen, passed_guard=chosen != fn, guard_note="marginal: inside on the stored scan, see first grid note for the levelled copy", spire_axes_on_thirds=bool(thirds), systems_within_guard=passing,
                       logic=LOGIC, free=FREE, scores={n: dict(iou=v[0], edge_pct=v[1], iou_levelled=v[2], edge_levelled=v[3]) for n, v in sc.items()}, snapped={n: {k_: round(v_, 4) for k_, v_ in V[n][1].items()} for n in SETS},
                       before="5 steps, 5 polygons, 53 traced points; IoU 0.9494, edge 0.312", **c)
    m = score(s, SCAN, POSE, OUT.replace(".json", ".verify.png"))
    put_fit(s, m, f"the scan on disk at a fixed pose (axis shift only); the scan keeps a residual shear of {RESID_SHEAR} deg that the level drawing does not follow")
    write(s, OUT)
if __name__ == "__main__": build()
