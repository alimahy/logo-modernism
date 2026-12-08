"""Book p.26, mark 2 (left column) - BOLLE: the letters stacked round a ring-shaped O, with a bell and its clapper dot on top;
Karl Schulpig, 1920s (page caption 12).  pages/p013.jpeg crop 247,185,297,272; prep.py window 301, INK=0.5, ASPECT="1.069,8.5"
(stretch of the round mark p026-04, same column; borrowed). 43 x 80 px in the photo: 1 px = 0.025 R. Horizontals levelled by
builderA (SHEAR -1.4 deg); what is left slopes about -0.7 deg, under one pixel over the mark, and is not modelled.
REBUILT 2026-12-06 by fixer1 after agents/DESIGN-RULES.md: no traced polygon left. The letters are 17 photo px tall, so they are
built too (lines on shared levels, bowls as half circles); only the B's two counters (2 px high) are read loosely: drawn as slots.

MEASURED (tools/arcfit.py --thr 150 --tol 2.5, overlay looked at): O centre (-0.031, 0.181), outer 0.371, inner 0.229 (builderA's
circle fits). Cap height: B 0.441, L L 0.431, E 0.436. Stems: 0.134 (top L), 0.134, 0.132 (L L), 0.137 (E); slanted arm of the
top L 0.129 square across; ring 0.142; feet of the L 0.131; arms of the E 0.116 with gaps 0.045; bars of the B 0.10-0.125.
Both edges of the slanted arm run at 44-45 deg; the bell's mouth runs at 44 deg and the bell mirrors across a 45 deg axis
(mouth corners 0.163 / 0.162 either side of it). B bowls: circles r 0.115 and 0.140. Bell: crown r 0.126, sides hollow.
DESIGNER LOGIC (hypothesis written before scoring): (1) one cap height H and one stem weight s; (2) the B stands on the level
that touches the O on top, the two L hang from the level that touches it below; (3) the slanted arm's lower edge is the 45 deg
line through the O's centre, the arm is one stem thick; (4) the top L and the B share their top level; (5) the bell is a crown
circle with two equal hollow side circles, each tangent to the crown, on a 45 deg axis parallel to the arm; (6) the B's counters
are slots on the bowls' centre levels.
SYSTEMS, NAMED BEFORE SCORING: each snaps nine lengths of the logic model, as fractions of the cap height H (stem 0.307, O outer
0.850, O inner 0.525, B bowls 0.263 and 0.321, E gap 0.102, widths of L, L, E 0.578, 0.647, 0.740), to its own nearest values:
S1 quarters/eighths | S2 thirds/sixths | S3 module: H / stem = 3.26 and frame / stem = 8.4 give no whole n, so NOT tried |
S4 root-2 | S5 root-3 | S6 golden | S7 sevenths (CONTROL). Guard: IoU at most 0.01 below, edge at most 0.15 % R above the free fit."""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fixer1_lib import *
import builderA_lib as A
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
ID = "p026-02"; ROOT = os.path.join(HERE, ".."); SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); OUT = os.path.join(ROOT, "shapes", "p026", ID + ".json")
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
PX = 0.025; POSE = "1,0,0,0"; Q = math.sqrt(0.5)
OC = (-0.0314, 0.1811); RO = 0.3706; RI = 0.229
FREE = dict(B=dict(x0=-0.1555, top=-0.628, bot=-0.187, xu=0.0902, ru=0.1146, xl=0.0777, rl=0.1401, cu=(-0.035, -0.527, 0.083, -0.475), cl=(-0.014, -0.358, 0.090, -0.310)),
            T=dict(x0=-0.5125, x1=-0.380, top=-0.619, yo=-0.305, yi=-0.355),
            L1=dict(x0=-0.246, top=0.543, x1=-0.1155, fy=0.845, xr=0.005, bot=0.975), L2=dict(x0=0.031, top=0.543, x1=0.1625, fy=0.841, xr=0.313, bot=0.972),
            E=dict(x0=0.301, x1=0.437, xr=0.6235, ys=[0.318, 0.4315, 0.4755, 0.592, 0.637, 0.754]))
