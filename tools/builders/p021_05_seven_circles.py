"""Book p.21, mark 5 - seven interlaced circles (shippo / 'seed of life'). One number: every circle has radius 1/2 (of the mark's full radius, which is
never drawn). Grid = the compass walk only (fixer, review 2026-12-05: hexagon and outer circle + spokes were not used by the shape and are gone).
Fixer 2026-12-06: r is not a measurement but the unit (the mark has no free number); interval.py NOISE 0.0203: fitted 0.501, strict [0.490, 0.512], 1/2 inside."""
import math, sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
PARAMS = dict(r=0.5, sw=0.018); FREE = []
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def build(p):
    r = p["r"]; d = 1 - r; th = [-90 + 60 * k for k in range(6)]
    C = [P(d, t) for t in th]                      # the six centres, top first, clockwise
    # compass ticks: with the point on one centre and the same opening, a short arc cuts the first circle at the next centre
    def tick(k):
        nxt = C[(k + 1) % 6]; a = math.degrees(math.atan2(nxt[1] - C[k][1], nxt[0] - C[k][0]))
        return arc(C[k], r, a - 14, a + 14)
    fr = str(Fraction(r).limit_denominator(12)); six = [circle(c, r) for c in C]     # the unit (top mark) first, then each turned +60 deg
    steps = [
     step("grid", "First circle", f"Any compass opening will do: it is the only one used and is never changed, and the finished mark comes out four times as wide (here {fr}, so that the mark's full radius is 1).", [circle([0, 0], r), dot([0, 0])]),
     step("grid", "Starting point", "Any point on the circle - here the top.", [line([0, 0], C[0]), dot(C[0])]),
     step("grid", "Step around", "Keep the opening, put the point on the last mark, cut the circle: exactly six steps close the round (the side of a hexagon equals its radius).",
          [x for k in range(5) for x in (tick(k), dot(C[k + 1]))] + [tick(5)]),
     step("grid", "Second circle", "Same opening, point on the top mark. It passes through the middle and through the two marks next to it.", [circle(C[0], r)]),
     step("grid", "The other five", "The same circle on each of the other marks in turn: six circles round the first, each through the middle and both neighbours.", six),
     step("shape", "Centre circle", f"Radius {fr}.", [circle([0, 0], r)]),
     step("shape", "Six circles", f"Radius {fr} on the six marks: one circle, turned six times.", [circle(c, r) for c in C]),
    ]
    for s_ in steps[4], steps[6]: s_["unit"] = 1; s_["repeat"] = {"n": 6}
    return {"id": "p021-05", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": [640, 152, 732, 250], "index": 5,
            "name": "Seven interlaced circles (shippo)", "caption": "Example of Japanese mon — family crests dating back to the 12th century",
            "family": "circles", "symmetry": 6, "style": {"stroke": round(p["sw"], 4), "fill": False}, "status": "confirmed", "params": p, "steps": steps}
finish(build(PARAMS), __file__, "shapes/p021/p021-05.json")
