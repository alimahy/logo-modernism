"""Book p.29 (pages/p014.jpeg), caption 13 - poster for the 33rd Venice Biennale 1966, Bob Noorda / Unimark: the big black figure only.
Three equal upright panels in a square; each holds the same numeral 3, cut by the panel's left edge. Panels 1 and 2: black 3 on white.
Panel 3: reversed (white 3 on black, black counters). The lettering and the hairline frame of the poster are not drawn.
Units here: panel width a = 0.6, square = 1.8 x 1.8 centred on the origin (p[...] below are in panel widths, x from the panel's left edge, y from the top).
How the 3 was found (builderC, 2026-12-06): contour of the perspective-rectified scan, circle fits per arc.
  - the two counters are clean circles (rms 0.0015 a) whose centres lie LEFT of the cut edge
  - one circle per bowl does not fit the outside (rms 0.009 a, residual changes sign four times); two tangent arcs per bowl do (rms 0.003 a):
    a big arc centred near the edge (top of the upper bowl, bottom of the lower bowl) running into a smaller arc towards the waist
  - an ellipse per bowl fits about as well - the numeral is probably an enlarged letterform; the arcs are a measured description, not a known construction
Measured from the scan: xb, rb1, rs1, t1, rs2, t2, xc, yc1, rc1, yc2, rc2 (11). Drawn as: big upper circle touches the top, big lower circle
touches the bottom and the next panel edge (rb2 = 1 - xb), panels equal, figure square (photo: H/W = 1.007)."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Poster for the 33rd Venice Biennale, created by the Dutch designer Bob Noorda in 1966 for the Milan office of Unimark International"
PARAMS = dict(xb=0.034, rb1=0.8245, rs1=0.611, t1=-5.2, rs2=0.768, t2=24.9, xc=-0.091, yc1=0.832, rc1=0.3365, yc2=2.088, rc2=0.425)   # contour fits gave .04/.818/.624/-5.5/.754/27/-.09/.822/.351/2.088/.42 (IoU .945); one fit_ss pass -> these (IoU .956)
FREE = ["xb", "rb1", "rs1", "t1", "rs2", "t2", "xc", "yc1", "rc1", "yc2", "rc2"]; STEP = {k: 0.01 for k in FREE}; STEP.update(t1=2, t2=2)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
A = 0.6
def build(p):
    xb, rb1, rs1, t1, rs2, t2, xc = (p[k] for k in ("xb", "rb1", "rs1", "t1", "rs2", "t2", "xc")); rb2 = 1 - xb; yb1 = rb1; yb2 = 3 - rb2
    U = lambda q, e=0: [round(-0.9 + A * (q[0] + e), 5), round(-0.9 + A * q[1], 5)]
    B1, B2 = (xb, yb1), (xb, yb2)
    c1 = (xb + (rb1 - rs1) * math.cos(math.radians(t1)), yb1 + (rb1 - rs1) * math.sin(math.radians(t1)))
    c2 = (xb + (rb2 - rs2) * math.cos(math.radians(t2)), yb2 + (rb2 - rs2) * math.sin(math.radians(t2)))
    T1 = (xb + rb1 * math.cos(math.radians(t1)), yb1 + rb1 * math.sin(math.radians(t1))); T2 = (xb + rb2 * math.cos(math.radians(t2)), yb2 + rb2 * math.sin(math.radians(t2)))
    W = max(cc2(c1, rs1, c2, rs2), key=lambda q: q[0])
    top = (0, yb1 - math.sqrt(rb1 ** 2 - xb ** 2)); bot = (0, yb2 + math.sqrt(rb2 ** 2 - xb ** 2)); tt = (xb, 0); bb = (xb, 3)
    def three(e):      # closed outline, clockwise: top of the cut edge - big arc - small arc - waist - small arc - big arc - back up the edge
        u = lambda q: U(q, e)
        return {"t": "path", "closed": True, "segs": [seg(u(B1), A * rb1, u(top), u(T1)), seg(u(c1), A * rs1, u(T1), u(W)), seg(u(c2), A * rs2, u(W), u(T2)), seg(u(B2), A * rb2, u(T2), u(bot)), line(u(bot), u(top))]}
    def rev(e):        # the black ground of the reversed panel: along the top, down the right edge, along the bottom, back up the outline of the 3
        u = lambda q: U(q, e)
        return {"t": "path", "closed": True, "segs": [line(u(tt), u((1, 0))), line(u((1, 0)), u((1, 3))), line(u((1, 3)), u(bb)), seg(u(B2), A * rb2, u(bb), u(T2), ccw=True), seg(u(c2), A * rs2, u(T2), u(W), ccw=True),
                                                      seg(u(c1), A * rs1, u(W), u(T1), ccw=True), seg(u(B1), A * rb1, u(T1), u(tt), ccw=True)]}
    def counter(e, yc, rc):
        h = math.sqrt(rc ** 2 - xc ** 2); u = lambda q: U(q, e)
        return {"t": "path", "closed": True, "segs": [seg(u((xc, yc)), A * rc, u((0, yc - h)), u((0, yc + h))), line(u((0, yc + h)), u((0, yc - h)))]}
    cnt = lambda e: [counter(e, p["yc1"], p["rc1"]), counter(e, p["yc2"], p["rc2"])]
    circ = lambda e: [circle(U(B2, e), A * rb2), dot(U(B2, e)), circle(U(B1, e), A * rb1), dot(U(B1, e)), circle(U(c1, e), A * rs1), dot(U(c1, e)), circle(U(c2, e), A * rs2), dot(U(c2, e)),
                      circle(U((xc, p["yc1"]), e), A * p["rc1"]), dot(U((xc, p["yc1"]), e)), circle(U((xc, p["yc2"]), e), A * p["rc2"]), dot(U((xc, p["yc2"]), e))]
    g1 = circ(0)
    steps = [
     step("grid", "Square and three panels", "A square, divided into three equal upright panels (width a). The photo gives height : width = 1.007; drawn as a square. Each panel will hold the same 3, cut off by the panel's left edge.",
          [line(U((0, 0)), U((3, 0))), line(U((3, 0)), U((3, 3))), line(U((3, 3)), U((0, 3))), line(U((0, 3)), U((0, 0))), line(U((1, 0)), U((1, 3))), line(U((2, 0)), U((2, 3))), dot([0, 0])]),
     step("grid", "Lower bowl circle", f"Radius {rb2:.2f} a, sitting in the bottom corner of the panel: drawn as touching the bottom edge and the next panel's edge (the fit lands within 0.01 a of both). Its centre is {xb:.2f} a inside the cut edge (measured from the scan).", g1[0:2]),
     step("grid", "Upper bowl circle", f"Radius {rb1:.3f} a (measured from the scan), centre straight above the first, drawn as touching the top edge.", g1[2:4]),
     step("grid", "Two inner circles", f"Towards the waist each bowl tightens: a circle of {rs1:.3f} a inside the upper one, touching it {abs(t1):.1f} deg above its horizontal, and one of {rs2:.3f} a inside the lower one, touching it {t2:.0f} deg below. They cross at the waist. All four numbers measured from the scan (two tangent arcs fit each bowl to 0.003 a; one circle does not). An ellipse per bowl fits about as well: the 3 is probably an enlarged letterform, so these arcs describe the outline - they are not a known construction.", g1[4:8]),
     step("grid", "Counter circles", f"Radii {p['rc1']:.3f} a and {p['rc2']:.3f} a, centres {abs(xc):.2f} a OUTSIDE the cut edge, so each counter is a little less than a half disc. Measured from the scan (clean circles, rms 0.0015 a).", g1[8:12]),
     step("grid", "Same circles in panels two and three", "Shift everything one and two panel widths to the right.", circ(1) + circ(2)),
     step("shape", "First 3", "Black. Down the outline: big arc, inner arc, waist, inner arc, big arc, then straight back up the cut edge. The two counters are cut out.", [ink(three(0))] + [paper(c) for c in cnt(0)]),
     step("shape", "Second 3", "The same in the second panel.", [ink(three(1))] + [paper(c) for c in cnt(1)]),
     step("shape", "Third panel, reversed", "Here the ground is black and the 3 is left white; its counters are black.", [ink(rev(2))] + [ink(c) for c in cnt(2)]),
    ]
    return {"id": "p029-01", "page": 29, "pdf_image": "pages/p014.jpeg", "crop": [548, 186, 856, 492], "index": 1, "name": "33rd Venice Biennale poster: three 3s", "caption": CAP, "family": "arcs in panels",
            "symmetry": 1, "style": {"stroke": 0.008, "fill": True}, "status": "pending",
            "params": dict(p, rb2=round(rb2, 4), yb1=yb1, yb2=round(yb2, 4), panel_a=A, waist=[round(W[0], 4), round(W[1], 4)], inner_centres=[[round(c1[0], 4), round(c1[1], 4)], [round(c2[0], 4), round(c2[1], 4)]], units="panel widths"), "steps": steps}
_spec = build(PARAMS); _out = os.path.join(os.path.dirname(__file__), "..", "..", "shapes/p029/p029-01.json")
if not os.environ.get("NOSAVE") and not os.environ.get("OUT") and os.path.exists(_out) and "fit" in (_old := json.load(open(_out, encoding="utf-8"))): _spec["fit"] = _old["fit"]   # verifier result survives a rebuild
finish(_spec, __file__, "shapes/p029/p029-01.json")
