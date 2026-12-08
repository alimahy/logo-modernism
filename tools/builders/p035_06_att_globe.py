"""Book p.35 (pages/p017.jpeg, right page, bottom-right), mark 6: the AT&T globe (2005), FLAT single-colour study of its blue bands.
Own builder since 2026-12-06 (pilot of agents/DESIGN-RULES.md). tools/builders/p035_flat_studies.py and logs/builderD_run_f.py
skip index 6, so neither can overwrite this spec. Run:  python tools/builders/p035_06_att_globe.py   (writes the spec WITH its fit,
scored by tools/verify_fill.py against shapes/p035/p035-06.mask.png), then python tools/build_index.py.

WHAT THE PHOTO IS: the globe's radius is 30.73 photo pixels (builderD_silhouette.py r_px), so ONE PHOTO PIXEL = 0.0325 R = 7 px of the 512 px frame. Everything
below is read at that grain. The mask (blue pixels only) and the frame circle R = 1 are builderD's (tools/builderD_silhouette.py).

STRUCTURE READ (tools/arcfit.py on the mask, then per-edge fits; scratch scripts described in LOG.md):
- every band END lies on the frame circle (tips at 0.95-1.00 R); the bands are slices of the disc.
- each band EDGE is not one arc (one circle per edge: IoU 0.866, ends 5-7 % R off) but TWO tangent arcs: a flat main arc
  (R 1.5-2.3, centre far above the globe) and a tighter curl (r 0.34-1.06) at ONE end - the right end of every upper edge,
  the left end of every lower edge. That is what makes each band thick on the left and thin on the right. Band 5: single arcs.
- the mark is NOT mirror-symmetric (best mirror IoU 0.56), so no unit + mirror.
- the ten edges cross the vertical centre line at  -0.588 -0.401 -0.211 +0.033 +0.219 +0.428 +0.601 +0.739 +0.890 +0.943 R,
  i.e. at sin(-36.0 -23.6 -12.2 1.9 12.7 25.4 37.0 47.6 62.9 70.6 deg): equal steps of 12 deg of latitude, ink = gap = 12 deg.

SYSTEMS, NAMED BEFORE SCORING (DESIGN-RULES sections 2, 3, 6). Stripe model for the ten crossings:
  sphere latitudes at 12 deg, an edge on the equator (2 numbers: step and phase, both read from the data first) | equal pitch (2) | latitudes at 10, 11.25, 15 deg (controls) | nearest k/7, k/8, k/12,
  k/16 of R (controls) | nearest golden cut of R.
Edge shape under the 12 deg rule, six shared numbers (upper R, lower R, upper / lower centre offset, joint |x|, curl r):
  S1 quarters+eighths 2, 7/4, 0, -1/8, 1/2, 3/4 | S2 thirds+sixths 2, 11/6, 0, -1/6, 1/2, 5/6 | S3 module n=10 (ten edges; chosen
  before looking) 2.1, 1.8, 0.1, -0.2, 0.5, 0.8 | S4 root-2 2, 1.7071, 0, -0.1464, 0.5858, 0.7071 | S5 root-3 2, 1.7321, 0, -0.1340,
  0.5774, 0.8660 | S6 golden 2.2361, 1.8541, 0, -0.1459, 0.5, 0.7639 | S7 sevenths (control) 15/7, 13/7, 0, -1/7, 4/7, 5/7.
RESULT (RESULTS below; verify_fill, fixed pose): none is within the guard of the free arc fit (IoU >= 0.911, edge <= 0.53).
The 12 deg rule puts all ten crossings within 0.033 R = 1.0 photo pixel (mean 0.012); on the MEAN it beats every control (k/16
has a smaller worst case, 0.031, only because any point is within 0.031 of a sixteenth). With a free phase every step from
11.6 to 12.6 deg stays within one photo pixel: 'drawn as 12 deg', not proven. With the edges ON the latitudes the drawing scores
0.860, outside the guard, so the ink keeps the MEASURED crossings and arcs, and the latitude construction (written below,
SHOW_LATITUDES=1) is NOT in the spec: a guide the ink does not use would mislead. The drawn spec itself is 0.054 IoU below the
old trace and 0.043 below arcfit at 1 frame px; its baseline is the fit at the photo's own pixel (arcfit tol 7: 0.924)."""
import math, sys, os, json, subprocess
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, ".."))
from geom import *
root = os.path.join(here, "..", ".."); O = (0.0, 0.0)
ID = "p035-06"; BASE = os.path.join(root, "shapes", "p035", ID)
PX = 0.0325                     # one photo pixel in R (globe radius 30.73 photo px, builderD_silhouette.py)
STEP = 12.0                     # the latitude reading: edges at sin(k x 12 deg), k = -3 .. 6
# free arc fit, one row per edge, top to bottom: crossing of the centre line y0, main-circle centre offset cx, main radius R,
# joint x, curl radius rc (None = single arc). Measured (least-squares on the mask outline), stored at 0.001 R.
EDGES = [[-0.588, -0.054, 1.691, 0.299, 0.583], [-0.401, -0.180, 1.496, -0.495, 0.343],
         [-0.211, 0.098, 2.329, 0.519, 0.511], [0.033, -0.162, 1.606, -0.657, 0.431],
         [0.219, 0.120, 2.175, 0.502, 0.757], [0.428, -0.168, 1.805, -0.488, 0.714],
         [0.601, 0.125, 1.970, 0.291, 1.058], [0.739, -0.141, 1.818, -0.286, 0.950],
         [0.890, 0.076, 1.798, 0.295, None], [0.943, 0.014, 1.605, -0.299, None]]
