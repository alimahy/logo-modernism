"""Book p.21, mark 1 - sixteen-petal chrysanthemum mon (kiku).
v3 (after user review): NO outer ring. A petal = two spokes + a broad top arc (radius RT, apex on R=1) joined by
small shoulder fillets (radius RHO). A second identical row, turned half a step, shows only its top arc between
the shoulders of the front row - those are the little triangles in the scan.
Each petal is ONE continuous path so no joint can be left open."""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
E = lambda k, v: float(os.environ.get(k, v))
n = 16; a = 180 / n; ar = math.radians(a)
rc, RT, RHO, EXT = E("RC", 0.14), E("RT", 0.25), E("RHO", 0.08), E("EXT", 1.0)   # confirmed values
# --- one petal in its own frame (axis = +x) ---
ct = 1 - RT                                   # top-arc centre on the axis
# fillet centre (x,y): RHO from the spoke (x sin a - y cos a = RHO) and inside-tangent to the top arc
A_ = 1 + math.tan(ar) ** 2; k0 = -RHO / math.cos(ar)
B_ = -2 * ct + 2 * math.tan(ar) * k0; C_ = ct * ct + k0 * k0 - (RT - RHO) ** 2
fx = (-B_ + math.sqrt(B_ * B_ - 4 * A_ * C_)) / (2 * A_); fy = fx * math.tan(ar) + k0
phi = math.degrees(math.atan2(fy, fx - ct))   # half-angle of the top arc seen from its centre
foot = math.hypot(fx, fy) ** 2 - RHO ** 2; foot = math.sqrt(foot)   # distance along the spoke where the fillet starts
rot = lambda x, y, t: [round(x * math.cos(math.radians(t)) - y * math.sin(math.radians(t)), 5), round(x * math.sin(math.radians(t)) + y * math.cos(math.radians(t)), 5)]
th = [-90 + k * 360 / n for k in range(n)]
def petal(t):
    return {"t": "path", "segs": [
        line(P(rc, t - a), P(foot, t - a)),
        arc(rot(fx, -fy, t), RHO, t - a - 90, t - phi),
        arc(P(ct, t), RT, t - phi, t + phi),
        arc(rot(fx, fy, t), RHO, t + phi, t + a + 90),
        line(P(foot, t + a), P(rc, t + a))]}
def cc(c0, r0, c1, r1):
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]; D = math.hypot(dx, dy)
    x = (D * D + r0 * r0 - r1 * r1) / (2 * D); h2 = r0 * r0 - x * x
    if h2 < 0: return []
    h = math.sqrt(h2); m = (c0[0] + x * dx / D, c0[1] + x * dy / D)
    return [(m[0] - h * dy / D, m[1] + h * dx / D), (m[0] + h * dy / D, m[1] - h * dx / D)]
ang = lambda p, c: math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))
def wrap(x): return (x + 180) % 360 - 180
def back_arc(pb):
    """visible part of the back petal at axis angle pb: its top arc, clipped by the two neighbouring front petals"""
    Cb = P(EXT - RT, pb); ends = []
    for side in (-1, 1):
        t = pb + side * a; Ct = P(ct, t); hit = None
        cands = [p for p in cc(Cb, RT, Ct, RT) if abs(wrap(ang(p, Ct) - t)) <= phi + 1e-6]     # meets the front top arc?
        if not cands: cands = cc(Cb, RT, rot(fx, -side * fy, t), RHO)                            # else the front shoulder
        hit = max(cands, key=lambda p: math.hypot(*p))
        ends.append(ang(hit, Cb))
    a0, a1 = ends
    while a1 < a0: a1 += 360
    return arc(Cb, RT, a0, a1)
steps = [
 step("grid", "Guide circle", "One circle, R = 1. It is a guide only - the mark has no outer ring.", [circle([0, 0], 1)]),
 step("grid", "Sixteen divisions", "360° / 16 = 22.5°. Sixteen spokes split the circle into equal wedges.", [line([0, 0], P(1, t + a)) for t in th]),
 step("grid", "Top arcs", f"Each petal top is an arc of radius {RT:.2f} R whose crown touches the guide - a little rounder than the guide, which gives the edge its scallop.",
      [circle(P(ct, t), RT) for t in th[:1]] + [arc(P(ct, t), RT, t - 2 * a, t + 2 * a) for t in th[1:]]),
 step("grid", "Shoulder circles", f"Radius {RHO:.3f} R, tangent to a spoke and to the top arc: two per petal.",
      [circle(rot(fx, s * fy, t), RHO) for t in th for s in (-1, 1)]),
 step("grid", "Back row", "The same top arcs turned half a step (11.25°) - the petals behind.", [arc(P(EXT - RT, t + a), RT, t + a - 2 * a, t + a + 2 * a) for t in th]),
 step("grid", "Centre disc", f"Radius {rc:.2f} R.", [circle([0, 0], rc)]),
 step("shape", "Centre", "", [circle([0, 0], rc)]),
 step("shape", "Sixteen petals", "Spoke, shoulder, top arc, shoulder, spoke - one unbroken line per petal.", [petal(t) for t in th]),
 step("shape", "Back petals", "Only what shows between two front shoulders, ending exactly on them.", [back_arc(t + a) for t in th]),
]
# one unit, sixteen turns: the viewer draws the unit once and spins the copies into place
for lab, u in (("Sixteen divisions", 1), ("Shoulder circles", 2), ("Back row", 1), ("Sixteen petals", 1), ("Back petals", 1)):
    st = next(x for x in steps if x["label"] == lab); st["unit"] = u; st["repeat"] = {"n": n}
spec = {"id": "p021-01", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": [535, 60, 640, 160], "index": 1,
        "name": "Chrysanthemum mon (kiku)", "caption": "Example of Japanese mon — family crests dating back to the 12th century",
        "family": "radial", "symmetry": n, "style": {"stroke": E("SW", 0.018), "fill": False}, "status": "confirmed",
        "params": {"n": n, "rc": rc, "top_radius": RT, "shoulder_radius": RHO, "back_reach": EXT}, "steps": steps}
save(spec, os.environ.get("OUT") or os.path.join(os.path.dirname(__file__), "..", "..", "shapes", "p021", "p021-01.json"))
