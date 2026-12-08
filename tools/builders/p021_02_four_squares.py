"""Book p.21, mark 2 - four squares set on their corner inside a ring (maru ni sumitate yotsume)."""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
E = lambda k, v: float(os.environ.get(k, v))
ri, h, g, dot_r = E("RI", 0.83), E("H", 0.83), E("G", 0.03), E("DOT", 0.016)
s = h / math.sqrt(2)                      # half side of the big square
uv = lambda u, v: ((u + v) / math.sqrt(2), (u - v) / math.sqrt(2))     # square's own axes -> page
sq = lambda su, sv: [uv(su * g / 2, sv * g / 2), uv(su * s, sv * g / 2), uv(su * s, sv * s), uv(su * g / 2, sv * s)]
quads = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
cen = lambda su, sv: list(uv(su * (s + g / 2) / 2, sv * (s + g / 2) / 2))
big = [[h, 0], [0, h], [-h, 0], [0, -h]]
steps = [
 step("grid", "Outer circle", "R = 1.", [circle([0, 0], 1)]),
 step("grid", "Inner circle", f"Radius {ri:.2f} R: the ring is {1 - ri:.2f} R thick.", [circle([0, 0], ri)]),
 step("grid", "Axes", "Vertical and horizontal through the centre.", [line([-1, 0], [1, 0]), line([0, -1], [0, 1])]),
 step("grid", "Square on its corner", "Join the four points where the axes meet the inner circle." if abs(h - ri) < 1e-6 else f"Corners on the axes at {h:.2f} R.",
      [line(big[i], big[(i + 1) % 4]) for i in range(4)]),
 step("grid", "Diagonal cross", f"Two 45° lines through the centre quarter the square; a channel {g:.3f} R wide runs along each.",
      [line(list(uv(-s, 0)), list(uv(s, 0))), line(list(uv(0, -s)), list(uv(0, s)))] +
      [line(list(uv(-s, k * g / 2)), list(uv(s, k * g / 2))) for k in (-1, 1)] + [line(list(uv(k * g / 2, -s)), list(uv(k * g / 2, s))) for k in (-1, 1)]),
 step("grid", "Eyes", "The centre of each small square.", [dot(cen(*q)) for q in quads]),
 step("shape", "Ring", "", [ink(circle([0, 0], 1)), paper(circle([0, 0], ri))]),
 step("shape", "Four squares", "", [ink(poly(sq(*q))) for q in quads]),
 step("shape", "Eyes", f"A dot of radius {dot_r:.3f} R knocked out of each square.", [paper(circle(cen(*q), dot_r)) for q in quads]),
]
for lab in ("Four squares", "Eyes"):          # one square, four quarter-turns
    st = next(x for x in steps if x["label"] == lab and x["role"] == "shape"); st["unit"] = 1; st["repeat"] = {"n": 4}
spec = {"id": "p021-02", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": [636, 64, 728, 160], "index": 2,
        "name": "Four squares in a ring (yotsume)", "caption": "Example of Japanese mon — family crests dating back to the 12th century",
        "family": "ring + square", "symmetry": 4, "style": {"stroke": 0.008, "fill": True}, "status": "confirmed",
        "params": {"ring_inner": ri, "square_half_diagonal": h, "channel": g, "eye_radius": dot_r}, "steps": steps}
save(spec, os.environ.get("OUT") or os.path.join(os.path.dirname(__file__), "..", "..", "shapes", "p021", "p021-02.json"))