if os.environ.get("EDGES_JSON"): EDGES = json.load(open(os.environ["EDGES_JSON"]))        # experiments only
# verifier runs of 2026-12-06 (tools/verify_fill.py against the mask): (IoU, edge % R) at fixed pose, then with the pose search
RESULTS = {
 "old traced polygons (143 points)": (0.9753, 0.072, 0.9753, 0.072),
 "arcfit.py free, tol 1 frame px (52 pieces)": (0.9638, 0.131, None, None),
 "arcfit.py free, tol 7 frame px = 1 photo px (28 pieces)": (0.9242, 0.336, None, None),
 "one circle per edge (30 numbers)": (0.8655, 0.754, None, None),
 "free arc fit, two tangent arcs per edge (46 numbers) = DRAWN": (0.9213, 0.375, 0.9213, 0.375),
 "crossings on 12 deg latitudes, arcs free (37 numbers)": (0.8602, 0.846, 0.8663, 0.798),
 "12 deg + six shared numbers, best continuous": (0.7917, 1.341, 0.8006, 1.275),
 "S1 quarters + eighths": (0.7437, 1.834, 0.7562, 1.722), "S2 thirds + sixths": (0.7541, 1.730, 0.7784, 1.519),
 "S3 module n = 10": (0.7767, 1.500, 0.7958, 1.346), "S4 root-2": (0.7559, 1.669, 0.7796, 1.462),
 "S5 root-3": (0.7613, 1.610, 0.7816, 1.439), "S6 golden": (0.7436, 1.827, 0.7570, 1.691),
 "S7 sevenths (control)": (0.7548, 1.708, 0.7657, 1.609)}
# worst / mean distance (R) of the ten measured crossings from each stripe model (scratch run an6, same day)
STRIPES = {"latitudes 12 deg": (0.033, 0.012), "equal pitch": (0.126, 0.049), "latitudes 10 deg": (0.110, 0.069), "latitudes 11.25 deg": (0.049, 0.027),
           "latitudes 15 deg": (0.124, 0.078), "k/7": (0.068, 0.036), "k/8": (0.057, 0.032), "k/12": (0.039, 0.022), "k/16": (0.031, 0.020), "golden cuts": (0.046, 0.025)}

