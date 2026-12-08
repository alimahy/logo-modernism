"""Book p.26, mark 6 (middle column, top) - monogram of four letter blocks (M B over B W), Johannes Molzahn, 1920s (page caption 12).
pages/p013.jpeg crop 337,60,406,130; prep.py window 301, INK=0.5, ASPECT="1.052,0" (an estimate - the mark has no circle); the scan
on disk is levelled by SHEAR -4.7 deg (logs/builderA.md - do NOT re-run prep). 61 x 62 px in the photo: ONE PHOTO PIXEL = 0.026 R.

REBUILT 2026-12-06 by fixer2 after agents/DESIGN-RULES.md (was: traced half-turn unit, 154 traced points).
The scan is averaged with its own half-turn about the best centre (the two halves agree at IoU 0.92) and measured there.

DESIGNER LOGIC READ FROM THE SCAN
- half-turn symmetry: upper half (M, B) is the unit; the lower half (B, W) is the unit turned 180 degrees.
- ONE stroke weight and it equals the gap: B's bars are 0.137, 0.136, 0.136 R, its slots 0.123, 0.127 R; M's stems 0.150, 0.145 R, its
  gaps 0.109-0.132 R (ink a little fatter than paper everywhere, by under one photo pixel: ink spread, not a second weight).
- the B is 6 x 5 strokes (0.805 x 0.655 R), the M block 5 x 6 (0.659 x 0.795 R): the same block turned a quarter. The four blocks
  form a pinwheel inside a square of 12 strokes (1.61 x 1.59 R).
- the M is the B's own figure turned a quarter and CUT OUT of its block: white arches where the B has black lobes, black stems where
  the B has white slots. Lobes and arches are half circles of 1.5 strokes, slot and stem ends half circles of 0.5 stroke on the SAME
  centres (concentric: that is what keeps the stroke weight round the bend).

SYSTEMS, NAMED BEFORE SCORING. The module is chosen by DESIGN-RULES section 8 before looking at positions: frame / thinnest stroke
= 1.60 / 0.13 = 12.3 -> n = 12, u = frame / 12, every length a whole or half module, ONE number in the drawing (u).
  free: the same outline with every edge, centre and radius at its measured value (31 numbers) - the guard's baseline
  (tools/arcfit.py cannot serve here: at any tolerance it bridges the blocks with chords across the mark).
  n = 12 module (the candidate) | controls: the free numbers snapped to half modules of n = 11, n = 13 and n = 7 (sevenths).
  Halves / quarters / thirds are contained in n = 12 and cannot place a stroke edge on their own; root-2, root-3 and golden values have
  no meaning on a rectilinear one-weight lattice and were not tried.
Scores are computed live on every run (tools/verify_fill.py, fixed POSE) and written into the first grid note and params."""
import sys, os, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from builderA_lib import *
from fixer2_lib import *
from geom import cc2
ID = "p026-06"; SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); SHEAR = -4.7; PX = 0.026
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
BEFORE = dict(points=154, iou=0.9454, edge=0.188)
g = load(SCAN); CX, CY, _ = best_centre(g, "turn", 0.05); POSE = f"1,0,{CX * R0:.1f},{CY * R0:.1f}"
cs = contours_img(turn_mean(shifted(g, CX, CY)), amin=20); bb = bbox_all(cs)
big = cs[0]["pts"]; up = lambda k: k["bbox"][3] < 0.02
stems_c = sorted([k for k in cs[1:] if k["depth"] == 0 and up(k)], key=lambda k: -k["bbox"][0]); slots_c = sorted([k for k in cs if k["depth"] == 1 and up(k)], key=lambda k: k["bbox"][1])
def circ_fit(sel): (x, y), r, e = fit_circle(big[sel]); return (x, y, r)
x, y = big[:, 0], big[:, 1]
FREE = dict(x0=0.0,
    lob=[circ_fit((x > 0.62) & (y > -0.66) & (y < -0.37)), circ_fit((x > 0.62) & (y > -0.29) & (y < -0.03))],
    slots=[((k["bbox"][0]), k["bbox"][2], (k["bbox"][1] + k["bbox"][3]) / 2, k["bbox"][3] - k["bbox"][1]) for k in slots_c],
    stems=[((k["bbox"][0] + k["bbox"][2]) / 2, k["bbox"][2] - k["bbox"][0], k["bbox"][3], k["bbox"][1]) for k in stems_c],
    arch=[circ_fit((y < -0.62) & (y > -0.787) & (x > -0.32) & (x < -0.014)), circ_fit((y < -0.62) & (y > -0.787) & (x < -0.34) & (x > -0.647))],
    top=float(np.median(y[(y < -0.785) & (x < -0.05)])), left=float(np.median(x[(x < -0.64) & (x > -0.68) & (y < -0.66)])))
