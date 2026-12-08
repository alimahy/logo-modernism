"""Book p.26, mark 5 (left column, bottom) - DEGUSSA: a lying rhombus with a rayed half-sun and a crescent moon either side of its
short diagonal, the name set below; Karl Schulpig, 1920s (page caption 12).
pages/p013.jpeg crop 234,501,301,564; prep.py window 301, INK=0.5, ASPECT="1.069,8.5" (stretch of the round mark p026-04, same
column); the scan on disk is levelled by SHEAR 1.7 deg (logs/builderA.md - do NOT re-run prep). 59 x 55 px in the photo:
ONE PHOTO PIXEL = 0.029 R = 6.4 px of the 512 frame. Rays and letters are 1-2 photo-pixel features.

REBUILT 2026-12-06 by fixer2 after agents/DESIGN-RULES.md (was: rhombus + traced sun, moon, letters; 318 traced points).
Coordinates: the spec is centred on the RHOMBUS centre (so the long diagonal is the mirror axis y = 0); POSE shifts it onto the scan.

DESIGNER LOGIC READ FROM THE SCAN (scratch measurements on the scan averaged with its own mirror image across the long diagonal;
the white figures agree with their mirror image at IoU 0.90, the rest is 1-px noise):
- everything white is mirror-symmetric about the long diagonal: build the upper half, flip it.
- ONE circle A on the rhombus centre is both the inner edge of the sun's white ring (left) and the inner edge of the moon (right):
  least-squares radii 0.2715 and 0.2722 R for the two halves, centres 0.006 R either side of the rhombus centre.
- the moon's outer edge is a circle of the same size within half a photo pixel (0.257 R measured) pushed 0.092 R along the long
  diagonal: the crescent is circle A stepped sideways. Drawn with the SAME radius and the step that keeps the measured width.
- the sun: white ring between A and a circle of 0.300 R, a white half-disc of 0.156 R inside, all on the same centre, cut by the
  short diagonal.
- eight rays. Their axes, measured from the horizontal: 11.5, 36.0, 64.5 deg and the upright one, which is half a ray lying
  against the short diagonal. Seven equal steps over the half circle (180/7 = 25.71: 12.9, 38.6, 64.3, 90) miss by 1.4, 2.6, 0.2 deg
  = at most 0.017 R (0.6 photo px). Controls: steps of 30 deg miss by 11, 6, 4.5 deg; steps of 22.5 deg by 11.3, 9, 3 deg.
- ray breadths 0.057-0.072 R (2 photo px): one ray weight w = 0.066 R drawn (bead diameter, bar breadth, twice the half ray).

SYSTEMS, NAMED BEFORE SCORING. Seven lengths are snapped to the nearest value of each system, as fractions of b (half the short
diagonal): disc radius, circle A, ring outer radius, moon step, bar-ray tip, upright-ray tip, blade-ray tip.
  S1 halves/quarters/eighths k/8 | S2 thirds/sixths k/6 | S3 module: frame / thinnest stroke = 37, over 12 - not applicable, not tried |
  S4 root-2 .1464 .2071 .2929 .4142 .5 .5858 .7071 .8536 | S5 root-3 .1340 .2113 .2887 .4226 .5 .5774 .7113 .8660 |
  S6 golden .0902 .1459 .2361 .3820 .4472 .5279 .6180 .7639 .8541 | S7 sevenths k/7 (CONTROL).
Frame ratio a/b tested against 4/3, 1.376 (54 deg), 1.414, 1.5 - but it rests on the borrowed ASPECT.
Scores are computed live on every run (tools/verify_fill.py at the fixed POSE) and written into the first grid note and params."""
import sys, os, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from builderA_lib import *
from fixer2_lib import *
from geom import cc2
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
ID = "p026-05"; SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); SHEAR = 1.7; EPS = 1.0; PX = 0.029; OV = 0.004
ARCFIT = {"arcfit.py free, tol 6.4 frame px = 1 photo px (whole mark, letters included; 18 arcs + 76 lines)": (0.9479, 0.208, 0.0)}      # filled below from a CLI run of 2026-12-06
BEFORE = dict(points=318, iou=0.9653, edge=0.104)
# ---------------- measure: rhombus (four least-squares sides), then everything in rhombus-centred coordinates
def rhombus(cs):
    rh = cs[0]; lets = sorted([k for k in cs if k["depth"] == 0 and k is not rh], key=lambda k: k["bbox"][0])
    base = float(np.median([k["bbox"][3] for k in lets])); capl = float(np.median([k["bbox"][1] for k in lets]))
    p = rh["pts"]; p = p[p[:, 1] < capl - 0.04]
    b0 = [float(p[:, 0].min()), float(p[:, 1].min()), float(p[:, 0].max()), float(2 * p[p[:, 0].argmin(), 1] - p[:, 1].min())]; mx, my = (b0[0] + b0[2]) / 2, (b0[1] + b0[3]) / 2; a0, h0 = (b0[2] - b0[0]) / 2, (b0[3] - b0[1]) / 2
    keep = (np.abs(p[:, 0] - mx) < a0 - 0.12) & (np.abs(p[:, 1] - my) < h0 - 0.12); lines = {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            q = p[keep & (np.sign(p[:, 0] - mx) == sx) & (np.sign(p[:, 1] - my) == sy)]; m, d, e = fit_line(q); lines[(sx, sy)] = (m, d)
    def meet(l1, l2):
        (m1, d1), (m2, d2) = l1, l2; t = np.linalg.solve(np.stack([d1, -d2], 1), m2 - m1); return m1 + t[0] * d1
    Lf, Rt, Tp, Bt = meet(lines[(-1, -1)], lines[(-1, 1)]), meet(lines[(1, -1)], lines[(1, 1)]), meet(lines[(-1, -1)], lines[(1, -1)]), meet(lines[(-1, 1)], lines[(1, 1)])
    c = (Lf + Rt + Tp + Bt) / 4; a = float(np.hypot(*(Rt - Lf))) / 2; b = float(np.hypot(*(Bt - Tp))) / 2
    V = [(c[0] - a, c[1]), (c[0], c[1] - b), (c[0] + a, c[1]), (c[0], c[1] + b)]; off = max(float(np.hypot(*(np.array(v) - w))) for v, w in zip(V, (Lf, Tp, Rt, Bt)))
    return c, a, b, off, capl, base, rh, lets
g0 = load(SCAN); c0 = rhombus(contours_img(g0, amin=20))[0]; gs = shifted(g0, c0[0], c0[1]); cs = contours_img(gs, amin=20)
c1, A_, B_, OFF, CAPL, BASE, RH, LETS = rhombus(cs); POSE = f"1,0,{c0[0] * R0:.2f},{c0[1] * R0:.2f}"
LH = [k for k in cs if k["depth"] == 1 and k["bbox"][1] > 0.4]                                            # counters of the letters
gm = (gs + np.roll(gs[::-1, :], 1, 0)) / 2; cm = contours_img(gm, amin=15)                               # mirror mean across the long diagonal
H = [k for k in cm if k["depth"] == 1 and abs(k["bbox"][1]) < 0.56 and abs(k["bbox"][3]) < 0.56 and k["bbox"][0] > -0.6]
sun = max(H, key=lambda k: k["area"]); moon = [k for k in H if k["bbox"][0] > 0.05][0]; disc = [k for k in H if k is not sun and k is not moon][0]
rad = lambda p: np.hypot(p[:, 0], p[:, 1])
ps, pm, pd = sun["pts"], moon["pts"], disc["pts"]
RA_sun = float(np.median(rad(ps)[(rad(ps) > 0.24) & (rad(ps) < 0.283) & (ps[:, 0] < -0.06)])); RA_moon = float(np.median(rad(pm)[rad(pm) < 0.283]))
M = dict(rd=float(np.median(rad(pd)[pd[:, 0] < -0.04])), rA=(RA_sun + RA_moon) / 2, rO=float(np.median(rad(ps)[(rad(ps) > 0.287) & (rad(ps) < 0.318) & (ps[:, 0] < -0.06)])))
(mcx, _), mr, _ = fit_circle(pm[rad(pm) > 0.30]); M.update(moon_c=mcx, moon_r=mr, moon_w=float(pm[:, 0].max()) - M["rA"])
# rays (scratch run of 2026-12-06 on the mirror mean; angle of the axis above the horizontal, tip radius, breadth; R)
RAYS = dict(blade=(11.45, 0.515, 0.064), bar=(36.0, 0.387, 0.062), bead=(64.5, 0.374, 0.066), upright=(86.6, 0.435, 0.036))
HB = 4.15; TS = 0.458                   # blade: half its opening angle (its edges are radial, measured at 7.3 and 15.6 deg); radius where its upper edge ends (the lower runs on to the tip)
W = 0.066; STEP = 180 / 7
SYSTEMS = {"S1 quarters + eighths": [k / 8 for k in range(1, 9)], "S2 thirds + sixths": [k / 6 for k in range(1, 7)],
           "S4 root-2": [.1464, .2071, .2929, .4142, .5, .5858, .7071, .8536], "S5 root-3": [.1340, .2113, .2887, .4226, .5, .5774, .7113, .8660],
           "S6 golden": [.0902, .1459, .2361, .3820, .4472, .5279, .6180, .7639, .8541], "S7 sevenths (control)": [k / 7 for k in range(1, 8)]}
def numbers(kind):
    """the lengths and angles of one variant"""
    n = dict(rd=M["rd"], rA=M["rA"], rO=M["rO"], tb=RAYS["bar"][1], tu=RAYS["upright"][1], tl=RAYS["blade"][1])
    if kind == "free": n.update(d=M["moon_c"], rM=M["moon_r"], ang=[RAYS[k][0] for k in ("blade", "bar", "bead", "upright")], w=[RAYS["bar"][2], RAYS["bead"][2], RAYS["upright"][2]], bead_c=RAYS["bead"][1] - RAYS["bead"][2] / 2)
    else: n.update(d=M["moon_w"], rM=None, ang=[STEP / 2, 1.5 * STEP, 2.5 * STEP, 90.0], w=[W, W, W / 2], bead_c=None)
    n["miss"] = 0.0
    if kind in SYSTEMS:
        for k in ("rd", "rA", "rO", "d", "tb", "tu", "tl"):
            v = min(SYSTEMS[kind], key=lambda f: abs(f * B_ - n[k])) * B_; n["miss"] = max(n["miss"], abs(v - n[k])); n[k] = v
    if kind == "drawn, moon radius free": n.update(d=M["moon_c"], rM=M["moon_r"])
    if n["rM"] is None: n["rM"] = n["rA"]
    if n["bead_c"] is None: n["bead_c"] = n["rO"] + n["w"][1] / 2
    return n
def arc_near(c, r, p0, p1, hint):
    """the arc of circle (c, r) from p0 to p1 whose middle lies nearer to hint"""
    best = None
    for ccw in (False, True):
        s = arc_pp(c, r, p0, p1, ccw); am = math.radians((s["a0"] + s["a1"]) / 2); m = (c[0] + r * math.cos(am), c[1] + r * math.sin(am)); dd = math.hypot(m[0] - hint[0], m[1] - hint[1])
        if best is None or dd < best[0]: best = (dd, s)
    return best[1]
def pol(r, deg): return (-r * math.cos(math.radians(deg)), -r * math.sin(math.radians(deg)))       # deg above the left horizontal
def parts(n):
    """upper half (y <= 0) of sun and moon; returns unit items of the sun, the moon half, and the guides"""
    rd, rA, rO, d, rM = n["rd"], n["rA"], n["rO"], n["d"], n["rM"]; O = (0.0, 0.0); xo = lambda r: math.sqrt(r * r - OV * OV); ri = rO - 0.012
    ring = pth([arc_pp(O, rO, (-xo(rO), OV), (0, -rO)), ln((0, -rO), (0, -rA)), arc_pp(O, rA, (0, -rA), (-xo(rA), OV), ccw=True), ln((-xo(rA), OV), (-xo(rO), OV))], "paper")
    dsc = pth([arc_pp(O, rd, (-xo(rd), OV), (0, -rd)), ln((0, -rd), (0, OV)), ln((0, OV), (-xo(rd), OV))], "paper")
    up = polyline([(-n["w"][2], -ri), (-n["w"][2], -n["tu"]), (0, -n["tu"]), (0, -ri)], "paper")
    a_b = n["ang"][2]; bc = pol(n["bead_c"], a_b); bead = {"t": "circle", "c": P2(bc), "r": r5(n["w"][1] / 2), "fill": "paper"}
    a_w = n["ang"][1]; u = pol(1, a_w); nrm = (-u[1], u[0]); h = n["w"][0] / 2
    bar = polyline([(u[0] * ri + nrm[0] * h, u[1] * ri + nrm[1] * h), (u[0] * n["tb"] + nrm[0] * h, u[1] * n["tb"] + nrm[1] * h), (u[0] * n["tb"] - nrm[0] * h, u[1] * n["tb"] - nrm[1] * h), (u[0] * ri - nrm[0] * h, u[1] * ri - nrm[1] * h)], "paper")
    al, au = n["ang"][0] - HB, n["ang"][0] + HB                                    # the blade: a radial sector with an oblique end
    blade = polyline([pol(ri, al), pol(n["tl"], al), pol(TS * n["tl"] / RAYS["blade"][1], au), pol(ri, au)], "paper")
    tip = min(cc2(O, rA, (d, 0), rM), key=lambda p: p[1]); P0 = (xo(rA), OV); P1 = (d + xo(rM), OV)
    mn = pth([arc_pp(O, rA, P0, tip, ccw=True), arc_pp((d, 0), rM, tip, P1), ln(P1, P0)], "paper")
    return [ring, dsc, up, bead, bar, blade], mn, dict(bead_c=bc, tip=tip, al=al, au=au)
def letters():
    u = {"t": "poly", "pts": clip_poly(approx(RH, EPS), 0, -1, -(CAPL - 0.012)), "fill": "ink"}            # the U, cut from the merged contour at the cap line
    return [poly_of(k, EPS) for k in LETS[:3]] + [u] + [poly_of(k, EPS) for k in LETS[3:]] + [poly_of(k, 0.8) for k in LH]
V = [(-A_, 0), (0, -B_), (A_, 0), (0, B_)]
def spec_of(kind, note1="", extra=None):
    n = numbers(kind); unit, mn, G = parts(n); rd, rA, rO, d, rM = n["rd"], n["rA"], n["rO"], n["d"], n["rM"]; my = mirror_y
    dirs = [ln(pol(rO, a), pol(t + 0.03, a)) for a, t in zip(n["ang"], (n["tl"], n["tb"], n["bead_c"] + n["w"][1] / 2, n["tu"]))]
    g_dirs = dirs
    kit = [gcirc(G["bead_c"], n["w"][1] / 2), gdot(G["bead_c"]), ln((0, 0), pol(n["tl"] + 0.03, G["al"])), ln((0, 0), pol(n["tl"] + 0.03, G["au"]))]
    steps = [
        step("grid", "Frame: the rhombus on its two diagonals", note1 or "x",
             [L((-A_ - 0.05, 0), (A_ + 0.05, 0)), L((0, -B_ - 0.05), (0, B_ + 0.05)), gdot((0, 0))] + [gdot(v) for v in V] + [L(V[i], V[(i + 1) % 4]) for i in range(4)]),
        step("grid", "Three circles on the centre",
             f"Compass on the rhombus centre. Circle A, radius {rA:.3f} R (measured from the scan: {RA_sun:.3f} on the sun side, {RA_moon:.3f} on the moon side - one circle serves both: rule, shared centre). "
             f"Outside it the ring's outer circle, {rO:.3f} R; inside it the half-disc's circle, {rd:.3f} R (both measured). As parts of b they are {rd / B_:.2f}, {rA / B_:.2f} and {rO / B_:.2f}: "
             f"no ratio is claimed - one photo pixel is {PX / B_:.3f} of b.", [gcirc((0, 0), rd), gcirc((0, 0), rA), gcirc((0, 0), rO)]),
        step("grid", "Moon: circle A stepped along the long diagonal",
             f"The same compass opening ({rM:.3f} R), its point moved {d:.3f} R to the right along the long diagonal. Where the two circles cross are the horns of the moon. "
             f"Measured on its own, the outer edge is a circle of {M['moon_r']:.3f} R centred {M['moon_c']:.3f} R to the right: the same size within half a photo pixel, so it is drawn as the same circle. "
             f"The step is measured from the crescent's breadth ({M['moon_w']:.3f} R, about a third of the radius; the scan cannot tell a third from 0.3 or 0.35).",
             [gdot((d, 0)), gcirc((d, 0), rM), gdot(G["tip"]), gdot((G["tip"][0], -G["tip"][1]))]),
        step("grid", "Ray axes: seven equal steps over the half circle",
             f"Eight rays, so seven gaps: the left half circle is stepped into seven equal parts with dividers (180/7 = {STEP:.2f} degrees; sevenths have no exact ruler-and-compass construction - "
             f"dividers by trial is how a draughtsman does it). The upright rays sit on the short diagonal and show only their left half. Measured axes: {RAYS['blade'][0]}, {RAYS['bar'][0]}, {RAYS['bead'][0]} degrees above the horizontal; "
             f"the equal steps give {STEP / 2:.1f}, {1.5 * STEP:.1f}, {2.5 * STEP:.1f} - at most 2.6 degrees = 0.017 R off (0.6 photo px). Controls: steps of 30 degrees miss by up to 11 degrees, steps of 22.5 by up to 11.3. "
             f"So: drawn as seven equal steps; the upper quarter is drawn, then mirrored.", g_dirs + [my(i) for i in g_dirs], unit=len(g_dirs), repeat={"mirror": 0}),
        step("grid", "Ray kit: bead circle and blade edges",
             f"One ray weight, {W:.3f} R (measured breadths {RAYS['bar'][2]}, {RAYS['bead'][2]} and twice {RAYS['upright'][2]} R: two photo pixels, so one weight is drawn). "
             f"Bead: a circle of that diameter, tangent to the ring's outer circle on its axis (rule: centre {n['bead_c']:.3f} R out = ring radius + bead radius). "
             f"Blade: its two long edges are rays from the centre, {HB:g} degrees either side of its axis (measured: the edges run at 7.3 and 15.6 degrees and point at the centre within half a degree). "
             f"The dark slit along the long diagonal is what is left between the blade and its mirror image.",
             kit + [my(i) for i in kit], unit=len(kit), repeat={"mirror": 0}),
        step("grid", "Lettering band", f"Two horizontals for the name, measured from the scan: cap line {CAPL:.3f} R and base line {BASE:.3f} R below the long diagonal, a band {BASE - CAPL:.3f} R high "
             f"(about seven photo pixels), starting {CAPL - B_:+.3f} R from the rhombus's lower corner.", [L((-A_, CAPL), (A_, CAPL)), L((-A_, BASE), (A_, BASE))]),
        step("shape", "Rhombus", f"Solid, ruled through the four marks on the diagonals. The sides fitted to the scan one by one meet within {OFF:.3f} R of these corners.", [polyline(V, "ink")]),
        step("shape", "Sun: upper half, then mirrored",
             f"White on the rhombus, left of the short diagonal. Quarter ring between circle A and the {rO:.3f} circle; quarter disc of {rd:.3f} R; then four rays on the stepped axes: "
             f"the half upright ray against the short diagonal (to {n['tu']:.3f} R), a bead, a straight bar (to {n['tb']:.3f} R) and the blade - a narrow sector cut off obliquely, its lower edge running to {n['tl']:.3f} R, its upper to {TS:.3f} R. "
             f"Ray lengths are measured. The rays are one to two photo pixels across: bead, bar and sector are the simplest shapes that agree with the scan, not a reading of their exact outline. "
             f"The whole upper half is then flipped across the long diagonal.", unit + [my(i) for i in unit], unit=len(unit), repeat={"mirror": 0}),
        step("shape", "Moon: upper half, then mirrored", f"White, right of the short diagonal: the sickle between circle A and its stepped copy, from the horn down to the long diagonal; then flipped. Two arcs, the horn is their computed crossing.",
             [mn, my(mn)], unit=1, repeat={"mirror": 0}),
        step("shape", "DEGUSSA", "The seven letters: outline TRACED from the scan, not constructed - they are about seven photo pixels high, too small to read their arcs. In the photo the U runs into the rhombus's lower corner; it is cut off at the cap line.", letters()),
    ]
    P = dict(rebuilt="fixer2 2026-12-06, DESIGN-RULES", rh_centre_in_scan=[r4(c0[0]), r4(c0[1])], pose=POSE, half_long=r4(A_), half_short=r4(B_), ratio=r4(A_ / B_), corner_miss=r4(OFF), cap=r4(CAPL), base=r4(BASE), shear_deg=SHEAR,
             photo_pixel_R=PX, circle_A=r4(rA), ring_outer=r4(rO), disc=r4(rd), moon_step=r4(d), ray_step_deg=round(STEP, 3), ray_weight=W, rays_measured=RAYS, variant=kind, before=BEFORE)
    if extra: P.update(extra)
    sp = meta(ID, 26, "pages/p013.jpeg", [234, 501, 301, 564], 5, "DEGUSSA rhombus with sun and moon (Schulpig)", CAP, "rhombus + circles, mirror unit; lettering traced", 1, P, steps); return sp
if __name__ == "__main__":
    res = {}
    for kind in ["free", "drawn", "drawn, moon radius free"] + list(SYSTEMS):
        m = score_spec(spec_of(kind), SCAN, POSE); res[kind] = (m["iou"], m["edge_pct"], round(numbers(kind)["miss"] / PX, 2)); print(kind, res[kind])
    for k, v in ARCFIT.items():
        if v: res[k] = v
    fr, dr = res["free"], res["drawn"]; guard = dr[0] >= fr[0] - 0.01 and dr[1] <= fr[1] + 0.15
    sy = {k: v for k, v in res.items() if k in SYSTEMS}; ctl = res["S7 sevenths (control)"]
    ratio = A_ / B_
    note1 = (f"The frame is the rhombus itself: half the long diagonal {A_:.3f} R, half the short one b = {B_:.3f} R (both measured; ratio {ratio:.3f}, side angle {math.degrees(math.atan2(B_, A_)):.1f} degrees - "
             f"nearest simple ratio 4 : 3 = 1.333, which this scan cannot tell from 1.376 or 1.4, and the ratio rests on a stretch correction borrowed from another mark). The two diagonals are its centre lines; the long one is the mirror axis of everything inside. "
             f"System chosen: NO proportional system - a construction instead: one circle shared by sun and moon, the moon as that circle stepped sideways, eight rays on seven equal steps, one ray weight, mirror across the long diagonal; "
             f"the radii themselves stay measured. Scores against the scan (IoU / edge % R, fixed pose): old traced outline {BEFORE['iou']:.3f} / {BEFORE['edge']:.2f}; a free arc-and-line fit at one photo pixel (tools/arcfit.py) 0.948 / 0.21; this model with every number free {fr[0]:.3f} / {fr[1]:.2f}; the same with only the moon's outer radius left free {res['drawn, moon radius free'][0]:.3f} / {res['drawn, moon radius free'][1]:.2f}; this drawing {dr[0]:.3f} / {dr[1]:.2f} "
             f"({'inside' if guard else 'OUTSIDE'} the guard). Tried on top of it, seven lengths snapped to fractions of b: "
             + "; ".join(f"{k[3:]} {v[0]:.3f} / {v[1]:.2f} (worst move {v[2]:.1f} photo px)" for k, v in sy.items())
             + f". The control built on sevenths scores like the others, and every system moves each length by less than about one photo pixel, so the scan cannot tell them apart: none is claimed. (A module was not tried: frame / thinnest stroke is 37, over 12.)")
    spec = spec_of("drawn", note1, dict(scores={k: dict(iou=v[0], edge_pct=v[1], worst_move_photo_px=v[2]) for k, v in res.items()}, passed_guard=bool(guard)))
    write(spec, "shapes/p026/" + ID + ".json", SCAN, POSE, "the levelled scan, fixed pose (spec centred on the rhombus centre); lettering is traced so its share of the score is circular")
