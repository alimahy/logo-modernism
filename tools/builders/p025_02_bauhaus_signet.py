"""Book p.25, mark 2 (caption 11) - Bauhaus Weimar signet, Oskar Schlemmer 1922: a profile made of bars, a square and
hairlines inside a thin circle.  pages/p012.jpeg, crop 636,328-876,570 (prep.py window 301, INK=0.5, no ASPECT: the ring
is round, residual ellipticity 0.2 %).  The mark is ~216 px wide in the photo, so 1 px = 0.009 R (R = OUTER edge of the ring).

Tidy values named BEFORE fitting (v0 docstring, 2026-12-06) and what became of them (tools/fit_ss.py, SIG=1.5; 23 free numbers: loss 0.00257):
  - eye is a true square; brow line top flush with it; eye hairline flush with its right edge          -> kept (structure)
  - nose line bottom = long bar foot; lower bar bottom = chin line bottom; chin line ends on the lower bar's right edge -> kept
  - hairlines (brow, eye line, nose line) = ring weight                                                 -> kept, loss +0.00000
  - nose line and mouth line start on one vertical                                                      -> kept; "on the axis" NOT: they start 0.02 R right of it
  - neck right edge = lower bar left edge                                                               -> NOT kept (0.115 against 0.110, loss +0.00005; the 12x zoom shows the step)
  - long bar = 3 x ring weight, lower bar = 5 x ring weight                                             -> NOT kept (0.052 and 0.088 against 0.057 and 0.095)
Found AFTER the first fit - each one candidate among many, so worded "drawn as", never "rule" (METHOD E6):
  eye side 5/16;  one opening 3/16 = long bar's left edge from the axis = length of brow and of eye line beyond the square = mouth line below the foot line;
  long bar = eye/6;  neck = 3/4 eye, centred on the axis;  neck as tall as wide (chin line = neck width above the bottom of the circle; interval.py
  proposed the same relation by itself);  mouth weight = half the lower bar;  chin weight = 1.5 ring weights;  mouth line as long as the lower bar is wide.
  All of them together: loss 0.00258 with 7 free numbers against 0.00257 with 23.
Tested and NOT adopted: eye top = 2/3 (loss +0.00008), brow end = 1/2 (edge profile says 0.523), chin end = 1/4 (edge profile 0.263),
  foot line = 2 x lower-bar offset (passes the loss, but no construction reason; fixer: verify_fill 0.9191 against 0.9221 at the stored pose).
No common module: 18 final edge positions (one edge per element), origin on the axes, u = 0.03..0.13 R: best rms 0.727 of the random
  expectation against 0.734 on average for 40 random position sets (17 of the 40 did as well). On the 1/32 grid alone: 1.01.
FIXER 2026-12-06 (review p025-02, labels only): the eye's right side is no longer a measured number. The square is DRAWN centred on the third
  sixteenth mark left of the axis (the mirror of the long bar's left edge), i.e. right side = 1/32: loss 0.0025905 -> 0.0025957 with the other six
  refitted (+0.000005, floor/2 = 0.00005), 0.0026029 with the other six left as stored (+0.000012; these are the values kept: nothing but the eye
  moved, by 0.0019 R). The v0 line "1/32 lenient only" was a 5-place print of one Nelder-Mead run. The reviewer tried 8 such single ties, 3 passed,
  1 borderline: that IS the chance rate of METHOD E6, so the tie is worded "drawn as", never a rule, and only this one was adopted.
  Tidy values against the six-number model (fixer refits, loss 0.0025957; rise allowed = floor/2 = 0.00005): eye top 2/3 +0.00013, lower bar edge =
  neck edge +0.00018, ring weight 1/50 +0.00008 -> rejected. Lower bar = 5 ring weights +0.00002 and foot line = 2 x lower-bar offset +0.00003 pass
  the loss, the first only by thinning the ring to 0.0179 (its own interval is 0.0186 +- 0.0006): NOT adopted - one tie was asked for, and two more
  hits out of five is again the chance rate. All five are named in the notes.
So SIX numbers stay measured openings (h, ey0, lb, mx0, mw, cx0) - the pictorial allowance (ruling 2026-12-06), more than the two of a geometric
mark; said plainly, not dressed up. The sixteenths, sixths and eighths in the grid are a way to DRAW the tidy values, not a module (next paragraph is
why the notes say so). METHOD B6 (hairline.py) does not apply: the mark has dark hairlines only, no white cut in solid ink.
Noise floor: the mark has no symmetry, so symmetrise.py gives none (n = 1 prints 0). Used NOISE = 0.0001 = what a rigid model cannot
remove (23 numbers rigid 0.00257 -> each of the four groups given its own tilt and shear 0.00248).  interval_ss.py half-widths (17-number
model): h 0.0006, s 0.003, ex1 0.002, ey0 0.002, long bar edge 0.002, lw 0.003, lb 0.004, mx0 0.003, mw 0.004, mouth top 0.007, chin
weight 0.006, chin line 0.005, neck 0.004; hairline ENDS (brow, eye line, chin) and mouth weight: not measurable by the loss -> read
off half-level edge profiles of the de-rotated scan (brow end -0.523, eye line end -0.163, chin end -0.263, nose/mouth start 0.024/0.019).
Fitted with tools/fit_ss.py (fit.py's LINE_AA fill is 0.65 px fat on every edge: solids came out 0.006 R thin on this 216 px mark)."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Logo of the Bauhaus in Weimar, designed by Oskar Schlemmer in 1922"
def meta(name, crop, fam, p, steps):
    return {"id": "p025-02", "page": 25, "pdf_image": "pages/p012.jpeg", "crop": crop, "index": 2, "name": name, "caption": CAP, "family": fam,
            "symmetry": 1, "style": {"stroke": 0.008, "fill": True}, "status": "pending", "params": p, "steps": steps}

PARAMS = dict(h=0.0186,                    # ring weight = brow = eye hairline = nose line          (measured)
              ey0=-0.6618,                 # eye square: top                                        (measured)
              lb=0.2255,                   # foot line of the long bar                              (measured)
              mx0=0.1112, mw=0.0878,       # lower bar: left edge, width                            (measured)
              cx0=-0.262,                  # chin line: left end                                    (measured)
              s=5 / 16, q=3 / 16)          # eye side; the opening used five times (the fifth: the eye's centre line, so ex1 = s/2 - q = -1/32)  (drawn as)
FREE = ["h", "ey0", "lb", "mx0", "mw", "cx0"]
STEP = {k: 0.006 for k in FREE}
# value of each tied number when it was fitted on its own (before adoption) - quoted in the notes
ALONE = dict(s=0.313, q=0.188, lw=0.052, k=0.117, cb=0.767, uy0=0.416, ut=0.044, ct=0.027, ex1=0.030)      # ex1: fixer, 7-number refit -0.0299
# half-level edge readings along the hairlines in the de-rotated scan (the loss cannot see hairline ends)
READ = dict(brow_end=-0.524, eyeline_end=-0.163, nose_start=0.024, mouth_start=0.019, chin_end=-0.263,
            neck_l=-0.119, neck_r=0.115, lower_l=0.111, long_l=0.189)       # second line: fixer's own profiles (reviewer: -0.120, 0.116, 0.110, 0.186-0.189); brow end: builder -0.523, fixer -0.5245, reviewer -0.5255
# tidy values tried for the measured openings and rejected (loss rise against the six-number model, fixer refits; floor/2 = 0.00005)
TRIED = dict(ey0=2 / 3, h=1 / 50, cx0=1 / 4)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
def derive(p):
    p = dict(p); p.setdefault("lw", p["s"] / 6); p.setdefault("k", 3 * p["s"] / 8); p.setdefault("cb", 1 - 2 * p["k"]); p.setdefault("ut", p["mw"] / 2); p.setdefault("ct", 1.5 * p["h"])
    p.setdefault("uy0", p["lb"] + p["q"]); p.setdefault("lx0", p["q"]); p.setdefault("ex1", p["s"] / 2 - p["q"]); p.setdefault("bl", p["ex1"] - p["s"] - p["q"]); p.setdefault("hb", p["ey0"] + p["s"] + p["q"]); return p
def build(p):
    p = derive(p); g = lambda k: p[k]
    meas = lambda k: f"measured from the scan: {abs(g(k)):.3f} R"
    drawn = lambda label, k: f"drawn as {label}; the scan cannot tell {abs(g(k)):.3f} from {ALONE[k]:.3f}"
    frac = lambda label, k: f"drawn as {label} R; the scan cannot tell {label} from {ALONE[k]:.3f}"
    h = g("h"); ri = 1 - h; s, q = g("s"), g("q")
    rect = lambda x0, y0, x1, y1: ink(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))
    onr = lambda x, sgn: (x, sgn * math.sqrt(ri * ri - x * x))                 # point of the ring's inner circle on the vertical x
    ex1, ey0 = g("ex1"), g("ey0"); ex0 = ex1 - s; ey1 = ey0 + s; bl, hb = g("bl"), g("hb")
    lx0, lw, lb = g("lx0"), g("lw"), g("lb"); lx1 = lx0 + lw
    mx0, mw = g("mx0"), g("mw"); mx1 = mx0 + mw; nx = mx0 - mw; uy0, ut = g("uy0"), g("ut"); cx0, cb, ct = g("cx0"), g("cb"), g("ct"); k = g("k")
    R5 = lambda v: [round(v[0], 5), round(v[1], 5)]
    a, b = onr(lx0, -1), onr(lx1, -1)
    longbar = ink({"t": "path", "closed": True, "segs": [line([lx0, lb], R5(a)), seg([0, 0], ri, a, b), line(R5(b), [lx1, lb]), line([lx1, lb], [lx0, lb])]})
    c, d = onr(k, 1), onr(-k, 1)
    neck = ink({"t": "path", "closed": True, "segs": [line([k, cb], R5(c)), seg([0, 0], ri, c, d), line(R5(d), [-k, cb]), line([-k, cb], [k, cb])]})
    eye = rect(ex0, ey0, ex1, ey1); brow = rect(bl, ey0, ex0, ey0 + h); hair = rect(ex1 - h, ey1, ex1, hb)
    nose = rect(nx, lb - h, lx0, lb); lower = rect(mx0, lb - h, mx1, cb)
    mouth = rect(nx, uy0, mx0, uy0 + ut); chin = rect(cx0, cb - ct, mx1, cb)
    V = lambda x, y0, y1: line([round(x, 5), round(y0, 5)], [round(x, 5), round(y1, 5)]); H = lambda y, x0, x1: line([round(x0, 5), round(y, 5)], [round(x1, 5), round(y, 5)])
    Vc = lambda x: V(x, -math.sqrt(1 - x * x), math.sqrt(1 - x * x)); Hc = lambda y: H(y, -math.sqrt(1 - y * y), math.sqrt(1 - y * y))     # ruled chord of the circle
    tx = lambda x, y=0, e=0.03: V(x, y - e, y + e); ty = lambda y, x=0, e=0.03: H(y, x - e, x + e)                                        # compass tick across a line
    cxe = -q                                                                                                                              # the eye's centre line
    steps = [
     step("grid", "Circle and axes", "R = 1 with its centre marked; a vertical and a horizontal axis through the centre.",
          [circle([0, 0], 1), line([0, -1], [0, 1]), line([-1, 0], [1, 0]), dot([0, 0])]),
     step("grid", "A ruler on the axis", "The radius on the horizontal axis is halved four times (1/2, 1/4, 1/8, 1/16) and the sixteenth is stepped to its third and fifth mark; the third is also carried to the left of the centre, and the fifth is halved. "
          "These marks are our ruler, not a proven module: tested against the scan, the mark's edges fit no common unit better than chance, and only the eye (side 5/16, centre line) and one opening (3/16) are drawn on them.",
          [tx(v, 0, 0.05) for v in (0.5, 0.25, 0.125)] + [tx(j / 16, 0, 0.025) for j in (1, 3, 5)] + [tx(s / 2, 0, 0.015), tx(cxe, 0, 0.025), dot([3 / 16, 0]), dot([5 / 16, 0]), dot([cxe, 0])]),
     step("grid", "Ring weight", f"One hairline weight, {meas('h')} (1/50 tested: the fit is worse), set in from the circle on the axis gives a second circle of {ri:.3f} R. Brow, eye line and nose line have this weight.",
          [tx(-ri), circle([0, 0], ri)]),
     step("grid", "Eye square", f"Its top is a horizontal above the centre, {meas('ey0')} (2/3 tested: the fit is worse). Its side is {frac('5/16', 's')}. "
          f"It is drawn centred on the vertical through the third mark left of the axis - a choice, the mirror of the long bar's left edge: half the side stepped to either side puts its right side 1/32 R from the axis, and the scan cannot tell 1/32 from {ALONE['ex1']:.3f}. "
          f"The side stepped down from the top closes the square.",
          [V(cxe, ey0 - 0.06, 0.03), ty(ey0), Hc(ey0), tx(ex0, ey0), tx(ex1, ey0), ty(ey1, ex1), V(ex0, ey0 - 0.06, ey1 + 0.06), V(ex1, ey0 - 0.06, ey1 + 0.06), H(ey1, ex0 - 0.06, ex1 + 0.06)]),
     step("grid", "Brow and eye line", f"One opening, {frac('3/16', 'q')} - the third mark of the ruler -, is stepped left from the square's top left corner and down from its bottom right corner: there the brow and the eye line are drawn to end "
          f"(their ends read {ex0 - READ['brow_end']:.3f} and {READ['eyeline_end'] - ey1:.3f} R from the square in the scan, which cannot place a hairline's end closer than that). Each is one ring weight thick, inside the square's top line and right side.",
          [tx(bl, ey0, 0.045), ty(hb, ex1, 0.045), H(ey0 + h, bl, ex0), V(ex1 - h, ey1, hb)]),
     step("grid", "Long bar", f"Its left edge is drawn on the third mark right of the axis: drawn as 3/16 R; the scan cannot tell 3/16 from {READ['long_l']:.3f}. "
          f"Its width is {drawn('one sixth of the eye side (the left side of the square cut in three, one third halved) - a way to draw it, not a finding', 'lw')}. "
          f"Both verticals run up to the ring, and the bar stands on a foot line below the centre, {meas('lb')} (twice the lower bar's offset, {2 * mx0:.3f}, tested: the scan cannot rule it out, but nothing constructs it, so it is not used).",
          [ty(ey0 + j * s / 6, ex0, 0.018) for j in (1, 2, 4)] + [tx(lx0), tx(lx1), V(lx0, a[1], lb + 0.06), V(lx1, b[1], lb + 0.06), ty(lb), H(lb, nx - 0.06, lx1 + 0.06)]),
     step("grid", "Lower bar, nose and mouth", f"The lower bar's left edge is right of the axis, {meas('mx0')} (the neck's edge tested: the fit is worse, the print steps from {READ['neck_r']:.3f} to {READ['lower_l']:.3f}); "
          f"its width is {meas('mw')} (five ring weights, {5 * h:.3f}, tested: fits only with a thinner ring, not used). Nose line and mouth line begin where that width is stepped back to the left of the bar: drawn as that step; the scan cannot tell {nx:.3f} from {READ['nose_start']:.3f} (nose) and {READ['mouth_start']:.3f} (mouth). "
          f"The nose line, one ring weight, lies on the foot line. The mouth line's top is {drawn('foot line + the 3/16 opening', 'uy0')}. Its thickness is {drawn('half the bar width', 'ut')}.",
          [tx(mx0, lb), tx(mx1, lb), tx(nx, lb), V(mx0, lb - 0.06, cb + 0.06), V(mx1, lb - 0.06, cb + 0.06), V(nx, lb - 0.06, uy0 + ut + 0.06), H(lb - h, nx, lx0), ty(uy0, nx), H(uy0, nx - 0.04, mx0), H(uy0 + ut, nx - 0.04, mx0)]),
     step("grid", "Neck and chin", f"The neck is drawn centred on the axis, its half-width {drawn('three eighths of the eye side (the bottom side of the square halved three times) - again a way to draw it, not a finding', 'k')} "
          f"(its edges read {READ['neck_l']:.3f} and +{READ['neck_r']:.3f}). The neck's width stepped up the axis from the bottom of the circle gives the chin line: {drawn('1 - neck width', 'cb')}. "
          f"The chin line's thickness is {drawn('one and a half ring weights', 'ct')}. Its left end is {meas('cx0')} (1/4 tested: the edge reads {abs(READ['chin_end']):.3f}).",
          [tx(ex0 + j * s / 8, ey1, 0.018) for j in (1, 2, 3, 4)] + [tx(-k, 1 - 0.04, 0.05), tx(k, 1 - 0.04, 0.05), V(-k, cb - 0.06, d[1]), V(k, cb - 0.06, c[1]), ty(cb), Hc(cb), H(cb - ct, cx0, mx1), tx(cx0, cb, 0.045)]),
     step("shape", "Ring", "Solid between the two circles.", [ink(circle([0, 0], 1)), paper(circle([0, 0], ri))]),
     step("shape", "Eye", "The square, the brow line running left from its top edge, and the hairline hanging from its right edge.", [eye, brow, hair]),
     step("shape", "Forehead and nose", "The long bar from the ring down to its foot line, its top cut by the ring's inner circle; the nose line runs left from its foot.", [longbar, nose]),
     step("shape", "Mouth and chin", "The lower bar from the nose line down to the chin line, with the mouth line; the chin line ends flush with the bar's right edge.", [lower, mouth, chin]),
     step("shape", "Neck", "The block from the chin line down to the ring, its foot cut by the ring's inner circle.", [neck]),
    ]
    P = {kk: round(v, 4) for kk, v in p.items()}; P.update(ri=round(ri, 4), ex0=round(ex0, 4), ey1=round(ey1, 4), lx1=round(lx1, 4), mx1=round(mx1, 4), nx=round(nx, 4))
    return meta("Bauhaus signet (Schlemmer profile)", [636, 328, 876, 570], "ring + bars", P, steps)
finish(build(PARAMS), __file__, "shapes/p025/p025-02.json")
