"""Book p.26, mark 4 (left column) - a ring holding a group of three upright figures built from thin strokes, with a "1" on the
axis; Karl Schulpig, 1920s (page caption 12).  pages/p013.jpeg crop 237,403,300,470; prep.py window 301, INK=0.5, own hull
ellipse 56.7 x 60.6 px at 8.5 deg (this ring is the round reference of the column). 1 photo px = 0.035 R; the strokes inside the
ring are 2-3 px wide and the light lines between them about 1 px.
REBUILT 2026-12-06 by fixer1 after agents/DESIGN-RULES.md: no traced polygon left.
WHAT COULD BE CONSTRUCTED: the ring (two circles on one centre, least squares) and ONE REPEAT: the right-hand figure is the
left-hand figure MOVED 0.861 R to the right, not mirrored (ink overlap of the two, ring masked off: moved 0.909, mirrored 0.787;
scratch run m04.py). So the outer figure is fitted ONCE, on the average of the two, and used twice.
WHAT COULD NOT: the figures themselves. At 2-3 px per stroke no proportional system can be tested on them, and their outline is
NOT a construction: it is tools/arcfit.py's free fit of the fewest straight lines and tangent arcs at HALF a photo pixel
(--tol 3.85 of the 512 frame), which is the "keep the free tangent arcs and say so" case of DESIGN-RULES. At a whole photo pixel
the fit is also run and scored, to show what the coarser grain loses.
SYSTEMS, NAMED BEFORE SCORING, for the one free ratio there is - inner / outer radius of the ring, measured 0.854:
S1 eighths 7/8 | S2 sixths 5/6 | S4 root-2 (2 + root2) / 4 = 0.8536 | S5 root-3 0.8660 | S6 golden 1 - 0.1459 = 0.8541 |
S7 sevenths 6/7 = 0.8571 (CONTROL). S3 module: ring weight is the thinnest stroke that can be measured, radius / weight = 6.85,
i.e. n = 7 = the control. Guard: IoU at most 0.01 below, edge at most 0.15 % R above the drawing with the measured ratio."""
import sys, os, math, json, tempfile
import cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fixer1_lib import *
import builderA_lib as A
from arcfit import contours_from_image, fit_contour, to_items
ID = "p026-04"; ROOT = os.path.join(HERE, ".."); SCAN = os.path.join(ROOT, "shapes", "p026", ID + ".scan.png"); OUT = os.path.join(ROOT, "shapes", "p026", ID + ".json")
CAP = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
PX = 0.035; T = 0.861; XA, XB = -0.66, -0.245; TOL = PX * R0 / 2
TMP = os.path.join(tempfile.gettempdir(), f"fixer1_p026_04_{os.getpid()}.png")
def measure():
    g = A.load(SCAN); cs = A.contours_img(g); co, ro, _ = A.fit_circle(cs[0]["pts"]); big = [c for c in cs if c["depth"] == 1][0]
    d = np.hypot(big["pts"][:, 0] - co[0], big["pts"][:, 1] - co[1]); ci, ri, _ = A.fit_circle(A.on_circle(big["pts"], co, float(np.percentile(d, 90)), 0.02))
    yy, xx = np.mgrid[0:N, 0:N]; rr = np.hypot((xx - N / 2) / R0 - co[0], (yy - N / 2) / R0 - co[1]); paper = float(g[:8, :8].mean())
    inner = ((cv2.GaussianBlur(g, (0, 0), 1.0) < 150) & (rr < ri - 0.004)).astype(np.uint8); near_ = cv2.dilate(inner, np.ones((9, 9), np.uint8)) > 0
    g2 = g.copy(); g2[(rr > ri + 0.012) | ((rr >= ri - 0.004) & ~near_)] = paper                 # builderA's figure mask: ring removed, junction stubs kept
    return g2, co, ro, ri, math.hypot(ci[0] - co[0], ci[1] - co[1]), paper