FRAME = ((bb[2] - bb[0]) + (bb[3] - bb[1])) / 2; U = FRAME / 12
def module(u):
    return dict(x0=0.0, lob=[(4.5 * u, -3.5 * u, 1.5 * u), (4.5 * u, -1.5 * u, 1.5 * u)], slots=[(u, 5 * u, -3.5 * u, u), (u, 5 * u, -1.5 * u, u)],
                stems=[(-1.5 * u, u, -u, -5 * u), (-3.5 * u, u, -u, -5 * u)], arch=[(-1.5 * u, -4.5 * u, 1.5 * u), (-3.5 * u, -4.5 * u, 1.5 * u)], top=-6 * u, left=-5 * u)
def snapped(n):
    h = FRAME / n / 2; s = lambda v: round(v / h) * h; f = lambda t: tuple(s(v) for v in t)
    q = dict(x0=0.0, lob=[f(t) for t in FREE["lob"]], slots=[f(t) for t in FREE["slots"]], stems=[f(t) for t in FREE["stems"]], arch=[f(t) for t in FREE["arch"]], top=s(FREE["top"]), left=s(FREE["left"]))
    q["slots"] = [(a, b, c, max(d, h)) for a, b, c, d in q["slots"]]; q["stems"] = [(a, max(b, h), c, d) for a, b, c, d in q["stems"]]; return q
def unit(q):
    """upper half: B (right quarter) and M (left quarter) as closed paths"""
    (ax, ay, ar), (bx, by, br) = q["lob"]; x0 = q["x0"]; N = max(cc2((ax, ay), ar, (bx, by), br), key=lambda p: p[0])
    body = pth([ln((x0, by + br), (x0, ay - ar)), ln((x0, ay - ar), (ax, ay - ar)), arc_pp((ax, ay), ar, (ax, ay - ar), N), arc_pp((bx, by), br, N, (bx, by + br)), ln((bx, by + br), (x0, by + br))], "ink")
    slots = [pth([ln((xl, yc - h / 2), (xr - h / 2, yc - h / 2)), arc_pp((xr - h / 2, yc), h / 2, (xr - h / 2, yc - h / 2), (xr - h / 2, yc + h / 2)), ln((xr - h / 2, yc + h / 2), (xl, yc + h / 2)), ln((xl, yc + h / 2), (xl, yc - h / 2))], "paper") for xl, xr, yc, h in q["slots"]]
    (cx1, cy1, r1), (cx2, cy2, r2) = q["arch"]; Rm, Lm = cx1 + r1, cx2 - r2; Nm = min(cc2((cx1, cy1), r1, (cx2, cy2), r2), key=lambda p: p[1])
    block = polyline([(q["left"], 0), (q["left"], q["top"]), (x0, q["top"]), (x0, 0)], "ink")
    m = pth([ln((Rm, 0), (Rm, cy1)), arc_pp((cx1, cy1), r1, (Rm, cy1), Nm, ccw=True), arc_pp((cx2, cy2), r2, Nm, (Lm, cy2), ccw=True), ln((Lm, cy2), (Lm, 0)), ln((Lm, 0), (Rm, 0))], "paper")
    stems = [pth([ln((xc - w / 2, yb), (xc - w / 2, yt + w / 2)), arc_pp((xc, yt + w / 2), w / 2, (xc - w / 2, yt + w / 2), (xc + w / 2, yt + w / 2)), ln((xc + w / 2, yt + w / 2), (xc + w / 2, yb)), ln((xc + w / 2, yb), (xc - w / 2, yb))], "ink") for xc, w, yb, yt in q["stems"]]
    return [body] + slots, [block, m] + stems
