"""Book p.26, mark 13 (right column, Wilhelm Deffke, 1920s): a stepped cross of bars, split in four by white hairlines.
pages/p013.jpeg crop 434,230,518,312 (prep window 301, INK=0.5, ASPECT 1.0334,171.04 borrowed from the ring of p026-14). ~72 px mark: 1 px = 0.028 R.
Kind: geometric / parametric. ONE measured number (w, the white line); the bar weight t follows from 3 t + 1.5 w = 1 (R = half the side of the frame).
Read first with builderB_common.snap_trace (rulings at 0.02/0.05, 0.31, 0.36, 0.65, 0.95 of the scan): bar, gap, bar, bar -> named before the fit:
all bars one weight t, all white lines one weight w. The right-hand side of the scan is soft (gutter), so the slot ends are not resolved; drawn at the bar edge."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builderB_common import *
PARAMS = dict(w=0.053)
FREE = ["w"]; STEP = {"w": 0.01}
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def build(p):
    w = p["w"]; t = (1 - 1.5 * w) / 3; e1 = w / 2; e2 = e1 + t; e3 = e2 + w; e4 = e3 + t
    q = ink(poly([(-e1, -e1), (-e1, -1), (-e2, -1), (-e2, -e4), (-e4, -e4), (-e4, -e3), (-e2, -e3), (-e2, -e2), (-1, -e2), (-1, -e1)]))
    mir = json.loads(json.dumps(q)); mir["pts"] = [[-x, y] for x, y in q["pts"]]
    quads = [q, mir, rot_item(q, 180), rot_item(mir, 180)]
    V = lambda x: line([x, -1], [x, 1]); H = lambda y: line([-1, y], [1, y]); E = [e1, e2, e3, e4]
    steps = [
     step("grid", "Square and axes", "A square of side 2 R with its centre marked, and the two axes through the centre.",
          [line([-1, -1], [1, -1]), line([1, -1], [1, 1]), line([1, 1], [-1, 1]), line([-1, 1], [-1, -1]), V(0), H(0), dot([0, 0])]),
     step("grid", "Step-offs on the axis", f"From the centre: half a white line, a bar, a white line, a bar, a bar. White line w is measured from the scan: {w:.3f} R; "
          f"the bar t = (1 - 1.5 w) / 3 = {t:.3f} R follows, because the three bars and one and a half white lines fill the half-side. Marks at {fmt(E)} R, both ways on both axes.",
          [line([s * e, -0.03], [s * e, 0.03]) for e in E for s in (-1, 1)] + [line([-0.03, s * e], [0.03, s * e]) for e in E for s in (-1, 1)]),
     step("grid", "Rulings", "Verticals and horizontals through every mark: the whole drawing lies on this lattice.", [V(s * e) for e in E for s in (-1, 1)] + [H(s * e) for e in E for s in (-1, 1)]),
     dict(step("shape", "One quarter", "The upright bar beside the axis runs to the frame; a short arm (to the fourth ruling) and, below a white slot, a long arm (to the frame) branch off it. "
          "Mirrored across the vertical axis, then the pair turned half round. The slot's inner end is drawn at the bar edge; the scan cannot resolve it.", quads), unit=1, repeat={"n": 2, "mirror": 90}),
    ]
    return meta("p026-13", 26, "pages/p013.jpeg", [434, 230, 518, 312], 13, "Stepped cross of split bars (Deffke)", CAP26, "bar lattice", 2, dict(w=round(w, 4), t=round(t, 4)), steps)
CAP26 = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
finish(build(PARAMS), __file__, "shapes/p026/p026-13.json")