def px(x, co, ro): return N / 2 + (co[0] + x * ro) * R0
DROPPED = []
def joint_turns(its):
    """heading change (deg) at every joint of the paths that touches an arc"""
    out = []
    def head(sg, at_end):
        if sg["t"] == "line": return math.degrees(math.atan2(sg["b"][1] - sg["a"][1], sg["b"][0] - sg["a"][0]))
        a = sg["a1"] if at_end else sg["a0"]; return a + (90 if sg["a1"] > sg["a0"] else -90)
    for it in its:
        n = len(it["segs"])
        for i in range(n):
            s0, s1 = it["segs"][i], it["segs"][(i + 1) % n]
            if "arc" in (s0["t"], s1["t"]): out.append(abs((head(s1, False) - head(s0, True) + 180) % 360 - 180))
    return out
def fit_img(img, tol):
    """arcfit, one outline at a time: the first setting whose pieces stay inside the outline's own box is kept; joints that arcfit leaves
    open (up to about half a pixel, at blunt tips) are closed with a short straight line. -> items in scan-unit coords, settings used"""
    cv2.imwrite(TMP, np.clip(img, 0, 255).astype(np.uint8)); im = cv2.imread(TMP, 0); os.remove(TMP); items = []; used = []
    for pts, hole in contours_from_image(im, 150, 1.0, 15):
        q = (np.asarray(pts, float) - N / 2) / R0; bb = (q[:, 0].min() - 0.035, q[:, 1].min() - 0.035, q[:, 0].max() + 0.035, q[:, 1].max() + 0.035); good = None
        for t, k, cd in ((tol, 8, 45), (tol, 6, 45), (tol, 10, 45), (tol, 8, 30), (tol * 0.8, 8, 45), (tol * 0.8, 6, 45), (tol * 0.8, 8, 30), (tol * 0.6, 8, 45), (tol * 0.6, 6, 30), (tol * 0.45, 8, 45), (tol * 0.45, 6, 30)):
            try: r = fit_contour(pts, t, hole=hole, k=k, corner_deg=cd)
            except Exception: r = None
            if not r: continue
            it = to_items([r])[0]; P = [e for sg in it["segs"] for e in sample_seg(sg)]
            if all(bb[0] <= x <= bb[2] and bb[1] <= y <= bb[3] for x, y in P): good = it; used.append((round(t, 2), k, cd)); break
        if good is None: raise RuntimeError("arcfit did not give a clean fit for one outline")
        segs = []; n = len(good["segs"])
        for i, sg in enumerate(good["segs"]):
            segs.append(sg); e = ends(sg)[1]; b0 = ends(good["segs"][(i + 1) % n])[0]
            if math.hypot(e[0] - b0[0], e[1] - b0[1]) > 1e-5: segs.append({"t": "line", "a": [e[0], e[1]], "b": [b0[0], b0[1]]})
        good["segs"] = segs
        size = max(q[:, 0].max() - q[:, 0].min(), q[:, 1].max() - q[:, 1].min()); rad = math.hypot(q[:, 0].mean(), q[:, 1].mean())
        if size < 0.05 and rad > 0.78 and not hole: DROPPED.append((round(size, 3), round(rad, 3))); continue      # specks under 1.5 photo px AT the ring's inner edge (left by the ring mask); light openings inside a figure are kept
        items.append(good)
    return items, sorted(set(used))
def sample_seg(s):
    if s["t"] == "line": return [s["a"], s["b"]]
    return [(s["c"][0] + s["r"] * math.cos(math.radians(s["a0"] + (s["a1"] - s["a0"]) * i / 8)), s["c"][1] + s["r"] * math.sin(math.radians(s["a0"] + (s["a1"] - s["a0"]) * i / 8))) for i in range(9)]
def ends(s):
    if s["t"] == "line": return s["a"], s["b"]
    return [(s["c"][0] + s["r"] * math.cos(math.radians(a)), s["c"][1] + s["r"] * math.sin(math.radians(a))) for a in (s["a0"], s["a1"])]