LOGIC = dict(H=0.436, s=0.134, ro=RO, ri=RI, xB=-0.1555, xu=0.0902, ru=0.1146, xl=0.0777, rl=0.1401, hc=0.025, xT=-0.5125, xL1=-0.246, wL1=0.251, xL2=0.031, wL2=0.282, xE=0.301, yE=0.318, wE=0.3225, g=0.0445)
LOGIC2 = dict(LOGIC, yL=0.543)
SNAPKEYS = ("s", "ro", "ri", "ru", "rl", "g", "wL1", "wL2", "wE")
def derive(L):
    H, s = L["H"], L["s"]; top = OC[1] - L["ro"] - H; bot = OC[1] - L["ro"]; yl = L.get("yL", OC[1] + L["ro"]); a = (H - 2 * L["g"]) / 3; hc = L["hc"]
    yo = OC[1] + (L["xT"] - OC[0]); yi = OC[1] + (L["xT"] + s - OC[0]) - s / Q
    return dict(B=dict(x0=L["xB"], top=top, bot=bot, xu=L["xu"], ru=L["ru"], xl=L["xl"], rl=L["rl"], cu=(L["xB"] + s, top + L["ru"] - hc, L["xu"], top + L["ru"] + hc), cl=(L["xB"] + s, bot - L["rl"] - hc, L["xl"], bot - L["rl"] + hc)),
                T=dict(x0=L["xT"], x1=L["xT"] + s, top=top, yo=yo, yi=yi),
                L1=dict(x0=L["xL1"], top=yl, x1=L["xL1"] + s, fy=yl + H - s, xr=L["xL1"] + L["wL1"], bot=yl + H), L2=dict(x0=L["xL2"], top=yl, x1=L["xL2"] + s, fy=yl + H - s, xr=L["xL2"] + L["wL2"], bot=yl + H),
                E=dict(x0=L["xE"], x1=L["xE"] + s, xr=L["xE"] + L["wE"], ys=[L["yE"], L["yE"] + a, L["yE"] + a + L["g"], L["yE"] + 2 * a + L["g"], L["yE"] + 2 * a + 2 * L["g"], L["yE"] + H]))
def letters(g, ro, ri):
    B = g["B"]; cu = (B["xu"], B["top"] + B["ru"]); cl = (B["xl"], B["bot"] - B["rl"]); W = max(cc2(cu, B["ru"], cl, B["rl"]), key=lambda p: p[0])
    b = path([LN((B["x0"], B["top"]), (cu[0], B["top"])), ARC(cu, B["ru"], (cu[0], B["top"]), W), ARC(cl, B["rl"], W, (cl[0], B["bot"])), LN((cl[0], B["bot"]), (B["x0"], B["bot"])), LN((B["x0"], B["bot"]), (B["x0"], B["top"]))])
    def slot(c):
        x0, y0, x1, y1 = c; r = (y1 - y0) / 2; return path([LN((x0, y0), (x1 - r, y0)), ARC((x1 - r, y0 + r), r, (x1 - r, y0), (x1 - r, y1)), LN((x1 - r, y1), (x0, y1)), LN((x0, y1), (x0, y0))], "paper")
    T = g["T"]; rm = (ro + ri) / 2
    def into_ring(p):                                    # follow the 45 deg edge from p down-right to the middle of the ring
        best = None
        for t in np.arange(0, 1.2, 0.002):
            q = (p[0] + t * Q, p[1] + t * Q)
            if math.hypot(q[0] - OC[0], q[1] - OC[1]) <= rm: best = q; break
        return best
    pi, po = (T["x1"], T["yi"]), (T["x0"], T["yo"])
    t = rpath([(T["x0"], T["top"]), (T["x1"], T["top"]), pi, into_ring(pi), into_ring(po), po])
    def ell(l): return rpath([(l["x0"], l["top"]), (l["x1"], l["top"]), (l["x1"], l["fy"]), (l["xr"], l["fy"]), (l["xr"], l["bot"]), (l["x0"], l["bot"])])
    E = g["E"]; y = E["ys"]
    e = rpath([(E["x0"], y[0]), (E["xr"], y[0]), (E["xr"], y[1]), (E["x1"], y[1]), (E["x1"], y[2]), (E["xr"], y[2]), (E["xr"], y[3]), (E["x1"], y[3]), (E["x1"], y[4]), (E["xr"], y[4]), (E["xr"], y[5]), (E["x0"], y[5])])
    return dict(t=t, b=b, cu=slot(B["cu"]), cl=slot(B["cl"]), l1=ell(g["L1"]), l2=ell(g["L2"]), e=e, bowl_u=(cu, B["ru"]), bowl_l=(cl, B["rl"]), waist=W)
