"""Book p.21, mark 6 - square on its corner cut by eight hairlines into interlocking bars (four-fold pinwheel).
Worked in the square's own axes (u, v), then turned 45 degrees.
Fixer 2026-12-06: ONE measured opening k (inner line to mid-line), stepped three times to the outer line (t = 3k, tied) and used again for where the
short cuts stop (m = k, tied: they end on the crossing of two inner lines). Tidy values tested and rejected: side in fifths (k = 0.1414, reviewer:
IoU 0.9331 / edge 0.495), 1/7 (coach E8: IoU 0.9486 -> 0.9402). w = width of the white hairlines, the second measured opening (interval.py: 0.022, strict [0.009, 0.034]).
Scan (fixer 2026-12-06, METHOD B2/E11): INK=0.5 ASPECT="1.048,125" python tools/prep.py pages/p010.jpeg 728 150 832 252 shapes/p021/p021-06 <grid.png> 301
  ASPECT measured on the mark itself with tools/moment_aspect.py (before: about 1.04,130 borrowed from a round neighbour). symmetrise noise_floor 0.003825 -> 0.003122,
  same spec: verify_fill 0.9474 / 0.388 -> 0.9520 / 0.355. On the new scan interval.py (NOISE 0.003122): k 0.147, strict [0.142, 0.152]; 1/7: verifier worse."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Example of Japanese mon — family crests dating back to the 12th century"
def meta(i, name, crop, fam, sym, p, steps, fill=True, sw=0.008):
    return {"id": f"p021-{i:02d}", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": crop, "index": i, "name": name, "caption": CAP, "family": fam,
            "symmetry": sym, "style": {"stroke": sw, "fill": fill}, "status": "confirmed", "params": p, "steps": steps}

PARAMS = dict(k=0.147, w=0.022); FREE = ["k"]; STEP = dict(k=0.006)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def build(p):
    k, w = p["k"], p["w"]; t = 3 * k; m = k; s = 1 / math.sqrt(2); rots = [0, 90, 180, 270]
    uv = lambda u, v: [round((u + v) / math.sqrt(2), 5), round((u - v) / math.sqrt(2), 5)]
    rect = lambda u0, v0, u1, v1: paper(poly([uv(u0, v0), uv(u1, v0), uv(u1, v1), uv(u0, v1)]))
    cut1 = rect(-s - 0.02, k - w / 2, -m, k + w / 2)          # short: along an inner line, from the side in to the crossing of two inner lines
    cut2 = rect(-t - w / 2, t - w / 2, k + w / 2, t + w / 2)   # long: along an outer line, from the crossing of two outer lines to the far inner line
    L = lambda a, b: line(uv(*a), uv(*b)); R4 = lambda items: [rot_item(it, a) for a in rots for it in items]   # unit first, each copy turned +90 deg
    tick = lambda q, h=0.03: [L((q, -h), (q, h)), L((-h, q), (h, q))]
    steps = [
     step("grid", "Guide circle and axes", "R = 1, its centre marked, with a vertical and a horizontal through the centre.", [circle([0, 0], 1), line([-1, 0], [1, 0]), line([0, -1], [0, 1]), dot([0, 0])]),
     step("grid", "Square on its corner", f"Join the four points where the axes meet the circle. Half-side s = 1/√2 = {s:.3f} R.", R4([L((-s, -s), (s, -s)), dot([0, -1])])),
     step("grid", "Mid-lines", "Through the centre, parallel to the sides (join the middles of opposite sides).", [L((-s, 0), (s, 0)), L((0, -s), (0, s))]),
     step("grid", "One opening, stepped three times", f"Measured from the scan: {k:.3f} R; no simple rule found (fifths of the half-side and 1/7 R tested, both worse). Set the compass to it and step from the centre three times along each mid-line, both ways.",
          [x for j in (1, 2, 3) for q in (-j * k, j * k) for x in tick(q)] + [dot(uv(*c)) for q in (-k, k, -t, t) for c in ((q, 0), (0, q))]),
     step("grid", "Inner lines", f"Through the first marks, parallel to the mid-lines: {k:.3f} R either side.", [L((-s, q), (s, q)) for q in (-k, k)] + [L((q, -s), (q, s)) for q in (-k, k)]),
     step("grid", "Outer lines", f"Through the third marks: {t:.3f} R either side, three times the inner distance.", [L((-s, q), (s, q)) for q in (-t, t)] + [L((q, -s), (q, s)) for q in (-t, t)]),
     step("grid", "Four short cuts", "Each runs along an inner line, from the side of the square in to the first inner line that crosses it.",
          R4([L((-s, k), (-m, k)), dot(uv(-s, k)), dot(uv(-m, k))])),
     step("grid", "Four long cuts", "Each runs along an outer line, from the corner where two outer lines cross, past the near inner line, to the far inner line.",
          R4([L((-t, t), (k, t)), dot(uv(-t, t)), dot(uv(k, t))])),
     step("shape", "Square", "Solid, corners on the guide circle.", [ink(poly([[1, 0], [0, 1], [-1, 0], [0, -1]]))]),
     step("shape", "Eight cuts", f"Measured from the scan: white hairlines {w:.3f} R wide, a pen width of about one scan pixel. One short and one long cut, turned four times.", R4([cut1, cut2])),
    ]
    for i, u in ((1, 2), (6, 3), (7, 3), (9, 2)): steps[i]["unit"] = u; steps[i]["repeat"] = {"n": 4}
    return meta(6, "Interlocked bars in a square", [728, 150, 832, 252], "square", 4, dict(p, outer=round(t, 4), half_side=round(s, 4)), steps)
finish(build(PARAMS), __file__, "shapes/p021/p021-06.json")