def norm_item(it, co, ro, dx=0.0):
    """scan-unit coords -> ring coords (centre 0, outer radius 1), optionally moved dx to the right"""
    it = json.loads(json.dumps(it)); f = lambda p: [r5((p[0] - co[0]) / ro + dx), r5((p[1] - co[1]) / ro)]
    for s in it["segs"]:
        if s["t"] == "line": s["a"], s["b"] = f(s["a"]), f(s["b"])
        else: s["c"] = f(s["c"]); s["r"] = r5(s["r"] / ro)
    return it
def plumb(it, deg=8.0, minlen=0.06):
    """Designer rule for the strokes: a straight edge within `deg` of plumb or level (and at least `minlen` long) is SET plumb or level.
    The path is taken as corner points joined by lines or arcs; a corner next to a plumb edge takes that edge's mean x, next to a level edge
    its mean y; every arc is re-spanned between its (moved) ends with the same sweep, so the path stays closed."""
    segs = it["segs"]; n = len(segs); V = [list(ends(sg)[0]) for sg in segs]; fx = [[] for _ in range(n)]; fy = [[] for _ in range(n)]; cnt = 0
    for i, sg in enumerate(segs):
        if sg["t"] != "line": continue
        a, b = sg["a"], sg["b"]; ln_ = math.hypot(b[0] - a[0], b[1] - a[1])
        if ln_ < minlen: continue
        ang = abs(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))) % 180; j = (i + 1) % n
        if abs(ang - 90) <= deg: m = (a[0] + b[0]) / 2; fx[i].append(m); fx[j].append(m); cnt += 1
        elif min(ang, 180 - ang) <= deg: m = (a[1] + b[1]) / 2; fy[i].append(m); fy[j].append(m); cnt += 1
    for i in range(n):
        if fx[i]: V[i][0] = sum(fx[i]) / len(fx[i])
        if fy[i]: V[i][1] = sum(fy[i]) / len(fy[i])
    out = []
    for i, sg in enumerate(segs):
        p0, p1 = V[i], V[(i + 1) % n]; ch = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        if ch < 1e-6: continue
        if sg["t"] == "line": out.append(LN(p0, p1)); continue
        sw = math.radians(sg["a1"] - sg["a0"]); sgn = 1 if sw > 0 else -1; t = (sgn * (p1[0] - p0[0]) / ch, sgn * (p1[1] - p0[1]) / ch); e = (t[1], -t[0]); r = ch / (2 * abs(math.sin(sw / 2)))
        c = ((p0[0] + p1[0]) / 2 - r * math.cos(sw / 2) * e[0], (p0[1] + p1[1]) / 2 - r * math.cos(sw / 2) * e[1]); a0 = math.degrees(math.atan2(p0[1] - c[1], p0[0] - c[0]))
        q = {"t": "arc", "c": [c[0], c[1]], "r": r, "a0": a0, "a1": a0 + math.degrees(sw)}
        if sw < 0: q["ccw"] = True
        out.append(q)
    return dict(it, segs=out), cnt
def moved(it, dx):
    it = json.loads(json.dumps(it))
    for sg in it["segs"]:
        if sg["t"] == "line": sg["a"][0] += dx; sg["b"][0] += dx
        else: sg["c"][0] += dx
    return it
def cx_of(it): xs = [e[0] for s in it["segs"] for e in ends(s)]; return (min(xs) + max(xs)) / 2
def bbox_of(its): P = [e for it in its for s in it["segs"] for e in ends(s)]; return min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)
def figures(g2, co, ro, paper, tol, unit=True):
    a, b, c, d = (int(round(px(x, co, ro))) for x in (XA, XB, XA + T, XB + T)); Tpx = T * ro * R0
    mid = g2.copy(); mid[:, :b] = paper; mid[:, c:] = paper; m_items, how_m = fit_img(mid, tol)
    if unit:
        sh = cv2.warpAffine(g2, np.float32([[1, 0, -Tpx], [0, 1, 0]]), (N, N), flags=cv2.INTER_CUBIC, borderValue=paper)      # right figure brought onto the left one
        u = np.full_like(g2, paper); u[:, a:b] = (g2[:, a:b] + sh[:, a:b]) / 2; u_items, how_u = fit_img(u, tol)
        L = [norm_item(i, co, ro) for i in u_items]; Rr = [norm_item(i, co, ro, T) for i in u_items]
    else:
        l = g2.copy(); l[:, b:] = paper; r_ = g2.copy(); r_[:, :c] = paper; li, how_u = fit_img(l, tol); ri_, _ = fit_img(r_, tol)
        L = [norm_item(i, co, ro) for i in li]; Rr = [norm_item(i, co, ro) for i in ri_]
    return L, [norm_item(i, co, ro) for i in m_items], Rr, (how_u, how_m)