# ---- bell: crown circle + two equal hollow side circles tangent to it, on a 45 deg axis; six numbers fitted to the scan's edge points
U = (Q, -Q); Vv = (Q, Q)                                                                                 # axis (up-right) and across
def bell_geo(p):
    cx, cy, rc, m, hw, Rs = p; W = lambda a, l: (cx + a * U[0] + l * Vv[0], cy + a * U[1] + l * Vv[1])
    S = max(cc2((0, 0), rc + Rs, (m, hw), Rs), key=lambda q: q[1]); Tn = (S[0] * rc / (rc + Rs), S[1] * rc / (rc + Rs))
    A1, A2 = W(m, hw), W(m, -hw); S1, S2 = W(S[0], S[1]), W(S[0], -S[1]); T1, T2 = W(Tn[0], Tn[1]), W(Tn[0], -Tn[1]); C = (cx, cy); back = W(-rc, 0)
    mid1 = W((m + Tn[0]) / 2, (hw + Tn[1]) / 2 - 0.01); mid2 = W((m + Tn[0]) / 2, -(hw + Tn[1]) / 2 + 0.01)
    segs = [arc_via(S1, Rs, A1, T1, mid1), arc_via(C, rc, T1, T2, back), arc_via(S2, Rs, T2, A2, mid2), LN(A2, A1)]
    return dict(path=path(segs), C=C, rc=rc, S1=S1, S2=S2, Rs=Rs, A1=A1, A2=A2, T1=T1, T2=T2, mouth=W(m, 0), turn=abs(segs[1]["a1"] - segs[1]["a0"]))
def sample(pth, h=0.004):
    out = []
    for s in pth["segs"]:
        if s["t"] == "line": n = max(2, int(math.hypot(s["b"][0] - s["a"][0], s["b"][1] - s["a"][1]) / h)); out += [(s["a"][0] + (s["b"][0] - s["a"][0]) * i / n, s["a"][1] + (s["b"][1] - s["a"][1]) * i / n) for i in range(n)]
        else: n = max(2, int(abs(math.radians(s["a1"] - s["a0"])) * s["r"] / h)); out += [(s["c"][0] + s["r"] * math.cos(math.radians(s["a0"] + (s["a1"] - s["a0"]) * i / n)), s["c"][1] + s["r"] * math.sin(math.radians(s["a0"] + (s["a1"] - s["a0"]) * i / n))) for i in range(n)]
    return np.array(out)
def bell_fit():
    cs = [c for c in A.contours(SCAN) if c["depth"] == 0]; pts = cs[1]["pts"]; dc, rd, _ = A.fit_circle(cs[2]["pts"])
    res = lambda p: cKDTree(sample(bell_geo(p)["path"])).query(pts)[0]
    s = least_squares(res, [-0.292, -0.714, 0.126, 0.234, 0.1625, 0.6], bounds=([-0.4, -0.8, 0.08, 0.15, 0.1, 0.2], [-0.2, -0.6, 0.16, 0.3, 0.2, 3.0]), diff_step=1e-3)
    return [round(float(v), 4) for v in s.x], float(np.sqrt(np.mean(s.fun ** 2))), (round(dc[0], 4), round(dc[1], 4)), round(rd, 4)
def spec_of(g, ro, ri, bell, clap, grid=None, notes=None):
    l = letters(g, ro, ri); n = notes or {}
    steps = (grid or []) + [
        step("shape", "Top L and B", n.get("tb", "-"), [l["t"], l["b"], l["cu"], l["cl"]]),
        step("shape", "The O", "Solid between the two circles. Drawn after the slanted arm, which runs into the ring and ends inside it.", [circ(OC, ro, "ink"), circ(OC, ri, "paper")]),
        step("shape", "L, L and E", n.get("lle", "-"), [l["l1"], l["l2"], l["e"]]),
        step("shape", "Bell and clapper", n.get("bell", "-"), [bell["path"], circ(clap[0], clap[1], "ink")])]
    return meta(ID, 26, "pages/p013.jpeg", [247, 185, 297, 272], 2, "BOLLE with ring O and bell (Schulpig)", CAP, "lettering + ring, lines and tangent arcs", 1, {}, steps), l
