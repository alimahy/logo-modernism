"""Book p.31 (pages/p015.jpeg), caption 14 - FHK Henrion's sign system for Metra, 1960s: 13 figures of red and black dots.
ONE generator for the whole family (builderC, 2026-12-06).  usage: python tools/builders/p031_hexdots.py   -> shapes/p031/p031-01..13.json
Scheme (found by fitting a lattice to the detected dot centres, 43 dots per small figure, 88 in the big one, no dot off the lattice):
  - a regular hexagon; its sides and its six spokes are divided in four; every division point carries a dot (24 + 18 + 1 = 43)
  - figures 02, 06, 10 (left column) stand on a side (flat top), the others on a corner
  - colour is given PER PART: each side (3 dots), each spoke (3 dots) and each corner is all red or all black; the centre is always black
  - figure 01 = the same figure plus three more hexagons of the same size centred on alternate corners (each passes through the centre)
Lattice coords (i, j): point = pitch * (i*b1 + j*b2), b1 at TH degrees, b2 at TH+60 (y down, clockwise). Turning +60 deg: (i, j) -> (-j, i+j).
Measured numbers: RD (dot radius, in pitches) only. Everything else is the lattice. Colours are data read from the scan."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Design system developed by FHK Henrion in the 1960s for management consultancy Metra and its international subsidiaries"
RED = "#e5341f"
RD = float(os.environ.get("RD", 0.30))     # dot radius in pitches. measured from the scan: ink-mass estimate 0.30-0.32, edge reading on the 6x zoom about 0.26. Dots are ~5 px wide in the photo.
SCAN = {"1": [[631, 66, 750, 182], 7.56, 0.75, 1.76], "2": [[538, 199, 614, 264], 7.81, 0.68, 1.95], "3": [[623, 195, 690, 269], 7.75, 0.74, 1.88], "4": [[697, 195, 763, 269], 7.75, 0.77, 1.45], "5": [[770, 195, 838, 268], 7.75, 0.69, 1.67], "6": [[539, 286, 616, 354], 8.07, 0.51, 2.1], "7": [[626, 283, 692, 359], 7.87, 0.77, 1.63], "8": [[700, 283, 767, 359], 7.84, 0.78, 1.35], "9": [[774, 283, 842, 358], 7.91, 0.71, 1.47], "10": [[540, 378, 617, 446], 8.09, 0.71, 1.87], "11": [[628, 373, 695, 450], 8.02, 0.7, 1.74], "12": [[702, 373, 770, 449], 7.97, 0.86, 1.64], "13": [[777, 372, 846, 449], 8.0, 0.72, 1.81]}   # per figure: crop box on the page, fitted pitch (px), mean / max distance of the detected dots from the fitted lattice (px). From tools/builderC_hexdots_scan.py
DIRS = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]          # the six lattice directions, clockwise on screen from b1
rot = lambda p, k=1: p if k == 0 else rot((-p[1], p[0] + p[1]), k - 1)
# small figures: V = six corners, S = six spokes, E = six sides (side q runs from corner q to corner q+1); r red, k black. Read from the scan.
SMALL = {
 2: ("flat", "rkkrkk", "rrkrkr", "rkrrkr"), 3: ("point", "krkkrk", "rrrkrk", "rrkrrk"), 4: ("point", "rkrrkk", "rkrrkk", "rrrrkr"),
 5: ("point", "kkkkkk", "krrkrr", "kkrkkr"), 6: ("flat", "rkkkkk", "rrrkrr", "rkkkkr"), 7: ("point", "kkrrkk", "kkrrkk", "rrrrrk"),
 8: ("point", "kkrrkk", "kkrrkr", "rrrrkk"), 9: ("point", "rrrrrr", "kkkkkk", "rrrrrr"), 10: ("flat", "kkkkkk", "krrkrr", "kkrkkr"),
 11: ("point", "kkkkkk", "krrrrk", "kkkkkr"), 12: ("point", "kkrrkk", "rkrrkr", "krrrkk"), 13: ("point", "kkkkkk", "krkrrr", "kkkkkr")}
# figure 01: rows j = -8..8, columns i = -8..8 (R red, K black), exactly as detected
BIG = """........RRRRR....
.......R....R....
......R.....R....
.....R......R....
....R...RRRRKRRRR
....R..RR..KK...R
....R.R.R.K.K...R
....RR..RK..K...R
....KKKKKRRRK...R
...RK..RR..R...R.
..R.K.R.R.R...R..
.R..KR..RR...R...
R...KRRRRRRRR....
R......R.........
R.....R..........
R....R...........
RRRRR............""".split()
def mask(n):
    if n == 1: return {(i - 8, j - 8): ch == "R" for j, row in enumerate(BIG) for i, ch in enumerate(row) if ch != "."}
    _, V, S, E = SMALL[n]; m = {(0, 0): False}
    for q in range(6):
        a, b = DIRS[q]; e = DIRS[(q + 2) % 6]; m[(4 * a, 4 * b)] = V[q] == "r"
        for t in (1, 2, 3): m[(t * a, t * b)] = S[q] == "r"; m[(4 * a + t * e[0], 4 * b + t * e[1])] = E[q] == "r"
    return m
def build(n):
    flat = n != 1 and SMALL[n][0] == "flat"; TH = 0 if flat else 30; N = 8 if n == 1 else 4; u = 1.0 / N; rd = RD * u
    b1, b2 = P(1, TH), P(1, TH + 60); pos = lambda p: [round(u * (p[0] * b1[0] + p[1] * b2[0]), 5), round(u * (p[0] * b1[1] + p[1] * b2[1]), 5)]
    m = mask(n); ang = lambda p: (math.degrees(math.atan2(pos(p)[1], pos(p)[0])) - TH + 0.01) % 360
    sym = next(k for k in (6, 3, 2, 1) if all(m.get(rot(p, 6 // k)) == c for p, c in m.items()))      # rotational order of the COLOURED figure
    def spread(pts, k):      # unit = the points in the first 360/k sector (starting on the b1 spoke), then its turned copies
        unit = sorted([p for p in pts if ang(p) < 360 / k - 1e-3], key=lambda p: (max(abs(p[0]), abs(p[1]), abs(p[0] + p[1])), ang(p)))
        return len(unit), [rot(p, (6 // k) * t) for t in range(k) for p in unit]
    hexa = lambda c, s: [line(pos((c[0] + s * DIRS[q][0], c[1] + s * DIRS[q][1])), pos((c[0] + s * DIRS[(q + 1) % 6][0], c[1] + s * DIRS[(q + 1) % 6][1]))) for q in range(6)]
    R4 = 4 * u; th = [TH + 60 * k for k in range(6)]; ax = ([0, -1], [0, 1]) if not flat else ([-1, 0], [1, 0])
    steps = [step("grid", "Guide circle and axis", "One circle, R = 1, with " + ("a horizontal" if flat else "a vertical") + " through the centre." + (" The figure stands on a side: its corners lie left and right." if flat else ""), [circle([0, 0], 1), line(*ax), dot([0, 0])])]
    if n == 1:
        steps.append(step("grid", "Half circle", "Halve the radius: a circle of 1/2 R. The middle hexagon is drawn in it.", [circle([0, 0], R4), dot(pos((0, -4)))]))
    steps.append(step("grid", "Step around", "With the compass at the radius of the circle, step round it from the axis: it closes after six steps. These are the six corners.",
                      [arc(P(R4, t), R4, t + 120 - 9, t + 120 + 9) for t in th] + [dot(P(R4, t)) for t in th]))
    s = step("grid", "Hexagon side", "Join neighbouring corners: one side, six times.", hexa((0, 0), 4)); s["unit"] = 1; s["repeat"] = {"n": 6}; steps.append(s)
    s = step("grid", "Spoke", "Join the centre to a corner: one spoke, six times. Each spoke is as long as a side.", [line([0, 0], pos((4 * a, 4 * b))) for a, b in DIRS]); s["unit"] = 1; s["repeat"] = {"n": 6}; steps.append(s)
    if n == 1:
        cs = [(4, 0), (-4, 4), (0, -4)]
        s = step("grid", "Hexagon on a corner", "The same circle and hexagon again, centred on every second corner. Each passes through the centre; two of its sides lie on spokes of the middle one.",
                 [it for c in cs for it in [circle(pos(c), R4), dot(pos(c))] + hexa(c, 4)]); s["unit"] = 8; s["repeat"] = {"n": 3}; steps.append(s)
    else:
        lat = lambda k: [line(pos(rot((max(-4, -4 - j), j), k)), pos(rot((min(4, 4 - j), j), k))) for j in (-3, -2, -1, 1, 2, 3)]
        s = step("grid", "Divide in four: the lattice", "Divide a side in four and draw parallels to the opposite pair of sides through the marks; the same in the other two directions. The lines cross in a lattice of equal triangles, pitch 1/4 R.",
                 lat(0) + lat(2) + lat(4)); s["unit"] = 6; s["repeat"] = {"n": 3}; steps.append(s)
    pts = [p for p in m if p != (0, 0)]; k6 = 3 if n == 1 else 6; ku, allp = spread(pts, k6)
    steps.append(step("grid", "Dot size", f"Every dot is a small circle of radius {rd:.4f} R = {RD:.2f} of the pitch (measured from the scan; the one measured number). First the centre.", [circle([0, 0], rd)]))
    s = step("grid", "Dot places", ("On the hexagons the dots sit on every quarter of a side (pitch 1/8 R)." if n == 1 else "The dots sit where the lattice meets the sides and the spokes: corner, three on the spoke, three on the side.") + f" {len(allp) + 1} places with the centre.",
             [it for p in allp for it in (circle(pos(p), rd), dot(pos(p)))]); s["unit"] = 2 * ku; s["repeat"] = {"n": k6}; steps.append(s)
    steps.append(step("shape", "Centre dot", "The centre dot is black in all thirteen figures.", [ink(circle([0, 0], rd))]))
    for red, label in ((False, "Black dots"), (True, "Red dots")):
        sel = [p for p in pts if m[p] == red]
        if not sel: continue
        k, order = spread(sel, sym)
        note = (f"RED (#e5341f in style.colors): {len(sel)} dots. " if red else f"Black: {len(sel)} dots besides the centre. ") + "Whole sides, spokes and corners take one colour; which ones is read from the scan." + (f" The colouring repeats {sym} times round the centre." if sym > 1 else "")
        s = step("shape", label, note, [ink(circle(pos(p), rd)) for p in order])
        if sym > 1: s["unit"] = k; s["repeat"] = {"n": sym}
        steps.append(s)
    crop, pp, rmean, rmax = SCAN[str(n)]
    spec = {"id": f"p031-{n:02d}", "page": 31, "pdf_image": "pages/p015.jpeg", "crop": crop, "index": n,
            "name": "Metra sign, three interlocking hexagons of dots" if n == 1 else f"Metra dot hexagon, variant {n - 1}" + (" (on a side)" if flat else ""),
            "caption": CAP, "family": "hexdots", "symmetry": sym, "style": {"stroke": 0.008, "fill": True, "colors": {"Red dots": RED}}, "status": "pending",
            "params": dict(pitch=f"1/{N}", dot_radius_pitch=RD, dot_radius=round(rd, 4), orientation="flat top" if flat else "corner up", dots=len(m), red=sum(m.values()), black=len(m) - sum(m.values()),
                           generator="tools/builders/p031_hexdots.py", lattice_fit_px=dict(pitch=pp, residual_mean=rmean, residual_max=rmax)),
            "steps": steps}
    return spec
if __name__ == "__main__" and not os.environ.get("NOSAVE"):
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    for n in ([int(a) for a in sys.argv[1:]] or range(1, 14)):
        out = os.path.join(root, f"shapes/p031/p031-{n:02d}.json"); spec = build(n)
        if os.path.exists(out) and "fit" in (old := json.load(open(out, encoding="utf-8"))): spec["fit"] = old["fit"]     # verifier result survives a rebuild; re-run verify_fill if RD changes
        save(spec, out)
