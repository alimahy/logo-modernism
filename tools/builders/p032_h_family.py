"""Book p.32 (pages/p016.jpeg, left page; folio not printed on it - the facing page reads 33), caption 13: Karl Gerstner's 1960
modular logo system for the furniture maker Holzaepfel.  ONE generator, twenty marks: p032-01 ... p032-20, four rows of five.

What the page shows (measured on the photo, 1024 x 768 px, marks 19-62 px wide, so 1 px = about 0.1 module):
  every mark stands on one square module u (9.5-10.6 px in the photo, the spread is the bend of the page);
  along a row the WIDTH grows by one module per step: 2, 3, 4, 5, 6 u;  down the page the HEIGHT grows by one module per row: 3, 4, 5, 6 u.
  The weight of the bars, the hairlines between them and the centre slit do NOT change - only the frame is stretched.
  The centre stubs grow a quarter module per row (0.98, 1.27, 1.48, 1.78 u read at half level; drawn as (rows + 1) / 4 u),
  i.e. the white crossbar of the H is (rows - 1) / 2 u high.
Each mark is ten separate bars: two side bars, four top/bottom pieces, four centre stubs, with hairlines between them.
In the 2 u wide marks the top/bottom piece shrinks to a square dot: side bar, dot and stub (3 weights) and 2.5 hairlines fill one module.
That packing is used to DRAW the hairline g = (u - 3 t) / 2.5 from the weight t; t itself is measured (see T below).
Scans: tools/builderD_rectify.py warps the four corners (and the centre of the stubs) of each mark onto the module frame, so outer
width/height and the centre are GIVEN; the verifier only checks what lies inside (weight, hairlines, stub length).
All twenty are drawn at ONE scale (u = 0.3 R) so that the progression can be seen from thumbnail to thumbnail."""
import math, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
CAP = "Karl Gerstner's 1960 modular logo system for the German furniture manufacturer Holzäpfel"
U = 0.3                                   # module in R (viewer scale only; the same for all twenty)
T = 0.27                                  # bar weight in modules: measured (0.26 by amount of ink, 0.28 at half level, medians of 20 marks x 4 bars); 1/4 not claimed
if os.environ.get("PARAMS"): T = json.loads(os.environ["PARAMS"]).get("t", T)
# index: (cols, rows, crop in pages/p016.jpeg)
BOXES = """208 67 241 110|247 62 290 107|296 55 347 102|355 48 419 96|429 47 501 98|206 152 239 206|245 148 288 203|294 143 347 200|355 137 419 195|429 137 502 197|204 239 237 304|243 236 287 302|293 233 346 300|354 229 419 298|429 228 503 298|202 328 235 403|242 327 285 402|292 325 345 402|353 323 419 401|429 323 504 400"""
VARIANTS = [(i + 1, i % 5 + 2, i // 5 + 3, list(map(int, b.split()))) for i, b in enumerate(BOXES.split("|"))]
STUB_READ = {3: 0.98, 4: 1.27, 5: 1.48, 6: 1.78}      # stub length in modules, half-level reading, mean of the row (columns 1-4)
def build(idx, cols, rows, crop):
    u = U; t = T * u; g = (u - 3 * t) / 2.5; W, H = cols * u, rows * u; w, h = W / 2, H / 2; s = (rows + 1) / 4 * u
    rect = lambda x0, y0, x1, y1: ink(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))
    V = lambda x, y0=-h - 0.06, y1=h + 0.06: line([round(x, 5), round(y0, 5)], [round(x, 5), round(y1, 5)])
    Hl = lambda y, x0=-w - 0.06, x1=w + 0.06: line([round(x0, 5), round(y, 5)], [round(x1, 5), round(y, 5)])
    tx = lambda x, y=0, e=0.025: V(x, y - e, y + e); ty = lambda y, x=0, e=0.025: Hl(y, x - e, x + e)
    xs1 = g / 2; xs2 = g / 2 + t; xh2 = xs2 + g; xh1 = w - t - g          # stub inner/outer edge, piece inner/outer end (distances from the axis)
    side = [rect(-w, -h, -w + t, h)]; side += [rot_item(side[0], 180)]
    pieces = [rect(-xh1, -h, -xh2, -h + t), rect(xh2, -h, xh1, -h + t)]; pieces += [rot_item(it, 180) for it in pieces]
    stubs = [rect(-xs2, -h, -xs1, -h + s), rect(xs1, -h, xs2, -h + s)]; stubs += [rot_item(it, 180) for it in stubs]
    rep2 = lambda items: items + [rot_item(it, 180) for it in items]          # the part, then its half-turn copy (unit + repeat n = 2)
    wname = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
    piece_len = xh1 - xh2
    row_note = (f"This is column {cols - 1} of 5 in row {rows - 2} of 4. Along the row only the width changes, one module per step (2, 3, 4, 5, 6); "
                f"down the page only the height changes, one module per row (3, 4, 5, 6).")
    steps = [
     step("grid", "Module frame", f"A frame {wname[cols]} modules wide and {wname[rows]} modules high, ruled in square modules, with both axes and the centre marked. {row_note} "
          f"Measured from the scan: the frame is {cols} x {rows} modules of one size within the bend of the page (the module reads 9.5 to 10.6 px across all twenty marks).",
          [V(-w + k * u) for k in range(cols + 1)] + [Hl(-h + k * u) for k in range(rows + 1)] + [V(0, -h - 0.1, h + 0.1), Hl(0, -w - 0.1, w + 0.1), dot([0, 0])]),
     {**step("grid", "Bar weight", f"One weight for every bar, measured from the scan: {T:.2f} module (0.26 by the amount of ink, 0.28 at half level; a quarter module is close, but at 1 px = 0.1 module the photo cannot settle it). "
          f"It is stepped in from the left side and from the top of the frame; the half turn about the centre gives the right side and the bottom. The weight is the same in all twenty marks.",
          rep2([tx(-w + t, -h, 0.04), V(-w + t), Hl(-h + t)])), "unit": 3, "repeat": {"n": 2}},
     {**step("grid", "Hairlines and centre slit", f"The bars do not touch: a hairline separates them, and the same hairline is the slit on the axis. In the two-module marks a side bar, a square dot and a stub "
          f"(three weights) with two and a half hairlines fill exactly one module; the hairline is drawn from that packing: (module - 3 weights) / 2.5 = {g / u:.2f} module (drawn as; at 1 px = 0.1 module the scan only shows that it is there). "
          f"Half a hairline either side of the axis, then one weight, then a hairline: the edges of the stubs and the inner ends of the top and bottom pieces. One hairline inside each side bar: their outer ends.",
          rep2([V(sx * x, -h - 0.03, -h + s + 0.05) for x in (xs1, xs2, xh2) for sx in (-1, 1)] + [V(sx * xh1, -h - 0.05, -h + 0.05) for sx in (-1, 1)])), "unit": 8, "repeat": {"n": 2}},
     {**step("grid", "Stub length", f"The module is quartered on the axis. The stubs end {rows + 1} quarter modules from the top of the frame (and, turned half a turn, from the bottom): drawn as (rows + 1) / 4 module = {s / u:.2f}; "
          f"measured from the scan: {STUB_READ[rows]:.2f} module in this row. The stubs grow a quarter module per row (0.98, 1.27, 1.48, 1.78), so the white crossbar of the H is {(rows - 1) / 2:g} modules high here.",
          rep2([ty(-h + k * u / 4, 0, 0.02) for k in range(1, rows + 2)] + [Hl(-h + s, -xh2 - 0.05, xh2 + 0.05)])), "unit": rows + 2, "repeat": {"n": 2}},
     {**step("shape", "Side bars", "The full height of the frame, one weight wide. The right bar is the left one turned half a turn about the centre.", side), "unit": 1, "repeat": {"n": 2}},
     {**step("shape", "Top and bottom pieces", (f"Between the hairline inside the side bar and the hairline outside the stub: {piece_len / u:.2f} module long, one weight high. "
          + ("At two modules the piece is as long as it is high: a square dot. " if cols == 2 else "This is the only part that gets longer along the row, one half module per side for every module of width. ")
          + "The bottom pair is the top pair turned half a turn."), pieces), "unit": 2, "repeat": {"n": 2}},
     {**step("shape", "Centre stubs", f"Two stubs hang from the top either side of the slit, {s / u:.2f} module long; turned half a turn they stand on the bottom. What is left white between the bars is the H.", stubs), "unit": 2, "repeat": {"n": 2}},
    ]
    P = dict(module_R=u, cols=cols, rows=rows, width_modules=cols, height_modules=rows, weight_modules=T, hairline_modules=round(g / u, 4), slit_modules=round(g / u, 4),
             stub_modules=(rows + 1) / 4, crossbar_modules=(rows - 1) / 2, piece_modules=round(piece_len / u, 4), stub_read_modules=STUB_READ[rows],
             changes_along_row="width +1 module per step (2,3,4,5,6); top/bottom pieces +0.5 module each; weight, hairline, slit, stubs constant",
             changes_down_page="height +1 module per row (3,4,5,6); stubs +0.25 module, crossbar +0.5 module; widths and weights constant",
             scan_note="outer frame and centre given by tools/builderD_rectify.py (corner warp); verifier checks the inside only")
    return {"id": f"p032-{idx:02d}", "page": 32, "pdf_image": "pages/p016.jpeg", "crop": crop, "index": idx, "name": f"Holzäpfel H, {cols} x {rows} modules", "caption": CAP,
            "family": "modular H (Gerstner)", "symmetry": 2, "style": {"stroke": 0.008, "fill": True}, "status": "pending", "params": P, "steps": steps}
root = os.path.join(os.path.dirname(__file__), "..", "..")
only = os.environ.get("ONLY")
for idx, cols, rows, crop in VARIANTS:
    if only and int(only) != idx: continue
    if os.environ.get("NOSAVE"): continue
    save(build(idx, cols, rows, crop), os.environ.get("OUT") or os.path.join(root, "shapes", "p032", f"p032-{idx:02d}.json"))
