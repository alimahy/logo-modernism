"""Book p.21, mark 4 - two crossed hawk feathers in a ring (maru ni chigai takanoha).
v2 (user rejected the plain X of two capsules). Read off the scan with each feather turned horizontal (width profile every 0.04 R,
brightness profiles along and across the shaft), then fitted with the blurred comparison:
  - a feather is a round-ended bar, half-width b. BOTH ends measure as half circles of the same radius; what makes it a feather is
    that it is not centred on the crossing: the tip (top) end circle sits `at` from the crossing, the quill (bottom) one only `aq`
  - the shaft is a double white line (two white lines, black between), tip to quill, and a thin bare quill sticks out below the vane
  - barb slits: white lines at 45 degrees to the shaft, leaning towards the tip - so they are vertical on one side of the vane and
    horizontal on the other. Three near the tip (t1..t3 from the crossing), three below the crossing (m1..m3); the two sides are
    staggered by ds
  - the feather running bottom-left to top-right lies on top: a white outline g wide separates it from the one behind, and only
    its shaft runs through the crossing. The back feather is its mirror image across the vertical.
NOT drawn: the fine curved down-lines at the quill ends (a blur in the scan, not readable)."""
import math, sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Example of Japanese mon — family crests dating back to the 12th century"
PARAMS = dict(ri=5 / 6, b=5 / 16, at=0.5, aq=0.375, cx=0.024, cy=0.018, e=0.015, g=0.026, uq=0.8, s0=0.075, se=1 / 12,
              ri_fit=0.840, b_fit=0.315, at_fit=0.500, aq_fit=0.372, se_fit=0.085, uq_fit=0.78)   # *_fit = the fitted value each tidy number replaces; only quoted in the notes
# v2 fit 2026-12-05 (blurred comparison, sigma 4 then 2): b .3151 at .5002 aq .3719 cx .0237 cy .0177 ri .8402; slits t .072 .161 .243, m -.261 -.345 -.424, stagger .0305;
# shaft white line out to .042, core .0155, g .0256, slit width .008-.013. Forcing cx = cy = 0 doubles the loss (.0251 vs .0122).
# Fixer 2026-12-06 (numbers-and-notes pass, drawing unchanged within one third of a scan pixel). Tied in build():
#   slits = ONE start s0 + ONE step se: marks s0 + j*se, j = 0, 1, 2 (tip side) and -4, -5, -6 (below the crossing)
#   one hairline pen e: slit width e, shaft core e either side of the diagonal;  white shaft line as wide as the outline gap: q = e + g;  stagger = g
# Tidy values ("drawn as"; interval.py NOISE 0.0135: ri strict [.812,.866]; b [.288,.341]; aq, at, uq, s0, e open-ended = the floor is too coarse, verifier guard only):
#   ri 5/6, b 5/16, aq 3/8, at 1/2, se 1/12, uq 4/5. Measured (4): crossing offset, g, e, s0.
FREE = ["b", "at", "aq"]; STEP = dict(b=0.02, at=0.03, aq=0.03, cx=0.02, cy=0.02, e=0.005, g=0.01, ri=0.01, uq=0.03, s0=0.02, se=0.01)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
if os.environ.get("FREE"): FREE = os.environ["FREE"].split(",")
R5 = lambda q: [round(q[0], 5), round(q[1], 5)]
def mirror(it):
    """mirror image across the vertical axis (x -> -x); arcs keep running clockwise"""
    it = json.loads(json.dumps(it)); t = it["t"]
    if t == "path": it["segs"] = [mirror(g) for g in reversed(it["segs"])]
    elif t == "poly": it["pts"] = [[-x, y] for x, y in reversed(it["pts"])]
    elif t == "line": it["a"], it["b"] = [-it["b"][0], it["b"][1]], [-it["a"][0], it["a"][1]]
    else:
        it["c"] = [-it["c"][0], it["c"][1]]
        if t == "arc": it["a0"], it["a1"] = round(180 - it["a1"], 4), round(180 - it["a0"], 4)
    return it