def spec_of(k, L, M, Rr, grid=None, notes=None):
    n = notes or {}; order = lambda its: [i for i in its if i["fill"] == "ink"] + [i for i in its if i["fill"] == "paper"]
    steps = (grid or []) + [step("shape", "Ring", "Solid between the two circles.", [circ((0, 0), 1, "ink"), circ((0, 0), k, "paper")]),
                            step("shape", "Outer figure, drawn once", n.get("u", "-"), order(L)), step("shape", "The same figure again, moved to the right", n.get("r", "-"), order(Rr)),
                            step("shape", "Middle figure with the 1", n.get("m", "-"), order(M))]
    return meta(ID, 26, "pages/p013.jpeg", [237, 403, 300, 470], 4, "Ring with figure group (Schulpig)", CAP, "ring + figures as free lines and arcs", 1, {}, steps)
def big_arcs(its):
    """round parts of a fitted outline: arcs that turn more than 110 degrees with a radius of 1.5 to 5 photo pixels"""
    return [(s["c"], s["r"], abs(s["a1"] - s["a0"])) for it in its for s in it["segs"] if s["t"] == "arc" and abs(s["a1"] - s["a0"]) >= 110 and 0.045 <= s["r"] <= 0.18]
def build():
    g2, co, ro, ri, gap, paper = measure(); k = ri / ro; POSE = f"{ro:.4f},0,{co[0] * R0:.1f},{co[1] * R0:.1f}"; print("ring", co, ro, ri, "k", round(k, 4), "POSE", POSE)
    Lf, Mf, Rf, _ = figures(g2, co, ro, paper, TOL, unit=False); L, M, Rr, how = figures(g2, co, ro, paper, TOL); Lc, Mc, Rc, howc = figures(g2, co, ro, paper, 2 * TOL)
    fn, un, cn, pn = "free: three figures fitted separately, half a photo pixel", "one outer figure used twice (moved 0.861 R), half a photo pixel", "one outer figure used twice, a whole photo pixel", "one outer figure used twice, edges set plumb and level"
    Lp = [plumb(i) for i in L]; Mp = [plumb(i) for i in M]; nsnap = sum(c_ for _, c_ in Lp) * 2 + sum(c_ for _, c_ in Mp); Lp = [i for i, _ in Lp]; Mp = [i for i, _ in Mp]; Rp = [moved(i, T) for i in Lp]
    V = {fn: spec_of(k, Lf, Mf, Rf), un: spec_of(k, L, M, Rr), pn: spec_of(k, Lp, Mp, Rp), cn: spec_of(k, Lc, Mc, Rc)}
    RING = {"S1 eighths 7/8": 7 / 8, "S2 sixths 5/6": 5 / 6, "S4 root-2 0.8536": (2 + math.sqrt(2)) / 4, "S5 root-3 0.8660": math.sqrt(3) / 2, "S6 golden 0.8541": 1 - 0.1459, "S7 sevenths 6/7 (control)": 6 / 7}
    for n, kv in RING.items(): V[n] = spec_of(kv, L, M, Rr)
    sc, _ = guard_table(V, SCAN, POSE, fn, {n: count(s) for n, s in V.items() if n in (fn, un, cn, pn)})
    ok = lambda n, base: sc[n][0] >= sc[base][0] - 0.01 and sc[n][1] <= sc[base][1] + 0.15
    unit_ok = ok(un, fn); ring_ok = [n for n in RING if ok(n, un)]; cf, cu, cc = count(V[fn]), count(V[un]), count(V[cn])
    plumb_ok = unit_ok and ok(pn, fn); base = pn if plumb_ok else un; ring_ok = [n for n in RING if ok(n, un)]
    if plumb_ok: L, M, Rr = Lp, Mp, Rp
    elif not unit_ok: L, M, Rr = Lf, Mf, Rf
    jt = joint_turns(L) * 2 + joint_turns(M); jt_t = sum(v <= 3 for v in jt); jt_c = sum(v > 30 for v in jt); print("arc joints", len(jt), "tangent<=3", jt_t, "corner>30", jt_c, "dropped specks", DROPPED)
    heads = sorted(big_arcs(L) + big_arcs(M), key=lambda h: (round(h[0][0], 1), h[1])); hb = bbox_of(L); mb = bbox_of(M); ex = 0.04
    xl = (hb[0] + hb[2]) / 2; xm = (mb[0] + mb[2]) / 2
    g1 = step("grid", "Circle and axes",
              f"The outer edge of the ring, R = 1, with its centre and both centre lines. What is constructed here: the ring, and one repeat (step 3). The figures inside are NOT constructed: their strokes are 2-3 photo pixels wide (one pixel = {PX} R), "
              f"so their outline is a free fit of the fewest straight lines and arcs that follow the scan within half a photo pixel - no proportional system can be tested on them, and none is claimed. "
              f"Scores (IoU / edge % R against the scan, fixed pose): three figures fitted separately {sc[fn][0]:.3f} / {sc[fn][1]:.2f} ({cf['arcs']} arcs, {cf['lines']} lines); one outer figure used twice {sc[un][0]:.3f} / {sc[un][1]:.2f} ({cu['arcs']} arcs, {cu['lines']} lines) - "
              f"{'within the guard (IoU at most 0.01 lower, edge at most 0.15 higher), so this is drawn' if unit_ok else 'outside the guard, so the three separate fits are drawn'}; "
              f"with every straight edge that lies within 8 degrees of plumb or level SET plumb or level ({nsnap} edges; designer rule - the strokes of the print are upright, and a 2-pixel edge fixes its own angle no better than that) {sc[pn][0]:.3f} / {sc[pn][1]:.2f} - {'within the guard as well: drawn' if plumb_ok else 'outside the guard: not used'}; "
              f"the same fit at a whole photo pixel {sc[cn][0]:.3f} / {sc[cn][1]:.2f} ({cc['arcs']} arcs, {cc['lines']} lines) - the honest grain of the photo, at which the one-pixel light lines between the strokes start to close. The old traced outline (235 points) scored 0.979 / 0.08 against the scan it was traced from.",
              [circ((0, 0), 1), LN((0, -1), (0, 1)), LN((-1, 0), (1, 0)), dot((0, 0))])
    g2s = step("grid", "Ring weight",
               f"The inner edge of the ring, measured: {k:.3f} R (least-squares circle; the two fitted centres lie {gap:.3f} R apart, drawn on one centre). The ring is {1 - k:.3f} R thick. "
               f"Six systems offer a value for this ONE ratio, scored with the figures unchanged: " + "; ".join(f"{n} {sc[n][0]:.3f} / {sc[n][1]:.2f}" for n in RING) + f". Within the guard of the measured ratio ({sc[un][0]:.3f} / {sc[un][1]:.2f}): {', '.join(x.split(' (')[0] for x in ring_ok) if ring_ok else 'none'}. "
               f"Root-2, golden and the sevenths control all land within a tenth of a pixel of the measured edge, so the scan cannot tell them apart and a single ratio proves nothing: the ring is drawn as measured.", [circ((0, 0), k)])
    g3 = step("grid", "One figure, used twice",
              f"Logic found: the right-hand figure is the left-hand figure moved {T:.3f} R to the right - moved, not mirrored (laid over each other, the two share 0.91 of their ink when moved and 0.79 when mirrored). "
              f"So the outer figure is drawn once, in the left box ({hb[2] - hb[0]:.2f} R wide, from {abs(hb[1]):.2f} R above the centre to {hb[3]:.2f} R below), and the box is moved along the level line to its second place. "
              f"The middle figure stands between them: its box is centred {xm:+.3f} R from the axis, the outer boxes {xl:+.3f} and {xl + T:+.3f} R; half the move is {T / 2:.3f} R. The move measures {T:.3f} R; the ring's inner radius is {k:.3f} - {abs(T - k) / PX:.1f} pixel apart, noted, not used.",
              [LN((hb[0], hb[1]), (hb[2], hb[1])), LN((hb[2], hb[1]), (hb[2], hb[3])), LN((hb[2], hb[3]), (hb[0], hb[3])), LN((hb[0], hb[3]), (hb[0], hb[1])),
               LN((hb[0] + T, hb[1]), (hb[2] + T, hb[1])), LN((hb[2] + T, hb[1]), (hb[2] + T, hb[3])), LN((hb[2] + T, hb[3]), (hb[0] + T, hb[3])), LN((hb[0] + T, hb[3]), (hb[0] + T, hb[1])),
               LN((xl, hb[1] - ex), (xl + T, hb[1] - ex)), dot((xl, hb[1] - ex)), dot((xl + T, hb[1] - ex))])
    hs = heads[:6]
    g4 = step("grid", "Round parts of the figures",
              f"The only round parts large enough to read: {len(hs)} arcs that turn more than 110 degrees, radii {', '.join(f'{h[1]:.3f}' for h in hs)} R ({', '.join(f'{h[1] / PX:.1f}' for h in hs)} photo pixels). "
              f"They are the round heads of the upright strokes and the light channels round them; shown whole, with their centres. Their radii are fitted, 2-4 pixels each, so no ratio between them is read. Every other curve of the outline is a short fitted arc, not a kit circle.",
              [circ(h[0], h[1]) for h in hs] + [dot(h[0]) for h in hs]) if hs else None
    notes = dict(u=f"Closed paths of straight lines and arcs (tools/arcfit.py, tolerance half a photo pixel), fitted to the AVERAGE of the left-hand and right-hand figures after one is moved onto the other; the light openings inside are cut out. "
                   f"Edges within 8 degrees of plumb or level are set plumb or level; the arcs are re-spanned between the moved corners. Of the {len(jt)} joints of the three figures that touch an arc, {jt_t} are tangent within 3 degrees, {jt_c} are corners (more than 30 degrees) and {len(jt) - jt_t - jt_c} lie between: after the edges were set plumb the arcs are no longer tangent by construction, so this is NOT a tangent-arc drawing in the strict sense. The figure joins the ring at its foot. No construction is claimed for these strokes: this is a free fit, said plainly.",
                 r=f"The same paths, moved {T:.3f} R to the right: one drawing, used twice.",
                 m=f"The middle figure, with the 1 on the axis, joined to the ring at the top: fitted on its own, the same way. Free fit, no construction claimed.")
    spec = spec_of(k, L, M, Rr, [s for s in (g1, g2s, g3, g4) if s], notes); c = count(spec)
    spec["params"] = dict(kind="ring constructed; figures as free lines and arcs (DESIGN-RULES guard case)", arc_joints=dict(total=len(jt), tangent_within_3deg=jt_t, corners_over_30deg=jt_c), photo_pixel_R=PX, ring_inner=r5(k), centre_gap=round(gap, 4), outer_px_radius=round(ro, 4), move_R=T,
                          system="none for the figures (free tangent arcs kept); ring measured; one repeat by translation", passed_guard=False, unit_repeat_within_guard=bool(unit_ok), plumb_level_within_guard=bool(plumb_ok), edges_set_plumb_or_level=nsnap, ring_ratio_within_guard=ring_ok,
                          arcfit=dict(tol_frame_px=round(TOL, 2), used=str(how), coarse=str(howc)), scores={n: dict(iou=v[0], edge_pct=v[1]) for n, v in sc.items()}, before="5 steps, 235 traced points; IoU 0.9787, edge 0.079", **c)
    m = score(spec, SCAN, POSE, OUT.replace(".json", ".verify.png")); put_fit(spec, m, "the scan on disk, fixed pose = the ring's fitted centre and radius"); write(spec, OUT)
if __name__ == "__main__": build()