def u_ls():
    """the module that fits the 31 measured numbers best (least squares), instead of bounding box / 12 (the box includes the ink spread)"""
    m1 = module(1.0); A = []; Y = []
    for k in ("lob", "slots", "stems", "arch"):
        for t1, t2 in zip(FREE[k], m1[k]): A += list(t2); Y += list(t1)
    A += [m1["top"], m1["left"]]; Y += [FREE["top"], FREE["left"]]; A, Y = np.array(A), np.array(Y); return float((A * Y).sum() / (A * A).sum())
UL = u_ls()
def module_hair(u, e):
    """module lattice with the M figure (arches and stem heads) sunk by e: the hairline of black the scan shows above the arches"""
    q = module(u); q["arch"] = [(x, y + e, r) for x, y, r in q["arch"]]; q["stems"] = [(xc, w, yb, yt + e) for xc, w, yb, yt in q["stems"]]; return q
def kit_measured():
    """the construction RULES with measured numbers (12): equal slots, equal stems, lobes concentric with the slot ends and equal, arches concentric
    with the stem heads and tangent to the block's sides (centre line; left edge), lower lobe tangent to the level centre line."""
    F = FREE; h = (F["slots"][0][3] + F["slots"][1][3]) / 2; xl = (F["slots"][0][0] + F["slots"][1][0]) / 2; xr = (F["slots"][0][1] + F["slots"][1][1]) / 2; xc = xr - h / 2
    y1 = F["slots"][0][2]; rl = ((bb[2] - xc) + (abs(F["lob"][0][1] - F["lob"][0][2]) - abs(y1)) + abs(F["slots"][1][2])) / 3; y2 = -rl      # lobe radius: mean of its three clearances (right, top, bottom)
    w = (F["stems"][0][1] + F["stems"][1][1]) / 2; yb = (F["stems"][0][2] + F["stems"][1][2]) / 2; yt = (F["stems"][0][3] + F["stems"][1][3]) / 2; yh = (yt + w / 2 + F["arch"][0][1] + F["arch"][1][1]) / 3
    x1, x2 = F["stems"][0][0], F["stems"][1][0]; ra = abs(x1)
    return dict(x0=0.0, lob=[(xc, y1, rl), (xc, y2, rl)], slots=[(xl, xr, y1, h), (xl, xr, y2, h)], stems=[(x1, w, yb, yh - w / 2), (x2, w, yb, yh - w / 2)], arch=[(x1, yh, ra), (x2, yh, abs(F["left"] - x2))], top=F["top"], left=F["left"])       # each arch touches its side: the centre line, the block's left edge
