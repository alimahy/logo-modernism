"""Book p.21, mark 8 - four-point star cut from a disc: four lenses, each between the rim and a circle centred on a corner of the
square around the disc (tangent square: corners at (1, 1), tied - coach E4: c and rho stand in for each other when both are free).
Corner arcs of radius R would meet exactly on the axes; the print leaves a hairline there, so the compass is closed by half of it.
ONE measured number: the hairline g (named before fitting: g = 0 i.e. rho = 1 was tested by the coach and rejected, edge 0.447 -> 0.508)."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Example of Japanese mon — family crests dating back to the 12th century"
def meta(i, name, crop, fam, sym, p, steps, fill=True, sw=0.008):
    return {"id": f"p021-{i:02d}", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": crop, "index": i, "name": name, "caption": CAP, "family": fam,
            "symmetry": sym, "style": {"stroke": sw, "fill": fill}, "status": "confirmed", "params": p, "steps": steps}

PARAMS = dict(g=0.028)   # fitted 0.0279 (blurred loss 0.00491); hairline between two lenses where they meet on an axis; corner radius rho = 1 - g/2
FREE = ["g"]; STEP = dict(g=0.008)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def build(p):
    g = p["g"]; rho = 1 - g / 2; C = [1, -1]
    A = cc_near((0, 0), 1, C, rho, (0, -1)); B = cc_near((0, 0), 1, C, rho, (1, 0))
    lens = ink({"t": "path", "closed": True, "segs": [seg([0, 0], 1, A, B), seg(C, rho, B, A)]})
    rots = [0, 90, 180, 270]; corners = [rotp(C, a) for a in rots]; ends = [rotp([0, -1], a) for a in rots]
    R4 = lambda items: [rot_item(it, a) for a in rots for it in items]          # unit first, then each copy turned +90 deg
    steps = [
     step("grid", "Outer circle", "R = 1, with its centre marked.", [circle([0, 0], 1), dot([0, 0])]),
     step("grid", "Axes", "A vertical through the centre and the horizontal square to it. They cut the circle at four points: the points of the star.",
          [line([0, -1], [0, 1]), line([-1, 0], [1, 0])] + [dot(q) for q in ends]),
     step("grid", "Square around the circle", "Through each of the four points draw a line square to its axis. The four lines touch the circle and meet at four corners.",
          R4([line([-1, -1], [1, -1]), dot(C)])),
     step("grid", "Corner arcs, radius R", "Compass on a corner, opened to the radius of the circle: a quarter arc from one axis point to the next. Four such arcs meet exactly on the axes.",
          R4([arc(C, 1, 90, 180)])),
     step("grid", "Close the compass by half a hairline", f"Measured from the scan: a white hairline {g:.3f} R wide separates the lenses at the star's points (no simple rule tested better; with no hairline the fit is worse). So strike the arcs again {g / 2:.3f} R tighter, radius {rho:.3f} R; each cuts the outer circle twice.",
          R4([arc(C, rho, 90, 180), dot(list(A)), dot(list(B))])),
     step("shape", "Four lenses", "Each is the overlap of the disc and one corner arc: rim arc out, corner arc back. One lens, turned four times.", R4([lens])),
    ]
    for i, u in ((2, 2), (3, 1), (4, 3), (5, 1)): steps[i]["unit"] = u; steps[i]["repeat"] = {"n": 4}
    return meta(8, "Four-point star in a disc (shippo)", [642, 244, 739, 341], "circles", 4, dict(p, corner_radius=round(rho, 4)), steps)
finish(build(PARAMS), __file__, "shapes/p021/p021-08.json")