def edge_geo(y0, cx, R, xj, rc, side):
    """edge through (0, y0). Main circle: centre (cx, y0 - sqrt(R^2 - cx^2)), radius R. From the joint J (its point at x = xj) a
    tangent curl circle of radius rc (centre on the line J - main centre) runs to the frame circle on `side` (+1 right, -1 left)."""
    C = (cx, y0 - math.sqrt(R * R - cx * cx)); far = cc_near(C, R, O, 1, (-side, y0 - 0.1))
    if rc is None: return dict(C=C, R=R, J=None, Cc=None, rc=None, far=far, near=cc_near(C, R, O, 1, (side, y0 - 0.1)), side=side)
    J = (xj, C[1] + math.sqrt(R * R - (xj - cx) ** 2)); Cc = (J[0] + (C[0] - J[0]) * rc / R, J[1] + (C[1] - J[1]) * rc / R)
    if math.hypot(*Cc) + rc <= 1.0005 or abs(math.hypot(*Cc) - rc) >= 1: return edge_geo(y0, cx, R, xj, None, side)
    return dict(C=C, R=R, J=J, Cc=Cc, rc=rc, far=far, near=cc_near(Cc, rc, O, 1, (side, J[1] - 0.25)), side=side)
def band_path(U, L):
    """one band, clockwise on screen: upper edge left -> right, frame circle down, lower edge right -> left, frame circle up"""
    w = lambda a: (a + 180) % 360 - 180
    Uc, Ur = (U["Cc"], U["rc"]) if U["J"] else (U["C"], U["R"]); Lc, Lr = (L["Cc"], L["rc"]) if L["J"] else (L["C"], L["R"])
    if w(ang_of(U["near"], O)) < w(ang_of(L["far"], O)): pr1, pr2 = U["near"], L["far"]
    else: pr1 = pr2 = cc_near(Uc, Ur, L["C"], L["R"], U["near"])                 # the edges cross before the frame circle: a point
    if ang_of(L["near"], O) % 360 < ang_of(U["far"], O) % 360: pl1, pl2 = L["near"], U["far"]
    else: pl1 = pl2 = cc_near(Lc, Lr, U["C"], U["R"], U["far"])
    segs = [seg(U["C"], U["R"], pl2, U["J"], ccw=True), seg(U["Cc"], U["rc"], U["J"], pr1, ccw=True)] if U["J"] else [seg(U["C"], U["R"], pl2, pr1, ccw=True)]
    if pr1 is not pr2: segs += [seg(O, 1, pr1, pr2)]
    segs += [seg(L["C"], L["R"], pr2, L["J"]), seg(L["Cc"], L["rc"], L["J"], pl1)] if L["J"] else [seg(L["C"], L["R"], pr2, pl1)]
    if pl1 is not pl2: segs += [seg(O, 1, pl1, pl2)]
    return {"t": "path", "closed": True, "fill": "ink", "segs": segs}