def spec_of(q, note1="x", extra=None, kind="module"):
    Bp, Mp = unit(q); t = turn180; u = UL if kind == "module" else U; h = 6 * u; M_ = lambda v: f"{abs(v) / u:.2f}"
    (ax, ay, ar), (bx, by, br) = q["lob"]; (c1x, c1y, r1), (c2x, c2y, r2) = q["arch"]; s1, s2 = q["slots"]; t1, t2 = q["stems"]; Btop, Brt = ay - ar, max(ax + ar, bx + br)
    ticks = [L((-h + k * u, -h - 0.03), (-h + k * u, -h + 0.03)) for k in range(1, 12)]
    blocks = [L((q["left"], q["top"]), (q["left"], 0)), L((q["left"], q["top"]), (0, q["top"])), L((0, Btop), (Brt, Btop)), L((Brt, Btop), (Brt, 0))]
    axes = [L((0, s1[2]), (Brt, s1[2])), L((0, s2[2]), (Brt, s2[2])), L((s1[0], Btop), (s1[0], 0)), L((ax, Btop), (ax, 0)),
            L((t1[0], q["top"]), (t1[0], 0)), L((t2[0], q["top"]), (t2[0], 0)), L((q["left"], t1[2]), (0, t1[2])), L((q["left"], c1y), (0, c1y))]
    cen = [(ax, ay, ar, s1[3] / 2, s1[1] - s1[3] / 2, s1[2]), (bx, by, br, s2[3] / 2, s2[1] - s2[3] / 2, s2[2]), (c1x, c1y, r1, t1[1] / 2, t1[0], t1[3] + t1[1] / 2), (c2x, c2y, r2, t2[1] / 2, t2[0], t2[3] + t2[1] / 2)]
    kit = [gcirc((a, b_), r) for a, b_, r, _, _, _ in cen] + [gcirc((x_, y_), r) for _, _, _, r, x_, y_ in cen] + [gdot((a, b_)) for a, b_, _, _, _, _ in cen]
    if kind != "module": kit += [gdot((x_, y_)) for a, b_, _, _, x_, y_ in cen if math.hypot(a - x_, b_ - y_) > 1e-6]
    exact = kind == "module"; how = "" if exact else " Positions here are the measured ones, given in modules; the lattice value is the nearest half module."
    steps = [
        step("grid", "Frame: a square and its centre lines", note1, [L((-h, -h), (h, -h)), L((h, -h), (h, h)), L((h, h), (-h, h)), L((-h, h), (-h, -h)), L((-h, 0), (h, 0)), L((0, -h), (0, h)), gdot((0, 0))]),
        step("grid", "Twelve equal parts", f"The side is halved (the centre line), each half halved again, and each quarter cut in three (the thirds construction, or three steps of the dividers): twelve modules of u = {u:.4f} R - about five photo pixels. "
             f"One module is the stroke weight and the gap. Marked on the top edge; the same parts serve the upright side.", ticks),
        step("grid", "Blocks: 5 x 6 and 6 x 5 modules", f"The upper half holds two blocks that meet on the upright centre line: left, the M, {M_(q['left'])} modules wide and {M_(q['top'])} high (lattice: 5 x 6); right, the B, {M_(Brt)} wide and {M_(Btop)} high (lattice: 6 x 5) - the same block turned a quarter. "
             "Both stand on the level centre line. The half-turn of this pair fills the lower half, so the four blocks run round the centre like a pinwheel." + how, blocks + [t(i) for i in blocks], unit=len(blocks), repeat={"n": 2}),
        step("grid", "Letter lines", f"B: two level lines {M_(s2[2])} and {M_(s1[2])} modules up (the axes of its two slots; lattice 1.5 and 3.5), an upright {M_(s1[0])} modules in (where the slots begin; lattice 1) and one {M_(ax)} modules in (the centres of the round ends; lattice 4.5). "
             f"M: the same four lines turned a quarter - uprights {M_(t1[0])} and {M_(t2[0])} modules left of the centre line (the stem axes; lattice 1.5 and 3.5), a level line {M_(t1[2])} modules up (the stems' feet; lattice 1) and one {M_(c1y)} modules up (the centres; lattice 4.5).",
             axes + [t(i) for i in axes], unit=len(axes), repeat={"n": 2}),
        step("grid", "Kit: two circles on each centre", f"Compass on the four crossings: a large circle (the outside of a lobe or an arch: {M_(ar)} and {M_(r1)} modules; lattice 1.5) and a small one (the end of a slot or a stem: {M_(s1[3] / 2)} and {M_(t1[1] / 2)}; lattice 0.5). "
             + ("Same centre, radii one stroke apart: rule - that is what keeps the stroke weight constant round the bend. The large circles touch the block's sides (tangent)." if kind != "free" else "In this free fit each circle keeps its own measured centre and radius; they are concentric only within about a photo pixel."),
             kit + [t(i) for i in kit], unit=len(kit), repeat={"n": 2}),
        step("shape", "B: body with two lobes, two slots", "Solid body: the block's straight left side, top and bottom, and two round lobes on the right; where the two lobe circles cross is the notch (computed crossing). "
             "Two white slots, square at the left, round at the right. Bars and slots alternate - five strokes of height.", Bp + [t(i) for i in Bp], unit=len(Bp), repeat={"n": 2}),
        step("shape", "M: the same figure cut out of its block", "The block, solid. Out of it is cut - in white - the B's own body turned a quarter: two arches, open to the centre line below. "
             "What stays black is the three spandrels at the top (and a hairline of black above the arches, about one photo pixel). Into the white go two black stems with round heads: the B's slots turned a quarter. "
             "The white M is therefore drawn by its surroundings, not by an outline of its own.", Mp + [t(i) for i in Mp], unit=len(Mp), repeat={"n": 2}),
    ]
    P = dict(rebuilt="fixer2 2026-12-06, DESIGN-RULES", centre_offset=[round(CX, 4), round(CY, 4)], pose=POSE, shear_deg=SHEAR, frame=[round(v, 3) for v in bb], photo_pixel_R=PX, module_n=12, module_u_box=round(U, 4), module_u_fit=round(UL, 4),
             drawn=kind, measured={k: (v if isinstance(v, float) else [[round(z, 3) for z in t_] for t_ in v]) for k, v in FREE.items()}, before=BEFORE)
    if extra: P.update(extra)
    return meta(ID, 26, "pages/p013.jpeg", [337, 60, 406, 130], 6, "MBBW monogram (Molzahn)", CAP, "one stroke weight on a 12-module square, half-turn unit", 2, P, steps)