def shift(it, d):
    it = json.loads(json.dumps(it)); t = it["t"]; mv = lambda q: R5((q[0] + d[0], q[1] + d[1]))
    if t == "path": it["segs"] = [shift(g, d) for g in it["segs"]]
    elif t == "poly": it["pts"] = [mv(q) for q in it["pts"]]
    elif t == "line": it["a"], it["b"] = mv(it["a"]), mv(it["b"])
    else: it["c"] = mv(it["c"])
    return it
def capsule(at, aq, b):
    return {"t": "path", "closed": True, "segs": [line([-aq, -b], [at, -b]), arc([at, 0], b, -90, 90), line([at, b], [-aq, b]), arc([-aq, 0], b, 90, 270)]}
def slit_end(us, at, b):
    """how far out (s = distance from the shaft) the 45-degree line from shaft point us meets the outline"""
    if us + b <= at: return b
    k = us - at; return (-k + math.sqrt(max(0.0, 2 * b * b - k * k))) / 2      # (k + s)^2 + s^2 = b^2
def feather_frame(p):
    """one feather, shaft along +x towards the tip, crossing point at the origin: dict of item lists"""
    b, at, aq, g, e = (p[k] for k in ("b", "at", "aq", "g", "e")); q, qc, ws, ds = e + g, e, e, g; h = ws / math.sqrt(2); x0, x1 = -(aq + b), at + b
    rect = lambda xa, xb, hw: poly([(xa, -hw), (xb, -hw), (xb, hw), (xa, hw)])
    slits = []; marks = []
    for j in (0, 1, 2, -4, -5, -6):
        for side in (-1, 1):
            us = p["s0"] + j * p["se"] + side * ds / 2; s = slit_end(us, at, b) + 0.012; v0 = q - 0.004
            slits.append(poly([(us + v0 - h, side * v0), (us + v0 + h, side * v0), (us + s + h, side * s), (us + s - h, side * s)])); marks.append((us, side, s - 0.012))
    return dict(halo=[capsule(at, aq, b + g)], vane=[capsule(at, aq, b)], shaft=[rect(x0, x1, q), rect(x0, x1, qc)], stub=[rect(-p["uq"], x0 + 0.01, qc)], slits=slits, marks=marks)
