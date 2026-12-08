"""Book p.21, mark 10 - seven pierced discs (shichiyo): one in the middle, six stepped around it.
v2 (user asked where the pitch circle comes from): everything hangs on ONE guide circle, G = 1.
  - the diameter of G is divided in three; one third of the radius is the compass opening
  - centres sit two thirds out (pitch circle 2/3), the pitch opening stepped round six times
  - seven guide discs of radius 1/3 touch each other, the middle one and G (tangency geometry, cf. RESEARCH D)
  - the printed discs are those circles drawn in by half a gap, so a white hairline g separates neighbours
This is the old fitted model (pitch .675, disc .325 of the INK hull) re-based: hull = G - g/2, so .675 = (2/3)/(1 - g/2).
Only g (hairline) and rh (hole) are measured numbers."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Example of Japanese mon — family crests dating back to the 12th century"
def meta(i, name, crop, fam, sym, p, steps, fill=True, sw=0.008):
    return {"id": f"p021-{i:02d}", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": crop, "index": i, "name": name, "caption": CAP, "family": fam,
            "symmetry": sym, "style": {"stroke": sw, "fill": fill}, "status": "confirmed", "params": p, "steps": steps}

PARAMS = dict(g=0.025, rh=0.10)   # units of the guide circle. g is MEASURED: blurred fit .030, hard-threshold IoU prefers .020 (under one raw pixel either way).
# rh: blurred fit .105, IoU and tools/snap.py (coach) prefer 1/10 - adopted. v1 was the same drawing: .675/.325/.105 of the ink hull.
FREE = ["g", "rh"]; STEP = dict(g=0.01, rh=0.01)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def build(p):
    g, rh = p["g"], p["rh"]; d = 2 / 3; rg = 1 / 3; rd = rg - g / 2; th = [-90 + 60 * k for k in range(6)]; C = [P(d, t) for t in th]
    tick = lambda y: line([-0.035, y], [0.035, y])
    steps = [
     step("grid", "Guide circle and axis", "One circle, R = 1, with a vertical through the centre.", [circle([0, 0], 1), line([0, -1], [0, 1]), dot([0, 0])]),
     step("grid", "Divide the diameter in three", "Find the compass opening that steps down the axis from top to bottom in exactly six: 1/3 R. Three equal circles then fill the diameter.",
          [tick(-1 + k / 3) for k in range(7)] + [circle([0, y], rg) for y in (-d, 0, d)] + [dot([0, -d])]),
     step("grid", "Pitch circle", "Centre on the middle, through the centre of the top circle: radius 2/3 R. That point is the first of the six.", [circle([0, 0], d)]),
     step("grid", "Step around", "Open the compass to the pitch radius, stand it on the first point and strike the pitch circle; move to the new point and repeat. It closes after six steps.",
          [arc(P(d, t), d, t + 120 - 9, t + 120 + 9) for t in th] + [dot(P(d, t)) for t in th[1:]]),
     step("grid", "Seven touching circles", "Radius 1/3 R on every centre. Each touches its neighbours, the middle one and the guide circle.", [circle(c, rg) for c in C]),
     step("grid", "Hairline", f"Draw each disc {g / 2:.4f} R inside its circle (radius {rd:.4f} R): a white line {g:.3f} R wide is left between neighbours. This gap is the one measured number.", [circle(C[0], rd), circle([0, 0], rd)] + [circle(c, rd) for c in C[1:]]),
     step("grid", "Hole circles", f"Radius {rh:.2f} R on the same seven centres: a tenth of the guide radius (measured 0.100-0.105).", [circle(C[0], rh), circle([0, 0], rh)] + [circle(c, rh) for c in C[1:]]),
     step("shape", "Middle disc", "The disc, then its hole.", [ink(circle([0, 0], rd)), paper(circle([0, 0], rh))]),
     step("shape", "Six discs", "One pierced disc, turned six times.", [it for c in C for it in (ink(circle(c, rd)), paper(circle(c, rh)))]),
    ]
    rep = {"Step around": None, "Seven touching circles": 1, "Six discs": 2}
    for s in steps:
        if rep.get(s["label"]): s["unit"] = rep[s["label"]]; s["repeat"] = {"n": 6}
    return meta(10, "Seven pierced discs", [546, 338, 646, 442], "circles", 6, dict(p, pitch="2/3", guide_disc="1/3", disc_radius=round(rd, 4), ink_hull=round(1 - g / 2, 4)), steps)
finish(build(PARAMS), __file__, "shapes/p021/p021-10.json")
