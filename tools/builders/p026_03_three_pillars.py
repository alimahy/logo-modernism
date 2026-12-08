"""Book p.26, mark 3 (left column) - a dark block with a tower on top and three light pillars; Karl Schulpig, 1920s (caption 12).
pages/p013.jpeg crop 243,302,296,369; prep.py window 301, INK=0.5, ASPECT="1.069,8.5" (stretch of the round mark p026-04, same
column; borrowed, so height/width ratios are about 3 % loose). 46 x 60 px in the photo: 1 px = 0.031 R. No shear correction.
REBUILT 2026-12-06 by fixer1 after agents/DESIGN-RULES.md: no traced polygon left; straight lines and two corner arcs.

WHAT IT IS (tools/arcfit.py --thr 150 --tol 2.5, overlay looked at): FOUR numerals "1" - a dark one (the tower: a stem with a
small flag on its left) standing on the block, and three light ones cut into the block. So the mark is NOT mirror-symmetric
(mirror test: residual 5 times that of p026-01) and no unit + mirror is used.
MEASURED: block x -0.690 .. 0.703, foot 0.740, shoulder level -0.780, right shoulder a quarter circle r 0.21; the left shoulder
is rounder in the scan (one arc r 0.285 leaves 0.7 px). Tower: stem -0.134 .. 0.180, flag out to -0.2025, top -0.985 (the print's
top edge is domed by 1 px, like every short edge here: blur, drawn flat). Slots beside the tower: 0.095 and 0.085 wide, floor
-0.527 / -0.533. Light numerals: stems 0.210, 0.210, 0.214 wide, left edges -0.423, -0.053, 0.318 (pitch 0.370, 0.371), flags
0.071-0.074 out, tops 0.00-0.03, flag undersides slanting 19-28 deg. Feet: left pillar cut from (-0.425, 0.362) to (-0.215, 0.490),
right pillar from (0.317, 0.490) to (0.529, 0.355), middle pillar pointed near (0.04, 0.64).
DESIGNER LOGIC (hypothesis written before scoring): (1) the three light stems have ONE width and ONE pitch; (2) all four
numerals have the same flag; (3) the three feet are cut by ONE V: two straight lines of equal slope meeting on the middle
stem's centre line (left foot line extended reaches the middle pillar at 0.589 - measured 0.584 - and the point at 0.653);
(4) both slots have one width and one floor; (5) both shoulders are rounded with one radius; (6) tower stem = 1.5 light stems.
SYSTEMS, NAMED BEFORE SCORING: each snaps eleven lengths of the logic model (fractions of the frame height H = 1.725 R: stem
0.122, pitch 0.214, flag 0.042, tower stem 0.182, slot 0.052, shoulder radius 0.122, half width 0.404, and from the top:
shoulder 0.119, slot floor 0.264, pillar tops 0.574, V point 0.951) and the V's slope (31.5 deg, tan 0.613) to its own values:
S1 quarters/eighths, which is also S3 the module (H / light stem = 8.2 -> n = 8, chosen before looking at positions) |
S2 thirds/sixths | S4 root-2 (22.5 deg) | S5 root-3 (30 deg) | S6 golden (36 deg) | S7 sevenths (CONTROL).
Guard: IoU at most 0.01 below, edge at most 0.15 % R above the free fit. Scores are computed at every run.
NOT RESOLVED (1-2 photo px), drawn loosely and said so: the small dark wedge at the head of each light numeral (in the scan
three different blobs, and a light speck in the tower: drawn as one slanted dash each), the flag undersides, and whether the
shoulders are cut at 45 deg (as the photo suggests on the left) or rounded - both are scored at every run and the better is drawn."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fixer1_lib import *
ID = "p026-03"; ROOT = os.path.join(HERE, ".."); SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); OUT = os.path.join(ROOT, "shapes", "p026", ID + ".json")
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
PX = 0.031; POSE = "1,0,0,0"
OPTS = [("arc", 0.21), ("arc", 0.25), ("arc", 0.29), ("arc", 0.33), ("cut", 0.12), ("cut", 0.15), ("cut", 0.18), ("cut", 0.21)]     # shoulder: quarter circle of radius r, or a 45 deg cut of size c
def free(sL, sR):
    return dict(block=dict(xl=-0.690, xr=0.703, yb=0.740, ysL=-0.780, ysR=-0.778, sL=sL, sR=sR),
                tower=dict(fx=-0.2025, x0=-0.134, x1=0.180, top=-0.985, yf0=-0.766, yf1=-0.740, sL=-0.229, sR=0.2645, flL=-0.527, flR=-0.533),
                ones=[dict(fx=-0.494, xs=-0.423, xr=-0.213, top=0.015, yf0=0.173, yf1=0.202, feet=[(-0.213, 0.490), (-0.423, 0.362)]),
                      dict(fx=-0.1235, xs=-0.053, xr=0.157, top=0.010, yf0=0.171, yf1=0.194, feet=[(0.157, 0.560), (0.040, 0.642), (-0.053, 0.584)]),
                      dict(fx=0.247, xs=0.3185, xr=0.532, top=0.010, yf0=0.158, yf1=0.196, feet=[(0.532, 0.355), (0.3185, 0.490)])])
LOGIC = dict(xl=-0.690, xr=0.703, yb=0.740, yt=-0.985, ys=-0.779, r=0.21, mode="arc", tx0=-0.134, tw=0.314, hft=0.219, sw=0.090, ysl=-0.530,
             m0=-0.053, p=0.3705, w=0.211, f=0.072, y0=0.012, hf=0.160, tanf=0.36, ay=0.652, tanv=0.613)
SNAPKEYS = ("w", "p", "f", "tw", "sw", "r", "hwid", "d_ys", "d_ysl", "d_y0", "d_ay")
def as_fracs(L):
    H = L["yb"] - L["yt"]; return dict(w=L["w"] / H, p=L["p"] / H, f=L["f"] / H, tw=L["tw"] / H, sw=L["sw"] / H, r=L["r"] / H, hwid=(L["xr"] - L["xl"]) / 2 / H,
                                      d_ys=(L["ys"] - L["yt"]) / H, d_ysl=(L["ysl"] - L["yt"]) / H, d_y0=(L["y0"] - L["yt"]) / H, d_ay=(L["ay"] - L["yt"]) / H)
def from_fracs(L, fr):
    H = L["yb"] - L["yt"]; cx = (L["xl"] + L["xr"]) / 2; L = dict(L)
    L.update(w=fr["w"] * H, p=fr["p"] * H, f=fr["f"] * H, tw=fr["tw"] * H, sw=fr["sw"] * H, r=fr["r"] * H, xl=cx - fr["hwid"] * H, xr=cx + fr["hwid"] * H,
             ys=L["yt"] + fr["d_ys"] * H, ysl=L["yt"] + fr["d_ysl"] * H, y0=L["yt"] + fr["d_y0"] * H, ay=L["yt"] + fr["d_ay"] * H); return L
def derive(L):
    ax = L["m0"] + L["w"] / 2; V = lambda x: L["ay"] - abs(x - ax) * L["tanv"]; ones = []
    for k in (-1, 0, 1):
        xs = L["m0"] + k * L["p"]; xr = xs + L["w"]; feet = [(xr, V(xr))] + ([(ax, L["ay"])] if k == 0 else []) + [(xs, V(xs))]
        ones.append(dict(fx=xs - L["f"], xs=xs, xr=xr, top=L["y0"], yf0=L["y0"] + L["hf"], yf1=L["y0"] + L["hf"] + L["f"] * L["tanf"], feet=feet))
    t = dict(fx=L["tx0"] - L["f"], x0=L["tx0"], x1=L["tx0"] + L["tw"], top=L["yt"], yf0=L["yt"] + L["hft"], yf1=L["yt"] + L["hft"] + L["f"] * L["tanf"],
             sL=L["tx0"] - L["sw"], sR=L["tx0"] + L["tw"] + L["sw"], flL=L["ysl"], flR=L["ysl"])
    return dict(block=dict(xl=L["xl"], xr=L["xr"], yb=L["yb"], ysL=L["ys"], ysR=L["ys"], sL=(L["mode"], L["r"]), sR=(L["mode"], L["r"])), tower=t, ones=ones, apex=(ax, L["ay"]))
def dash(cx, cy, fill, a=0.045, h=0.02, deg=-30):
    u = (math.cos(math.radians(deg)), math.sin(math.radians(deg))); v = (-u[1], u[0])
    return rpath([(cx - a * u[0] - h * v[0], cy - a * u[1] - h * v[1]), (cx + a * u[0] - h * v[0], cy + a * u[1] - h * v[1]), (cx + a * u[0] + h * v[0], cy + a * u[1] + h * v[1]), (cx - a * u[0] + h * v[0], cy - a * u[1] + h * v[1])], fill)
def shapes(g):
    b, t = g["block"], g["tower"]
    cR = [(b["xr"], b["ysR"], b["sR"][1])] if b["sR"][0] == "arc" else [(b["xr"] - b["sR"][1], b["ysR"]), (b["xr"], b["ysR"] + b["sR"][1])]
    cL = [(b["xl"], b["ysL"], b["sL"][1])] if b["sL"][0] == "arc" else [(b["xl"], b["ysL"] + b["sL"][1]), (b["xl"] + b["sL"][1], b["ysL"])]
    verts = [(t["fx"], t["top"]), (t["x1"], t["top"]), (t["x1"], t["flR"]), (t["sR"], t["flR"]), (t["sR"], b["ysR"])] + cR + [(b["xr"], b["yb"]), (b["xl"], b["yb"]),
            ] + cL + [(t["sL"], b["ysL"]), (t["sL"], t["flL"]), (t["x0"], t["flL"]), (t["x0"], t["yf0"]), (t["fx"], t["yf1"])]
    body = rpath(verts); ones = []; wedges = []
    for o in g["ones"]:
        ones.append(rpath([(o["fx"], o["top"]), (o["xr"], o["top"])] + list(o["feet"]) + [(o["xs"], o["yf0"]), (o["fx"], o["yf1"])], "paper"))
        wedges.append(dash(o["xs"] + 0.033, o["top"] + 0.045, "ink"))
    wedges.append(dash(t["x0"] + 0.084, t["top"] + 0.050, "paper"))
    return body, ones, wedges, fillet_centres(verts)
def spec_of(g, grid=None, notes=None):
    body, ones, wedges, fc = shapes(g); n = notes or {}
    steps = (grid or []) + [step("shape", "Block and tower", n.get("a", "-"), [body]), step("shape", "Three light numerals", n.get("b", "-"), ones), step("shape", "Dashes at the heads", n.get("c", "-"), wedges)]
    return meta(ID, 26, "pages/p013.jpeg", [243, 302, 296, 369], 3, "Block with three pillars (Schulpig)", CAP, "straight lines + corner arcs", 1, {}, steps), fc
def build():
    fl = {o: score(spec_of(free(o, OPTS[0]))[0], SCAN, POSE)["iou"] for o in OPTS}; bl = max(fl, key=fl.get); fr_ = {o: score(spec_of(free(bl, o))[0], SCAN, POSE)["iou"] for o in OPTS}; br = max(fr_, key=fr_.get)
    lg = {o: score(spec_of(derive(dict(LOGIC, mode=o[0], r=o[1])))[0], SCAN, POSE)["iou"] for o in OPTS}; bo = max(lg, key=lg.get); LOGIC.update(mode=bo[0], r=bo[1]); frees = {"left": fl, "right": fr_, "both (logic)": lg}
    print("shoulders: left", fl, "\n right", fr_, "\n logic", lg); F = free(bl, br); V = {"free fit (every edge measured)": spec_of(F)[0], "logic: four numerals 1, one stem, one pitch, one V": spec_of(derive(LOGIC))[0]}
    base = as_fracs(LOGIC); frs = {}; names_sys = {"S1 quarters and eighths": "S1 = S3 eighths (module n = 8)"}
    for n, S in SETS.items():
        fr = {k: round(snap(base[k], S), 4) for k in SNAPKEYS}; L = from_fracs(LOGIC, fr)
        L["tanv"] = {"S4 root-2": math.tan(math.radians(22.5)), "S5 root-3": math.tan(math.radians(30)), "S6 golden": math.tan(math.radians(36))}.get(n) or snap(LOGIC["tanv"], S)
        fr["tanv"] = round(L["tanv"], 4); nn = names_sys.get(n, n); frs[nn] = fr; V[nn] = spec_of(derive(L))[0]
    sc, ok = guard_table(V, SCAN, POSE, list(V)[0], frs); names = list(V); fn, ln = names[0], names[1]; f = sc[fn]
    passing = [n for n in names[2:] if ok(n)]; ctrl = "S7 sevenths (control)"; chosen = ln if ok(ln) else fn
    g = derive(LOGIC) if chosen == ln else dict(F, apex=(LOGIC["m0"] + LOGIC["w"] / 2, LOGIC["ay"])); L = LOGIC; H = L["yb"] - L["yt"]; Wd = L["xr"] - L["xl"]; b, t = g["block"], g["tower"]
    lo = min(sc[n][0] for n in names[2:-1]); hi = max(sc[n][0] for n in names[2:-1]); tbl = "; ".join(f"{n.split(' (control')[0]} {sc[n][0]:.3f} / {sc[n][1]:.2f}" for n in names[2:])
    x0, x1 = L["xl"], L["xr"]; ex = 0.05
    g1 = step("grid", "Frame and centre line",
              f"The box of the mark: {Wd:.3f} R wide, {H:.3f} R high from the tower top to the foot (ratio {H / Wd:.2f}; 5 : 4 fits, but the scan's stretch is borrowed and 3 % loose). What it shows: four numerals 1 - a dark one, the tower with its small flag, on a block, and three light ones cut into it - so the mark has no mirror symmetry. "
              f"System chosen: {'the designer logic below (one stem width, one pitch, one flag, one V under the feet, one shoulder radius) with MEASURED sizes' if chosen == ln else 'none - free fit of straight lines and two arcs'}; {'no proportional system passes the guard' if not passing else 'within the guard: ' + ', '.join(passing)}. "
              f"Scores (IoU / edge % R against the scan, fixed pose): free fit, every edge measured, {f[0]:.3f} / {f[1]:.2f}; logic model {sc[ln][0]:.3f} / {sc[ln][1]:.2f}; then five systems and a control, each snapping eleven lengths (fractions of the height) and the V's slope to its own values: {tbl}. "
              f"The eighths are also the module test: height / light stem = {H / L['w']:.1f}, so n = 8 was fixed before looking at positions. The sevenths control scores {'inside' if lo <= sc[ctrl][0] <= hi else ('above' if sc[ctrl][0] > hi else 'below')} the range of the five systems ({lo:.2f}-{hi:.2f}). "
              f"The old traced outline scored 0.980 / 0.15 against the scan it was traced from. One photo pixel = {PX} R.",
              [LN((x0, L["yt"]), (x1, L["yt"])), LN((x1, L["yt"]), (x1, L["yb"])), LN((x1, L["yb"]), (x0, L["yb"])), LN((x0, L["yb"]), (x0, L["yt"])), LN(((x0 + x1) / 2, L["yt"] - ex), ((x0 + x1) / 2, L["yb"] + ex)), dot((0, 0))])
    g2 = step("grid", "Three levels",
              f"Levels, measured: the shoulders of the block {L['ys'] - L['yt']:.3f} R under the tower top, the floor of the two slots {L['ysl'] - L['yt']:.3f} R under it, and the heads of the three light numerals {L['y0'] - L['yt']:.3f} R under it - "
              f"that last level is {abs(L['y0']) / PX:.1f} photo pixel from the centre of the enclosing circle. As fractions of the height they are {(L['ys'] - L['yt']) / H:.3f}, {(L['ysl'] - L['yt']) / H:.3f} and {(L['y0'] - L['yt']) / H:.3f}; eighths (0.125, 0.25, 0.625) miss the third by {abs(0.625 - (L['y0'] - L['yt']) / H) * H / PX:.1f} pixels.",
              [LN((x0 - ex, y), (x1 + ex, y)) for y in (L["ys"], L["ysl"], L["y0"])])
    o = g["ones"]
    g3 = step("grid", "Stems of the three light numerals: one width, one pitch",
              f"Six plumb lines: the left edges of the three stems stand one pitch apart, {L['p']:.3f} R (measured 0.370 and 0.371), and each stem is {L['w']:.3f} R wide (measured 0.210, 0.210, 0.214). Width to pitch is {L['w'] / L['p']:.2f}; 4 : 7 is 0.571 - drawn as measured. "
              f"The flag of each numeral reaches {L['f']:.3f} R (two photo pixels) to the left of its stem; the tower's flag is the same size.",
              [LN((x, L["y0"] - ex), (x, L["ay"] + ex)) for q in o for x in (q["xs"], q["xr"])] + [dot((q["xs"], L["y0"])) for q in o])
    ap = g["apex"]; tv = L["tanv"]; run = 0.62
    g4 = step("grid", "One V under the three feet",
              f"Two straight rules of equal slope meet on the middle stem's centre line, {L['ay'] - L['y0']:.3f} R below the heads. They cut all three feet: the outer numerals end on the slant, the middle one in the point. Slope {math.degrees(math.atan(tv)):.1f} degrees, measured "
              f"(31.4 on the left foot, 32.5 on the right); 30 degrees and a slope of 5 in 8 both lie within the error of such short edges, so no angle is claimed. What is a construction: the three feet lie on the same two lines - the left foot line, extended, meets the middle pillar at 0.589 R (measured 0.584).",
              [LN(ap, (ap[0] - run, ap[1] - run * tv)), LN(ap, (ap[0] + run, ap[1] - run * tv)), dot(ap), LN((ap[0], L["y0"]), (ap[0], ap[1] + ex))])
    _, _, _, fc = shapes(g)
    g5 = step("grid", "Tower, slots and shoulders",
              f"Plumb lines of the tower stem ({t['x1'] - t['x0']:.3f} R wide - one and a half light stems is {1.5 * L['w']:.3f}) and of the two slots beside it ({L['sw']:.3f} R wide each, measured 0.095 and 0.085). "
              + (f"Shoulders: a circle of radius {b['sR'][1]:.2f} R in each top corner of the block, touching the shoulder level and the side (rule: fillet, centre one radius from both lines). " if b["sR"][0] == "arc" and b["sL"][0] == "arc" else
                 f"Shoulders: each top corner of the block is cut off; the 45-degree rule shown takes {b['sL'][1]:.2f} R off each side on the left and {b['sR'][1]:.2f} R on the right" + (" (a quarter circle on a side where that scored better). " if "arc" in (b["sL"][0], b["sR"][0]) else ". "))
              + f"Tried on each shoulder: quarter circles of radius 0.21-0.33 R and 45-degree cuts of 0.12-0.21 R; the best of each kind differ by {abs(max(v for k, v in lg.items() if k[0] == 'arc') - max(v for k, v in lg.items() if k[0] == 'cut')):.3f} IoU, so the scan cannot really tell a cut corner from a round one at this size (they differ by under half a pixel); the better-scoring one is drawn. "
              + f"The scan's uprights lean about one degree (top to the right), which makes its left shoulder look more cut and its right one fuller; the drawing is plumb, and that costs every variant alike.",
              [LN((x, L["yt"] - ex), (x, L["ysl"] + ex)) for x in (t["sL"], t["x0"], t["x1"], t["sR"])] + [circ(c, r) for c, r in fc] + [dot(c) for c, r in fc]
              + ([LN((b["xl"] - 0.06, b["ysL"] + b["sL"][1] + 0.06), (b["xl"] + b["sL"][1] + 0.06, b["ysL"] - 0.06))] if b["sL"][0] == "cut" else []) + ([LN((b["xr"] + 0.06, b["ysR"] + b["sR"][1] + 0.06), (b["xr"] - b["sR"][1] - 0.06, b["ysR"] - 0.06))] if b["sR"][0] == "cut" else []))
    notes = dict(a=f"One closed outline: tower top, down the tower into the right slot, up to the shoulder, round the shoulder, down the side, along the foot, up the other side, round the second shoulder, the left slot, and the tower's flag with its slanted underside. "
                   f"The tower top is drawn flat; the print shows it domed by about one pixel, as it does every short edge. ",
                 b=f"Three light numerals 1 cut out of the block: head on the level, stem between its two plumb lines, flag {L['f']:.3f} R to the left with a slanted underside, foot on the V. The flags' undersides are two pixels long; their slant ({math.degrees(math.atan(L['tanf'])):.0f} degrees here, 19-28 measured) is read loosely.",
                 c=f"At the head of each numeral the print shows a short slanted dash in the opposite colour - dark in the three light numerals, light in the tower - about two photo pixels long (three different blobs and a speck in the scan). Drawn as one and the same small slanted bar in each: NOT resolved by the scan, shown so that it is not lost.")
    spec, _ = spec_of(g, [g1, g2, g3, g4, g5], notes); c = count(spec)
    spec["params"] = dict(kind="rebuilt as straight lines and corner arcs (DESIGN-RULES)", photo_pixel_R=PX, system=chosen, passed_guard=chosen != fn, systems_within_guard=passing, logic=LOGIC, free=F, shoulder_options_iou={k: {f"{a} {b_}": v for (a, b_), v in d.items()} for k, d in frees.items()},
                          scores={n: dict(iou=v[0], edge_pct=v[1]) for n, v in sc.items()}, snapped=frs, before="6 steps, 99 traced points; IoU 0.9797, edge 0.151", **c)
    m = score(spec, SCAN, POSE, OUT.replace(".json", ".verify.png")); put_fit(spec, m, "the scan on disk, fixed pose 1,0,0,0"); write(spec, OUT)
if __name__ == "__main__": build()
