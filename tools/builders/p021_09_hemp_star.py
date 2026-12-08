"""Book p.21, mark 9 - hemp-leaf star (asanoha) in a ring. Regular six-point star; lines are thin filled bars (viewer strokes are reserved for outline-only marks).
Fixer 2026-12-05. Tidy values named by the review BEFORE this fit: tip circle 5/6 R, ring edge 8/9 R. Construction that gives both: the radius stepped in six
(tips on the fifth mark), the outer sixth stepped in three (ring edge on the first mark: 5/6 + 1/18 = 8/9). Sixths and ninths are T2 values: the notes say
"drawn as", not "rule". Line weight w: the one measured number (interval.py NOISE 0.00819: 0.020, strict [0.007, 0.033]).
Fixer 2026-12-06, interval.py: rt 0.832, strict [0.793, 0.869], word 'drawn as 5/6'. ri 0.886, strict [0.863, 0.907]: 8/9 is not in the tool's list - by hand it is inside (dloss 0.0001),
edge inside the guard, IoU 0.003-0.010 below the free fit (IoU rises with any thicker line on this hairline mark). The tool's own word was 'drawn as 7/8' (dloss 0.0010,
IoU 0.779 / edge 0.42 with the scale refitted). The scan cannot tell 7/8, 8/9 and 0.886 apart; 8/9 kept: named before fitting and nearest the fit."""
from fractions import Fraction

import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Example of Japanese mon — family crests dating back to the 12th century"
def meta(i, name, crop, fam, sym, p, steps, fill=True, sw=0.008):
    return {"id": f"p021-{i:02d}", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": crop, "index": i, "name": name, "caption": CAP, "family": fam,
            "symmetry": sym, "style": {"stroke": sw, "fill": fill}, "status": "confirmed", "params": p, "steps": steps}

PARAMS = dict(ri=8 / 9, rt=5 / 6, w=0.02, ri_fit=0.886, rt_fit=0.832); FREE = ["ri", "rt"]; STEP = dict(ri=0.01, rt=0.01)   # *_fit = free fit of both (interval.py best fit 2026-12-06: 0.8859 / 0.8321, loss 0.01180; tidy pair 0.01187-0.01195), only quoted in the notes
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def bar(a, b, w):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    return ink(poly([(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)]))
def build(p):
    ri, rt, w = p["ri"], p["rt"], p["w"]; rv = rt / math.sqrt(3); rots = [60 * k for k in range(6)]
    fr = lambda v: (lambda q: str(q) if abs(float(q) - v) < 5e-4 else f"{v:.3f}")(Fraction(v).limit_denominator(18))
    tips = [P(rt, -90 + 60 * k) for k in range(6)]; inn = [P(rv, -60 + 60 * k) for k in range(6)]
    R6 = lambda items: [rot_item(it, a) for a in rots for it in items]           # unit first, each copy turned +60 deg
    tick = lambda r, h=0.035: line([-h, -r], [h, -r])
    steps = [
     step("grid", "Outer circle and axis", "R = 1, its centre marked, and a vertical through the centre.", [circle([0, 0], 1), line([0, -1], [0, 1]), dot([0, 0])]),
     step("grid", "Step the radius in six", "Find the compass opening that walks from the centre to the top of the circle in exactly six steps: 1/6 R. Mark the fifth step.",
          [tick(k / 6) for k in range(1, 6)] + [dot([0, -5 / 6])]),
     step("grid", "Ring edge", f"Step the last sixth in three and take the first mark: the inner edge of the ring is drawn as {fr(ri)} R (the free fit gives {p['ri_fit']:.3f}; the scan cannot tell the two apart).",
          [tick(5 / 6 + k / 18, 0.02) for k in (1, 2)] + [dot([0, -ri]), circle([0, 0], ri)]),
     step("grid", "Tip circle", f"Through the fifth mark: the star's tips are drawn on {fr(rt)} R (the free fit gives {p['rt_fit']:.3f}; the scan cannot tell the two apart).", [circle([0, 0], rt)]),
     step("grid", "Step around", "Keep the compass at the tip-circle radius, stand it on the top mark and cut the tip circle; move to the new mark and repeat. Six steps close the round: the six tips.",
          [x for k in range(5) for x in (arc(tips[k], rt, -90 + 60 * k + 120 - 8, -90 + 60 * k + 120 + 8), dot(tips[k + 1]))] + [arc(tips[5], rt, 330 - 8, 330 + 8)]),
     step("grid", "Two triangles", "Join every second tip: two triangles make the six-point star. One side, turned six times.", R6([line(tips[0], tips[2])])),
     step("grid", "Six diameters", f"The triangles cross at six inner corners ({rv:.3f} R out, half-way between the tips). Rule a line from tip to opposite tip and from corner to opposite corner.",
          R6([dot(inn[0])]) + [line(tips[k], tips[k + 3]) for k in range(3)] + [line(inn[k], inn[k + 3]) for k in range(3)]),
     step("shape", "Ring", f"Solid between the outer circle and the ring edge ({fr(ri)} R).", [ink(circle([0, 0], 1)), paper(circle([0, 0], ri))]),
     step("shape", "Star outline", f"Measured from the scan: pen width {w:.2f} R, less than one scan pixel, for all twenty-four lines. Two edges, turned six times.", R6([bar(tips[0], inn[0], w), bar(inn[0], tips[1], w)])),
     step("shape", "Leaf veins", "Centre to each tip, centre to each inner corner: six diamonds, each split along its length. Two veins, turned six times.", R6([bar([0, 0], tips[0], w), bar([0, 0], inn[0], w)])),
    ]
    for i, u in ((5, 1), (8, 2), (9, 2)): steps[i]["unit"] = u; steps[i]["repeat"] = {"n": 6}
    return meta(9, "Hemp-leaf star in a ring (asanoha)", [738, 244, 836, 341], "ring + star", 6, dict(p, ri=round(ri, 5), rt=round(rt, 5), inner_corner=round(rv, 4)), steps)
finish(build(PARAMS), __file__, "shapes/p021/p021-09.json")
