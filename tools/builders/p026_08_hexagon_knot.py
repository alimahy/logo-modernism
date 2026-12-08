"""Book p.26, mark 8 (middle column, Johannes Molzahn, 1920s): two hexagon rings hung on either side of a slanting bar.
pages/p013.jpeg crop 332,262,408,342 (prep window 301, INK=0.5, ASPECT 1.0334,171.04 from p026-14). ~70 px mark: 1 px = 0.028 R.
Kind: geometric. Structure read from builderB_common.snap_trace (rulings in three directions 60 deg apart; the hexagon's outer side falls on the
bar's centre line: offsets 0.004 against bar edges +-0.104). Named before the fit: regular hexagons, ring weight = bar weight t.
Measured numbers: h (hexagon apothem), t (weight), d (slide of each hexagon along the bar), L (bar half-length, ends cut vertical)."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builderB_common import *
PARAMS = dict(h=0.4535, t=0.21, d=0.1717, L=0.7835)
FREE = ["h", "t", "d", "L"]; STEP = dict(h=0.02, t=0.02, d=0.03, L=0.03)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def build(p):
    h, t, d, L = p["h"], p["t"], p["d"], p["L"]; u = (math.cos(math.radians(30)), math.sin(math.radians(30))); n = (0.5, -math.sqrt(3) / 2)
    C = (d * u[0] + h * n[0], d * u[1] + h * n[1]); hexa = lambda a: [(C[0] + a / math.cos(math.radians(30)) * math.cos(math.radians(k * 60 + 30)), C[1] + a / math.cos(math.radians(30)) * math.sin(math.radians(k * 60 + 30))) for k in range(6)]
    ring = [ink(poly(hexa(h))), paper(poly(hexa(h - t)))]
    yb = lambda x, s: x * math.tan(math.radians(30)) + s * t / 2 / math.cos(math.radians(30))
    bar = ink(poly([(-L, yb(-L, -1)), (L, yb(L, -1)), (L, yb(L, 1)), (-L, yb(-L, 1))]))
    ax = line(P(1.1, 210), P(1.1, 30)); R6 = h / math.cos(math.radians(30)); Cm = [round(-C[0], 5), round(-C[1], 5)]; Cr = [round(C[0], 5), round(C[1], 5)]
    foot = [round(d * u[0], 5), round(d * u[1], 5)]
    steps = [
     step("grid", "Circle and axes", "Guide circle R = 1 with its centre marked, the vertical axis and the horizontal.", [circle([0, 0], 1), line([0, -1], [0, 1]), line([-1, 0], [1, 0]), dot([0, 0])]),
     step("grid", "Bar axis", "The radius stepped round the circle from the right end of the horizontal gives the sixths; halving the first sixth gives the 30 degree slope. The bar's centre line runs through the centre on that slope.",
          [ax, line(P(0.97, 60), P(1.03, 60)), line(P(0.97, 30), P(1.03, 30)), line(P(0.97, 210), P(1.03, 210))]),
     dict(step("grid", "Hexagon centre", f"Slide along the bar axis from the centre, measured from the scan: {d:.3f} R; from there a perpendicular of the hexagon's apothem, measured from the scan: {h:.3f} R, gives the centre. "
          f"The circle through the corners has radius {R6:.3f} R; its radius stepped round it six times, starting on the vertical through the centre, gives the corners.",
          [line([0, 0], foot), line(foot, Cr), dot(Cr), circle(Cr, R6), line([Cr[0], round(Cr[1] - R6, 5)], [Cr[0], round(Cr[1] + R6, 5)]),
           rot_item(line([0, 0], foot), 180), rot_item(line(foot, Cr), 180), dot(Cm), circle(Cm, R6), line([Cm[0], round(Cm[1] - R6, 5)], [Cm[0], round(Cm[1] + R6, 5)])]), unit=5, repeat={"n": 2}),
     dict(step("shape", "Hexagon ring", f"The hexagon with one side on the bar axis, and a second hexagon inside it, set in by the weight, measured from the scan: {t:.3f} R. The ring is turned half round the centre for the second one.",
          ring + [rot_item(i, 180) for i in ring]), unit=2, repeat={"n": 2}),
     step("shape", "Bar", f"The bar has the same weight ({t:.3f} R, tied to the rings), centred on its axis, so it covers the outer half of each ring's side. Its ends are cut vertically, measured from the scan: {L:.3f} R left and right of the centre.", [bar]),
    ]
    return meta("p026-08", 26, "pages/p013.jpeg", [332, 262, 408, 342], 8, "Two hexagon rings on a bar (Molzahn)", CAP26, "hexagons + bar", 2, {k: round(v, 4) for k, v in p.items()}, steps)
CAP26 = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
finish(build(PARAMS), __file__, "shapes/p026/p026-08.json")