def build():
    bp, brms, dc, rd = bell_fit(); bell = bell_geo(bp); clap = (dc, rd); print("bell", bp, "rms", round(brms, 4), "crown turn", round(bell["turn"], 1), "clapper", dc, rd)
    V = {"free fit (lines and arcs, every edge measured)": spec_of(FREE, RO, RI, bell, clap)[0], "logic: one cap height, one stem, tangent levels": spec_of(derive(LOGIC), RO, RI, bell, clap)[0],
         "logic, but the two L on their measured level": spec_of(derive(LOGIC2), RO, RI, bell, clap)[0]}
    W = {}; frs = {}
    for n, S in SETS.items():
        L = dict(LOGIC); fr = {}
        for k in SNAPKEYS: fr[k] = round(snap(LOGIC[k] / LOGIC["H"], S), 4); L[k] = fr[k] * LOGIC["H"]
        W[n] = L; frs[n] = fr; V[n] = spec_of(derive(L), L["ro"], L["ri"], bell, clap)[0]
    sc, ok = guard_table(V, SCAN, POSE, list(V)[0], frs); names = list(V); fn, ln, l2 = names[0], names[1], names[2]; f = sc[fn]
    passing = [n for n in names[3:] if ok(n)]; ctrl = "S7 sevenths (control)"; chosen = ln if ok(ln) else (l2 if ok(l2) else fn)
    g = derive(LOGIC) if chosen == ln else (derive(LOGIC2) if chosen == l2 else FREE); L = LOGIC; H, s = L["H"], L["s"]; top, bot, yl = g["B"]["top"], g["B"]["bot"], g["L1"]["top"]
    lo = min(sc[n][0] for n in names[3:-1]); hi = max(sc[n][0] for n in names[3:-1])
    tbl = "; ".join(f"{n.split(' (')[0]} {sc[n][0]:.3f} / {sc[n][1]:.2f}" for n in names[3:])
    x0, x1, y0, y1 = L["xT"], g["E"]["xr"], min(bell["A2"][1], dc[1] - rd) - 0.01, g["L1"]["bot"]
    g1 = step("grid", "Frame, and the O's centre lines",
              f"The box of the whole mark, {x1 - x0:.2f} R wide and {y1 - y0:.2f} R high (ratio {(y1 - y0) / (x1 - x0):.2f}; the scan's stretch is borrowed, so about 3 % loose - root-3, 1.73, and 7 : 4 both fit). Everything hangs on the O: its centre is marked with a plumb line and a level through it. "
              f"System chosen: {'none - free fit of lines and arcs' if chosen == fn else 'the designer logic below (one cap height, one stem weight, the B on the level touching the O, 45-degree lines) with MEASURED sizes'}; "
              f"{'no proportional system passes the guard' if not passing else 'within the guard: ' + ', '.join(passing)}. Scores (IoU / edge % R against the scan, fixed pose): free fit, every edge measured, {f[0]:.3f} / {f[1]:.2f}; full logic model {sc[ln][0]:.3f} / {sc[ln][1]:.2f} (outside the guard); the same with the two L left on their measured level {sc[l2][0]:.3f} / {sc[l2][1]:.2f} ({'inside - this is drawn' if ok(l2) else 'outside'}); "
              f"then five systems and a control, each snapping nine lengths (as fractions of the cap height) to its own values: {tbl}. A module was not tried: cap height / stem = {H / s:.2f} and frame / stem = {(x1 - x0) / s:.1f} are not whole numbers. "
              f"The sevenths control scores {'inside' if lo <= sc[ctrl][0] <= hi else ('above' if sc[ctrl][0] > hi else 'below')} the range of the five systems ({lo:.2f}-{hi:.2f}), so the scan does not single one out. The old traced outline scored 0.966 / 0.12 against the scan it was traced from. One photo pixel = {PX} R.",
              [LN((x0, y0), (x1, y0)), LN((x1, y0), (x1, y1)), LN((x1, y1), (x0, y1)), LN((x0, y1), (x0, y0)), LN((OC[0], y0), (OC[0], y1)), LN((x0, OC[1]), (x1, OC[1])), dot(OC)])
    g2 = step("grid", "The O, and the two levels that touch it" if chosen == ln else "The O, and the level the B stands on",
              f"Two circles on one centre: outer {RO:.3f} R, inner {RI:.3f} R, measured (least-squares circles; their centres agree within 0.002 R). The ring is {RO - RI:.3f} R thick; the stems are {s:.3f} - a third of a pixel apart, so the ring is drawn as measured and read as the same weight. "
              f"{'A level touching the O on top and one touching it below' if chosen == ln else 'A level touching the O on top, and (not drawn here, because the ink does not use it) one touching it below'}: the B stands on the first (measured foot {FREE['B']['bot']:+.3f}, level {OC[1] - RO:+.3f}), the two L hang from the second (measured tops {FREE['L1']['top']:+.3f}, level {OC[1] + RO:+.3f}; {abs(OC[1] + RO - FREE['L1']['top']) / PX:.1f} pixel). {'Rule used for the ink: tangent levels.' if chosen == ln else 'For the ink the upper level is used as a rule; the two L are drawn on their measured level, because with them moved onto the lower tangent the drawing falls outside the guard.'}",
              [circ(OC, RO), circ(OC, RI), LN((x0, OC[1] - RO), (x1, OC[1] - RO)), dot((OC[0], OC[1] - RO))] + ([LN((x0, OC[1] + RO), (x1, OC[1] + RO)), dot((OC[0], OC[1] + RO))] if chosen == ln else []))
    E = g["E"]
    g3 = step("grid", "One cap height, one stem weight",
              f"Cap height H = {H:.3f} R (about {H / PX:.0f} photo pixels): measured B {FREE['B']['bot'] - FREE['B']['top']:.3f}, L {FREE['L1']['bot'] - FREE['L1']['top']:.3f} and {FREE['L2']['bot'] - FREE['L2']['top']:.3f}, E {FREE['E']['ys'][5] - FREE['E']['ys'][0]:.3f}. Stepped up from the upper level it gives the top of the B and of the top L; {'stepped down from the lower level' if chosen == ln else f'stepped down from the measured level of their heads ({yl:+.3f} R, the second line drawn here)'}, the foot of the two L. "
              f"The E keeps its own measured place ({E['ys'][0]:+.3f} to {E['ys'][5]:+.3f}). Stem weight s = {s:.3f} R ({s / PX:.1f} pixels) for every upright and for the feet of the L (measured 0.132-0.137; feet 0.131). The plumb lines mark the left edge of each letter, measured. "
              f"The O's inner circle is {2 * RI:.3f} R across, the cap height {H:.3f}: within a pixel, not used.",
              [LN((x0, top), (x1, top)), LN((x0, yl + H), (x1, yl + H))] + ([] if chosen == ln else [LN((x0, yl), (x1, yl))]) + [ LN((E['x0'], E['ys'][0]), (x1 + 0.05, E['ys'][0])), LN((E['x0'], E['ys'][5]), (x1 + 0.05, E['ys'][5]))] +
              [LN((x, a), (x, b)) for x, a, b in ((L["xT"], top, g["T"]["yo"]), (L["xB"], top, bot), (L["xL1"], yl, yl + H), (L["xL2"], yl, yl + H), (L["xE"], E["ys"][0], E["ys"][5]))])
    T = g["T"]; d45 = lambda p, t: (p[0] + t * Q, p[1] + t * Q); ext = 0.9
    g4 = step("grid", "Forty-five degrees through the O's centre",
              f"The diagonal of a square: a line at 45 degrees through the O's centre. The slanted arm of the top L lies on it - the arm's lower edge meets the stem's outer edge at {T['yo']:+.3f} R by this rule; measured {FREE['T']['yo']:+.3f}. "
              f"A parallel one stem ({s:.3f} R, square across) above it is the arm's upper edge: it meets the stem's inner edge at {T['yi']:+.3f}; measured {FREE['T']['yi']:+.3f}. Both edges measure 44-45 degrees. "
              f"The bell's axis is a third parallel, through the centre of the bell's crown; its mouth is square to it.",
              [LN(d45(OC, -ext), d45(OC, 0.25)), LN(d45((T["x1"], T["yi"]), -0.2), d45((T["x1"], T["yi"]), 0.45)), dot(OC), dot((T["x0"], T["yo"])), dot((T["x1"], T["yi"])),
               LN((bell["C"][0] - 0.2 * U[0], bell["C"][1] - 0.2 * U[1]), (bell["C"][0] + 0.45 * U[0], bell["C"][1] + 0.45 * U[1])), LN(bell["A1"], bell["A2"])])
    l = letters(g, RO, RI); cu, ru = l["bowl_u"]; cl, rl = l["bowl_l"]
    aS = lambda S_, Aq, Tq: garc(S_, bell["Rs"], *sorted([math.degrees(math.atan2(Aq[1] - S_[1], Aq[0] - S_[0])), math.degrees(math.atan2(Tq[1] - S_[1], Tq[0] - S_[0]))]))
    def norm_arc(it):
        while it["a1"] - it["a0"] > 180: it["a0"], it["a1"] = it["a1"], it["a0"] + 360
        it["a0"] -= 8; it["a1"] += 8; return it
    g5 = step("grid", "Circles of the B and of the bell",
              f"B: two circles standing on the top and foot levels, radii {ru:.3f} and {rl:.3f} R (measured; centres {cu[0]:+.3f} and {cl[0]:+.3f} R). Their right halves are the bowls; they cross at the waist. "
              f"Bell: a crown circle of radius {bell['rc']:.3f} R on the 45-degree axis, and two equal circles of radius {bell['Rs']:.2f} R outside it, one each side, each touching the crown (rule: centres and touching point on one line) and passing through a corner of the mouth. "
              f"The mouth is {2 * bp[4]:.3f} R wide, {bp[3]:.3f} R from the crown's centre. Six numbers fitted to the scan's edge points, which they leave by {brms:.3f} R ({brms / PX:.1f} pixel); the side radius is loose (a flat arc), no ratio is read from it. "
              f"Clapper: a disc of radius {rd:.3f} R, measured.",
              [circ(cu, ru), circ(cl, rl), dot(cu), dot(cl), circ(bell["C"], bell["rc"]), dot(bell["C"]), norm_arc(aS(bell["S1"], bell["A1"], bell["T1"])), norm_arc(aS(bell["S2"], bell["A2"], bell["T2"])),
               LN(bell["C"], bell["T1"]), LN(bell["C"], bell["T2"]), circ(dc, rd), dot(dc)])
    notes = dict(tb=f"Top L: stem one stem wide from the top level down, then the slanted arm between the two 45-degree lines, running into the O. B: stem, top and foot on the levels, two half circles for the bowls. "
                    f"The two counters are slots {2 * L['hc']:.2f} R high (two photo pixels) on the bowls' centre levels, round at the right end: at that size their shape is read loosely - drawn as slots, not measured arcs.",
                 lle=f"Straight outlines on the levels and plumb lines: each L is a stem and a foot of one stem weight ({L['wL1']:.3f} and {L['wL2']:.3f} R wide, measured - they differ by a pixel); the E is a stem with three arms {(H - 2 * L['g']) / 3:.3f} R thick and two gaps of {L['g']:.3f} R (measured; under two pixels, so the arm-to-gap ratio is not read).",
                 bell=f"One closed path: hollow side arc, crown arc ({bell['turn']:.0f} degrees), hollow side arc, straight mouth. The joints lie on the lines of centres. The clapper is the small disc.")
    spec, _ = spec_of(g, RO, RI, bell, clap, [g1, g2, g3, g4, g5], notes); c = count(spec)
    spec["params"] = dict(kind="rebuilt as lines and tangent arcs (DESIGN-RULES)", photo_pixel_R=PX, system=chosen, passed_guard=chosen != fn, logic_full_within_guard=bool(ok(ln)), systems_within_guard=passing, o_centre=OC, o_outer=RO, o_inner=RI, logic=LOGIC, free=FREE,
                          bell=dict(crown_c=bp[:2], crown_r=bp[2], mouth_dist=bp[3], mouth_half=bp[4], side_r=bp[5], rms=round(brms, 4)), clapper=dict(c=dc, r=rd), scores={n: dict(iou=v[0], edge_pct=v[1]) for n, v in sc.items()}, snapped=frs,
                          before="7 steps, 134 traced points; IoU 0.9658, edge 0.122", **c)
    m = score(spec, SCAN, POSE, OUT.replace(".json", ".verify.png")); put_fit(spec, m, "the scan on disk, fixed pose 1,0,0,0"); write(spec, OUT)
if __name__ == "__main__": build()