if __name__ == "__main__":
    var = {"free": (FREE, "free"), "module": (module_hair(UL, UL / 6), "module"), "module, no hairline": (module(UL), "module"), "kit": (kit_measured(), "kit"),
           "control n = 11": (snapped(11), "free"), "control n = 13": (snapped(13), "free"), "control n = 7 (sevenths)": (snapped(7), "free")}
    res = {}
    for k, (q, kd) in var.items():
        m = score_spec(spec_of(q, kind=kd), SCAN, POSE); res[k] = (m["iou"], m["edge_pct"]); print(k, res[k])
    fr = res["free"]; ok = lambda v: v[0] >= fr[0] - 0.01 and v[1] <= fr[1] + 0.15
    drawn = "module" if ok(res["module"]) else "kit" if ok(res["kit"]) else "free"; guard_module = ok(res["module"])
    mu = module_hair(UL, UL / 6); dev = []
    for k in ("lob", "slots", "stems", "arch"): dev += [abs(a - b) for t1, t2 in zip(FREE[k], mu[k]) for a, b in zip(t1, t2)]
    dev += [abs(FREE["top"] - mu["top"]), abs(FREE["left"] - mu["left"])]
    words = {"module": "the pure 12-module drawing (two numbers: the module and the hairline above the arches)", "kit": "the construction rules with twelve measured numbers (equal slots, equal stems, lobes concentric with the slot ends, arches concentric with the stem heads and touching the block's sides)",
             "free": "the free fit: lines and tangent arcs with all 31 numbers measured"}
    note1 = (f"The mark stands in a square: {bb[2] - bb[0]:.2f} by {bb[3] - bb[1]:.2f} R measured (square within the scan error; the stretch correction of this photo is an estimate). Centre lines and centre: the lower half is the upper half turned 180 degrees about it "
             f"(the scan agrees with its own half-turn at IoU 0.92, which caps every symmetric drawing). The designer's system reads as a square MODULE, n = 12 - picked before looking at positions, from frame / thinnest stroke = {FRAME / 0.13:.1f}: one stroke weight equal to the gap, blocks of 5 x 6 and 6 x 5, "
             f"round ends of 0.5 and 1.5 modules on shared centres. All 31 measured numbers sit within {max(dev):.3f} R of their module values (mean {sum(dev) / len(dev):.3f}; one photo pixel = {PX} R). "
             f"Scores against the scan (IoU / edge % R, fixed pose): old traced outline {BEFORE['iou']:.3f} / {BEFORE['edge']:.2f}; free fit {fr[0]:.3f} / {fr[1]:.2f}; pure module {res['module'][0]:.3f} / {res['module'][1]:.2f} "
             f"({'inside' if guard_module else 'OUTSIDE'} the guard: IoU may be 0.01 lower, edge 0.15 higher); rules with measured numbers {res['kit'][0]:.3f} / {res['kit'][1]:.2f} ({'inside' if ok(res['kit']) else 'OUTSIDE'}). "
             f"Controls, the measured numbers snapped to half modules of other lattices: " + "; ".join(f"{k[8:]} {v[0]:.3f} / {v[1]:.2f}" for k, v in res.items() if k.startswith("control")) +
             f". DRAWN: {words[drawn]}. " + ("" if drawn == "module" else "The pure module drawing is the cleaner reading and beats every control, but it falls outside the guard, so the ink keeps measured values; the lattice is shown as the reading it is. ") +
             "Black is a little fatter than white everywhere (stems 0.15 R against gaps 0.12): ink spread of under a photo pixel. Root-2, root-3 and golden values were not tried: a rectilinear one-weight lattice has no place for them.")
    spec = spec_of(var[drawn][0], note1, dict(scores={k: dict(iou=v[0], edge_pct=v[1]) for k, v in res.items()}, passed_guard=bool(guard_module), worst_dev_R=round(max(dev), 4)), kind=var[drawn][1])
    write(spec, "shapes/p026/" + ID + ".json", SCAN, POSE, "the levelled scan, fixed pose (centre of the half-turn)")