def build():
    G = [edge_geo(*e, (1, -1)[i % 2]) for i, e in enumerate(EDGES)]; paths = [band_path(G[2 * b], G[2 * b + 1]) for b in range(5)]
    r5 = lambda p: [round(p[0], 5), round(p[1], 5)]; lats = [STEP * (k - 3) for k in range(10)]; rule = [math.sin(math.radians(a)) for a in lats]
    y = [e[0] for e in EDGES]; off = [abs(a - b) for a, b in zip(y, rule)]; ink_w = [y[2 * b + 1] - y[2 * b] for b in range(5)]; gap_w = [y[2 * b + 2] - y[2 * b + 1] for b in range(4)]
    fr = RESULTS["free arc fit, two tangent arcs per edge (46 numbers) = DRAWN"]; la = RESULTS["crossings on 12 deg latitudes, arcs free (37 numbers)"]; old = RESULTS["old traced polygons (143 points)"]
    sy = [v[0] for k, v in RESULTS.items() if k.startswith("S")]; n_free = sum(5 if e[4] is not None else 3 for e in EDGES)
    # ---- grid
    af = RESULTS["arcfit.py free, tol 1 frame px (52 pieces)"]
    g1 = step("grid", "Frame circle and centre lines",
        f"The frame is the sphere's circle (R = 1), with its centre and both centre lines. System chosen: NONE of the proportional systems - the bands are drawn from a free fit of tangent arcs "
        f"({n_free} measured numbers; IoU {fr[0]:.3f}, edge {fr[1]:.2f} % R against the blue-pixel mask; the old traced polygons scored {old[0]:.3f} / {old[1]:.2f}, a free arc fit at one frame pixel {af[0]:.3f} / {af[1]:.2f}). "
        f"Tried and scored the same way: the ten band edges on {STEP:g}-degree latitudes with free arcs ({la[0]:.3f} / {la[1]:.2f}); then, on top of that rule, six shared numbers taken from quarters, thirds, a ten-part module, root-2, root-3 and golden values "
        f"({min(sy):.2f}-{max(sy):.2f}; a control built on sevenths scored {RESULTS['S7 sevenths (control)'][0]:.2f}, inside that range, so the photo cannot tell these systems apart). "
        f"None is within the guard (IoU at most 0.01 lower, edge at most 0.15 % R higher than the free arc fit). "
        f"What the photo does show: on the centre line the ten edges sit at {', '.join(f'{v:+.3f}' for v in y)} R, and sin(k x {STEP:g} degrees) gives {', '.join(f'{v:+.3f}' for v in rule)} - every edge within {max(off):.3f} R (mean {sum(off) / 10:.3f}; one photo pixel = {PX} R), "
        f"better on the mean than equal pitch ({STRIPES['equal pitch'][1]:.3f}), steps of 11.25 or 15 degrees ({STRIPES['latitudes 11.25 deg'][1]:.3f}, {STRIPES['latitudes 15 deg'][1]:.3f}), sixteenths of R ({STRIPES['k/16'][1]:.3f}) or golden cuts ({STRIPES['golden cuts'][1]:.3f}). "
        f"So the bands read as drawn on {STEP:g}-degree parallels of a globe (ink and gap {STEP:g} degrees each); the scan cannot tell {STEP:g} from anything between 11.6 and 12.6 degrees, and it is not used for the ink.",
        [circle([0, 0], 1), line([0, -1], [0, 1]), line([-1, 0], [1, 0]), dot([0, 0])])
    M = (0.0, -0.5); E = (1.0, 0.0); gold = -0.5 + math.sqrt(5) / 2; side5 = math.hypot(1, gold)
    ticks = [line(P(0.96, a), P(1.04, a)) for a in lats] + [line(P(0.96, 180 - a), P(1.04, 180 - a)) for a in lats]
    g2 = step("grid", "Twelve-degree steps round the circle (a reading)",
        f"Ruler and compass: halve the upper radius at M; the compass on M, opened to the right-hand point E of the circle, swings down to the centre line and cuts it at {gold:.3f} R (the golden section of the radius). "
        f"E to that cut is the side of the regular pentagon: swung from E it marks 72 degrees on the circle. The radius itself, swung from E, marks 60 degrees. The gap between the two marks is {STEP:g} degrees; "
        f"stepped round, it gives the marks from 36 degrees above the middle to 72 degrees below, on both sides. The golden section enters only as the geometry of the pentagon - nothing says the designers used it.",
        [dot(r5(M)), dot(r5(E)), line(r5(M), r5(E)), arc(M, math.sqrt(5) / 2, ang_of(E, M), 90), arc(E, side5, ang_of(P(1, 72), E) - 6, ang_of((0, gold), E)), arc(E, 1, ang_of(P(1, 60), E) - 6, 180)] + ticks)
    g3 = step("grid", "Latitude lines (a reading, not used for the ink)",
        f"Joining the marks left to right gives ten level lines at sin(k x {STEP:g} degrees) of R: the parallels of a globe seen from the side, with ink and gap {STEP:g} degrees each. "
        f"Measured on the centre line, the ten band edges sit at {', '.join(f'{v:+.3f}' for v in y)} R; the lines are at {', '.join(f'{v:+.3f}' for v in rule)}. "
        f"Every edge is within {max(off):.3f} R of its line (mean {sum(off) / 10:.3f}; one photo pixel = {PX} R). Controls did worse: equal pitch {STRIPES['equal pitch'][0]:.3f}, steps of 11.25 degrees {STRIPES['latitudes 11.25 deg'][0]:.3f}, "
        f"15 degrees {STRIPES['latitudes 15 deg'][0]:.3f}, sevenths of R {STRIPES['k/7'][0]:.3f}, golden cuts {STRIPES['golden cuts'][0]:.3f}. So the bands read as drawn on 12-degree latitudes; the scan cannot prove it, "
        f"and with the edges moved onto the lines the score drops to {la[0]:.3f}, outside the guard. The ink below therefore keeps the measured crossings.",
        [line(P(1, 180 - a), P(1, a)) for a in lats])
    clip = lambda g: arc(g["C"], g["R"], math.degrees(math.acos(min(1, (1.03 - g["C"][0]) / g["R"]))), math.degrees(math.acos(max(-1, (-1.03 - g["C"][0]) / g["R"]))))
    Ru = [e[2] for e in EDGES[0::2]]; Rl = [e[2] for e in EDGES[1::2]]; cu = [e[1] for e in EDGES[0::2]]; cl = [e[1] for e in EDGES[1::2]]
    g4 = step("grid", "Flat arcs, one per band edge",
        f"Each of the ten band edges is mostly one flat arc of a large circle through its measured crossing of the centre line. Radii, top to bottom, measured: upper edges {', '.join(f'{v:.2f}' for v in Ru)} R, lower edges {', '.join(f'{v:.2f}' for v in Rl)} R. "
        f"Such flat arcs fix their radius only loosely (one photo pixel of sag changes it by several tenths of R), so no ratio is read from them. Their centres lie {min(-g['C'][1] for g in G):.2f} to {max(-g['C'][1] for g in G):.2f} R above the globe's centre, {sum(-g['C'][1] > 1.22 for g in G)} of the ten outside this view, so the arcs are shown and the centre dots only where they fit: "
        f"upper-edge centres {min(cu):+.2f} to {max(cu):+.2f} R right of the centre line, lower-edge centres {max(cl):+.2f} to {min(cl):+.2f} R (left) - the two families lean opposite ways, which is why every band is thick on the left and thin on the right.",
        [clip(g) for g in G] + [dot(r5(g["C"])) for g in G])
    cur = [g for g in G if g["J"]]; curls = []
    for side, who, end in ((1, "upper", "right"), (-1, "lower", "left")):
        cs = [g for g in cur if g["side"] == side]
        curls.append(step("grid", f"Curl circles of the {who} edges, tangent to the flat arcs",
            f"Toward its {end} end each {who} edge bends more sharply. A smaller circle takes over at a joint where it is tangent to the flat arc - rule: its centre lies on the line from the joint to the flat arc's centre (the short radius drawn here). "
            f"Curl radii, measured, top to bottom: {', '.join(f'{g['rc']:.2f}' for g in cs)} R; joints at x = {', '.join(f'{g['J'][0]:+.2f}' for g in cs)} R. "
            + ("No kit of radii fits the eight curls within the guard, so they stay measured." if side == 1 else "The lowest band is too short to show a curl: its two edges are single arcs."),
            [circle(g["Cc"], g["rc"]) for g in cs] + [dot(r5(g["Cc"])) for g in cs] + [line(r5(g["J"]), r5(g["Cc"])) for g in cs]))
    n_seg = sum(len(p["segs"]) for p in paths)
    sh = step("shape", "Five bands, closed paths of arcs",
        f"Flat single-colour study of the symbol; the logo itself is shaded and full-colour, and the wordmark is left out. Only the blue bands are ink; the sphere's own outline is shading and is not drawn. "
        f"Each band is a slice of the frame circle between two edges: flat arc and curl along the top, the frame circle down the right end, flat arc and curl back along the bottom, the frame circle up the left end ({n_seg} arcs in all, every joint computed). "
        f"Where two edges meet before the frame circle the band ends in a point. On the centre line the bands are {', '.join(f'{v:.2f}' for v in ink_w)} R thick and the gaps {', '.join(f'{v:.2f}' for v in gap_w)} R, measured: "
        f"neither equal nor an arithmetic or geometric series - they thin toward the bottom as equal steps of latitude do on a sphere. Band tips in the photo are rounded and slightly hooked by the shading; the arcs do not follow that.",
        paths)
    P_ = dict(kind="flat study of a shaded colour logo, rebuilt as tangent arcs (DESIGN-RULES pilot)", prep="tools/builderD_silhouette.py pages/p017.jpeg 724 386 806 468 shapes/p035/p035-06 chroma 18 fitcircle",
              arcfit="tools/arcfit.py shapes/p035/p035-06.mask.png --tol 1|2|3.5|7", photo_pixel_R=PX, system="none within the guard; free arc fit kept", measured_numbers=n_free,
              edges=[dict(y0=e[0], cx=e[1], R=e[2], xj=e[3], rc=e[4]) for e in EDGES], latitude_step_deg=STEP, latitude_worst_R=round(max(off), 3), latitude_mean_R=round(sum(off) / 10, 3),
              arcs=n_seg, bands=5, before="3 steps, 15 items, 5 polygons, 143 points", scores={k: dict(iou=v[0], edge_pct=v[1], iou_pose_search=v[2], edge_pose_search=v[3]) for k, v in RESULTS.items()},
              crossing_models_worst_mean_R=STRIPES, mirror_symmetry="none (best mirror IoU 0.56)")
    return {"id": ID, "page": 35, "pdf_image": "pages/p017.jpeg", "crop": [724, 386, 806, 468], "index": 6, "name": "AT&T globe (flat study)",
            "caption": "Three-dimensional logos, used chiefly or almost exclusively in color applications. Flat single-colour study of the symbol's silhouette; the logo itself is shaded and full-colour, and the wordmark is left out.",
            "family": "flat study of a shaded colour logo (tangent arcs)", "symmetry": 1, "style": {"stroke": 0.008, "fill": True}, "status": "pending", "params": P_, "steps": [g1] + ([g2, g3] if os.environ.get("SHOW_LATITUDES") else []) + [g4] + curls + [sh]}

if __name__ == "__main__" and not os.environ.get("NOSAVE"):
    spec = build(); out = os.environ.get("OUT") or BASE + ".json"; save(spec, out)
    r = subprocess.run([sys.executable, os.path.join(here, "..", "verify_fill.py"), out, BASE + ".mask.png"] + ([BASE + ".verify.png"] if not os.environ.get("OUT") else []),
                       capture_output=True, text=True, env=dict(os.environ, POSE="1,0,0,0"))
    m = json.loads(r.stdout.strip().splitlines()[-1]); print("verify_fill", m)
    spec["fit"] = dict(scale=m["scale"], tilt=m["tilt"], shift=m["shift"], iou=m["iou"], edge_pct=m["edge_pct"],
                       against="blue-pixel mask (<id>.mask.png), fixed pose; the frame circle and the mask are builderD's")
    json.dump(spec, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