def build(p):
    ri, b, at, aq, g, e = (p[k] for k in ("ri", "b", "at", "aq", "g", "e")); q = e + g; fr = lambda v: str(Fraction(v).limit_denominator(16)); X = (0.0, 0.0); Rc = [round(-p["cx"], 5), round(-p["cy"], 5)]; F = feather_frame(p)   # origin = the crossing (so the mirror axis is the vertical through it); the ring centre sits (-cx, -cy) from it
    front = lambda it: shift(rot_item(it, -45), X)                 # tip up-right
    back = lambda it: shift(mirror(rot_item(it, -45)), X)          # its mirror image: tip up-left
    def feather(place, halo):
        its = [paper(place(F["halo"][0]))] if halo else []
        its += [ink(place(F["vane"][0])), paper(place(F["shaft"][0])), ink(place(F["shaft"][1])), ink(place(F["stub"][0]))] + [paper(place(s)) for s in F["slits"]]
        return its
    pt = lambda u, v: front(dot([u, v]))["c"]
    ends = [pt(at, 0), pt(-aq, 0)]; mk = [m for m in F["marks"]]
    g_axes = [front(line([-0.8, 0], [0.8, 0]))]
    g_marks = [front(circle([0, 0], at)), front(circle([0, 0], aq)), dot(ends[0]), dot(ends[1])]
    g_ends = [circle(ends[0], b), circle(ends[1], b)]
    g_sides = [front(line([-aq, s * b], [at, s * b])) for s in (-1, 1)]
    g_shaft = [front(line([-(aq + b), s * q], [at + b, s * q])) for s in (-1, 1)]
    g_slits = [front(line([us, 0], [us + s, side * s])) for us, side, s in mk] + [dot(pt(us, 0)) for us, side, s in mk]
    g_halo = [front(capsule(at, aq, b + g))]
    both = lambda items: items + [(dot(R5((2 * X[0] - it["c"][0], it["c"][1]))) if it["t"] == "dot" else shift(mirror(shift(it, (-X[0], -X[1]))), X)) for it in items]
    steps = [
     step("grid", "Ring", f"Outer circle R = 1; the ring's inner edge is drawn as {fr(ri)} R (the scan cannot tell {fr(ri)} from {p['ri_fit']:.3f}). Measured from the scan: the feathers cross {math.hypot(*Rc):.3f} R right of and below the ring centre, at the second dot, where a level line and an upright are ruled.", [circle(Rc, 1), circle(Rc, ri), dot(Rc), dot([0, 0]), line([-0.8, 0], [0.8, 0]), line([0, -0.8], [0, 0.8])]),
     step("grid", "Two shafts", "Bisect the right angles at the crossing point: two diagonals at 45°, one the mirror image of the other.", both(g_axes)),
     step("grid", "Tip and quill centres", f"Along each shaft the tip centre is drawn as {fr(at)} R above the crossing and the quill centre as {fr(aq)} R below it (the scan cannot tell these from {p['at_fit']:.3f} and {p['aq_fit']:.3f}): the feather sits high on the crossing.", both(g_marks)),
     step("grid", "End circles", f"Radius drawn as {fr(b)} R on those points, the same at both ends of a feather (the scan cannot tell {fr(b)} from {p['b_fit']:.3f}; 3/10 tested, worse).", both(g_ends)),
     step("grid", "Vane edges", "The two lines touching both end circles.", both(g_sides)),
     step("grid", "Outline of the front feather", f"Measured from the scan: the same shape {g:.3f} R larger, the white gap that lifts the front feather off the back one.", g_halo),
     step("grid", "Shaft", f"Measured from the scan: a hairline pen of {e:.3f} R; the black core is one pen either side of each diagonal and the white line beside it is as wide as the outline gap, so the parallels sit {q:.3f} R out.", both(g_shaft)),
     step("grid", "Barb slits", f"Measured from the scan: the first mark is {p['s0']:.3f} R above the crossing; step an opening drawn as {fr(p['se'])} R (the scan cannot tell {fr(p['se'])} from {p['se_fit']:.3f}) to two more marks above and to the fourth, fifth and sixth below. From each mark a hairline at 45° to the shaft, leaning to the tip, the two sides staggered by the outline gap: upright on one side of the vane, level on the other.", both(g_slits)),
     step("shape", "Ring", "The disc, then the inner circle knocked out.", [ink(circle(Rc, 1)), paper(circle(Rc, ri))]),
     step("shape", "Back feather", f"Vane, double-line shaft and slits; the bare quill is drawn out to {fr(p['uq'])} R from the crossing (the scan cannot tell {fr(p['uq'])} from {p['uq_fit']:.2f}).", feather(back, False)),
     step("shape", "Front feather", "White outline first, then the same feather mirrored on top: only its shaft runs through the crossing. The fine curved lines at the quill ends are not drawn: the scan cannot resolve them.", feather(front, True)),
    ]
    for lab, u in (("Two shafts", 1), ("Tip and quill centres", 4), ("End circles", 2), ("Vane edges", 2), ("Shaft", 2), ("Barb slits", 24)):
        s = next(x for x in steps if x["label"] == lab); s["unit"] = u; s["repeat"] = {"mirror": 90}
    info = dict(shaft_line=round(q, 4), length=round(at + aq + 2 * b, 4), tip_reach=round(at + b, 4), quill_reach=round(aq + b, 4))
    return {"id": "p021-04", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": [541, 152, 639, 250], "index": 4, "name": os.environ.get("NAME", "Crossed hawk feathers in a ring"), "caption": CAP,
            "family": "ring + bars", "symmetry": 2, "style": {"stroke": 0.008, "fill": True}, "status": "confirmed", "params": dict({k: round(v, 5) for k, v in p.items()}, **info), "steps": steps}
finish(build(PARAMS), __file__, "shapes/p021/p021-04.json")
