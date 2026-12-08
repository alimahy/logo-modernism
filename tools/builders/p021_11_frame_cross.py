"""Book p.21, mark 11 - ring holding a four-bar frame, a cross, and a small ring broken by the cross.
Fixer 2026-12-06: rebuilt on ONE module u (half the line weight) and ONE channel g; eight fitted numbers became two.
  cross half-width 1u - small ring 3u..5u - bar half-length 5u - big ring 2u thick (inner edge 1 - 2u) - bars 2u thick
  bars start one channel beyond the small ring: 5u + g .. 7u + g   (free fit of that offset gave 0.0268 against g 0.0272 -> tied)
Named before fitting (review): u = 0.09. Tested: u = 1/11 with g = u/3 (loss 0.0102 against 0.0055: no), u = 1/11 with g free (0.0074: no),
u = 0.09 with g = u/3 = 0.03 (0.0071: no). u and g are the two measured openings.
(the losses above are the earlier fixer's.) Second fixer 2026-12-06, own runs: fit.py u 0.0890 g 0.0272 loss 0.00551; interval.py NOISE 0.000772: u strict [0.0886, 0.0893],
g [0.022, 0.034] (g = u/3: verifier worse) -> both 'measured'. Ring edge 1 - 2u = 0.822; 5/6 would need u = 1/12: loss 0.034, IoU 0.80 (coach E9 on the old model: 5/6 outside).
The reviewer's eight-number test set (IoU 0.9516 / edge 0.300) is exactly u = 0.09 with TWO different gaps (bars 0.02, channel 0.03) = three measured numbers; loss 0.00603
against 0.00557 here (+0.6 of the floor). Not adopted: one gap is the tidier drawing and the loss prefers it; the verifier prefers the other by 0.007 IoU / 0.04 edge."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Example of Japanese mon — family crests dating back to the 12th century"
def meta(i, name, crop, fam, sym, p, steps, fill=True, sw=0.008):
    return {"id": f"p021-{i:02d}", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": crop, "index": i, "name": name, "caption": CAP, "family": fam,
            "symmetry": sym, "style": {"stroke": sw, "fill": fill}, "status": "confirmed", "params": p, "steps": steps}

PARAMS = dict(u=0.089, g=0.027); FREE = ["u", "g"]; STEP = dict(u=0.004, g=0.008)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def dims(p):
    u, g = p["u"], p["g"]
    return dict(ri=1 - 2 * u, cw=u, q1=3 * u, q2=5 * u, L=5 * u, b1=5 * u + g, b2=7 * u + g)
def build(p):
    u, g = p["u"], p["g"]; D = dims(p); ri, cw, q1, q2, L, b1, b2 = (D[k] for k in ("ri", "cw", "q1", "q2", "L", "b1", "b2")); rots = [0, 90, 180, 270]
    rect = lambda x0, y0, x1, y1: ink(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))
    top = rect(-L, -b2, L, -b1); arm = rect(-cw, -b1, cw, 0)
    e = cw + g; yo, yi = -math.sqrt(max(1e-6, q2 * q2 - e * e)), -math.sqrt(max(1e-6, q1 * q1 - e * e))     # quadrant piece of the small ring (upper right)
    piece = ink({"t": "path", "closed": True, "segs": [line([e, round(yi, 5)], [e, round(yo, 5)]), seg([0, 0], q2, (e, yo), (-yo, -e)), line([round(-yo, 5), -e], [round(-yi, 5), -e]), seg([0, 0], q1, (-yi, -e), (e, yi), True)]})
    R4 = lambda items: [rot_item(it, a) for a in rots for it in items]           # unit first, each copy turned +90 deg
    tick = lambda y, h=0.03: line([-h, -y], [h, -y]); yr = math.sqrt(ri * ri - u * u)
    steps = [
     step("grid", "Outer circle and axes", "R = 1, its centre marked, with a vertical and a horizontal through the centre.", [circle([0, 0], 1), line([0, -1], [0, 1]), line([-1, 0], [1, 0]), dot([0, 0])]),
     step("grid", "The module", f"Measured from the scan: one module u = {u:.3f} R, half the weight of every line (1/11 R tested, worse). Step it up the axis from the centre seven times, and twice down from the top of the circle.",
          [tick(j * u) for j in range(1, 8)] + [tick(1 - j * u) for j in (1, 2)] + [dot([0, -j * u]) for j in (1, 3, 5)] + [dot([0, -ri])]),
     step("grid", "Ring", f"Through the second mark from the top: the ring is two modules thick, so its inner edge falls at {ri:.3f} R (5/6 R tested: clearly worse).", [circle([0, 0], ri)]),
     step("grid", "Cross", f"Parallels one module either side of each axis: the cross is two modules ({2 * cw:.3f} R) wide.",
          [line([sx * cw, -yr], [sx * cw, yr]) for sx in (-1, 1)] + [line([-yr, sy * cw], [yr, sy * cw]) for sy in (-1, 1)]),
     step("grid", "Channel", f"Measured from the scan: a clear channel {g:.3f} R wide beside the cross (a third of the module tested, worse). Rule a second parallel that far outside each cross line.",
          [line([sx * e, -7 * u], [sx * e, 7 * u]) for sx in (-1, 1)] + [line([-7 * u, sy * e], [7 * u, sy * e]) for sy in (-1, 1)]),
     step("grid", "Small ring", f"Circles through the third and fifth marks: {q1:.3f} and {q2:.3f} R. The channel lines cut them into four pieces.", [circle([0, 0], q1), circle([0, 0], q2)]),
     step("grid", "Frame", f"A square one channel outside the small ring (half-side {b1:.3f} R) and a second one two modules further out ({b2:.3f} R): the four bars lie between them.",
          R4([line([-b1, -b1], [b1, -b1]), line([-b2, -b2], [b2, -b2])])),
     step("grid", "Bar ends", f"Each bar is as long as the small ring is wide: it stops on the verticals that touch the fifth-mark circle, {L:.3f} R either side of the axis. The corners stay open.",
          R4([line([-L, -b2], [-L, -b1]), line([L, -b2], [L, -b1])])),
     step("shape", "Ring", "Solid between the outer circle and the ring edge.", [ink(circle([0, 0], 1)), paper(circle([0, 0], ri))]),
     step("shape", "Four bars", "One bar between the two squares and the bar-end lines, turned four times.", R4([top])),
     step("shape", "Cross", "One arm from the centre out to its bar, between the cross lines, turned four times.", R4([arm])),
     step("shape", "Broken ring", "Four quarter pieces of the small ring, each ending on the channel lines.", R4([piece])),
    ]
    for i, k in ((6, 2), (7, 2), (9, 1), (10, 1), (11, 1)): steps[i]["unit"] = k; steps[i]["repeat"] = {"n": 4}
    return meta(11, "Frame and cross in a ring", [644, 341, 742, 439], "ring + bars", 4, dict(p, **{k: round(v, 4) for k, v in D.items()}), steps)
finish(build(PARAMS), __file__, "shapes/p021/p021-11.json")
