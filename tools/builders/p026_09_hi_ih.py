"""Book p.26, mark 9 (middle column, Johannes Molzahn, 1920s): slab letters H I over I H.
pages/p013.jpeg crop 331,368,409,446 (prep window 301, INK=0.5, ASPECT 1.0334,171.04 from p026-14). ~62 px mark: 1 px = 0.023 of the half-side.
Kind: parametric rectilinear, NO free number: an 11 x 11 module lattice (letter 5 x 5, gap 1, every stroke 1). Named after reading the snap_trace
rulings (0.055/0.063, 0.177/0.195, 0.314, 0.439, 0.572/0.589, 0.695/0.713 of the scan = 0.5, 1.5, 2.5, 3.5, 4.5, 5.5 modules of 0.126-0.130).
The scan is 2.6 % taller than wide (borrowed ASPECT does not remove it): reported, not bent. R = half the side of the square."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builderB_common import *
PARAMS = dict(n=11); FREE = []
def build(p):
    s = 2 / p["n"]; g = [k * s - 1 for k in range(p["n"] + 1)]                       # lattice lines
    X = lambda k: round(g[k], 5)
    H_ = ink(poly([(X(0), X(0)), (X(1), X(0)), (X(1), X(2)), (X(4), X(2)), (X(4), X(0)), (X(5), X(0)), (X(5), X(5)), (X(4), X(5)), (X(4), X(3)), (X(1), X(3)), (X(1), X(5)), (X(0), X(5))]))
    I_ = ink(poly([(X(6), X(0)), (X(11), X(0)), (X(11), X(1)), (X(9), X(1)), (X(9), X(4)), (X(11), X(4)), (X(11), X(5)), (X(6), X(5)), (X(6), X(4)), (X(8), X(4)), (X(8), X(1)), (X(6), X(1))]))
    V = lambda x: line([x, -1], [x, 1]); Hh = lambda y: line([-1, y], [1, y])
    steps = [
     step("grid", "Square and axes", "A square of side 2 R with its centre marked and both axes.", [line([-1, -1], [1, -1]), line([1, -1], [1, 1]), line([1, 1], [-1, 1]), line([-1, 1], [-1, -1]), V(0), Hh(0), dot([0, 0])]),
     step("grid", "Eleven modules", f"Each side is divided into 11 equal parts (module = {s:.3f} R) and the lattice is ruled. Drawn as 11; the scan reads strokes of 0.126-0.130 of its half-width, 2/11 would be 0.126 there.",
          [V(X(k)) for k in range(1, 11)] + [Hh(X(k)) for k in range(1, 11)]),
     dict(step("shape", "H and I", "Each letter fills 5 x 5 modules, every stroke is one module, one module stays white between the letters. H: two stems and a bar on the third row. "
          "I: two slabs and a stem on the third column. The pair is turned half round about the centre for the lower row (I H).", [H_, I_, rot_item(H_, 180), rot_item(I_, 180)]), unit=2, repeat={"n": 2}),
    ]
    return meta("p026-09", 26, "pages/p013.jpeg", [331, 368, 409, 446], 9, "H I / I H slab letters (Molzahn)", CAP26, "module lattice", 2, dict(modules=11, module=round(s, 4)), steps)
CAP26 = "Designs from the 1920s by German logo pioneers Karl Schulpig (left), Johannes Molzahn (center) and Wilhelm Deffke (right)"
finish(build(PARAMS), __file__, "shapes/p026/p026-09.json")
