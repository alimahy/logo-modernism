# Design rules for curved and non-geometric marks (user, 2026-12-06; researcher rewrite, RESEARCH block 7)
"The curves and the non-geometric can be built with rule of thirds and golden ratios and other graphic design rules ...
find the graphic rules and how designers work."

A traced outline is NOT a finished drawing any more. Designers build free-looking curves from a small kit:
circles and tangent arcs on a proportional grid. Every traced or hybrid mark is to be rebuilt that way.
Units below: S = side of the mark's frame in scan pixels (40-80 here); "1 px" = one scan pixel = 1/S of the frame.
Where a figure is marked (unsourced) it is common practice as I know it, not read in a source; see RESEARCH 7.

## The construction kit
### 1. FRAME
Bounding square, circle or rectangle of the mark, and its centre lines. Test the frame's own shape first (long/short side):
1 square, 1.414 root-2, 1.5, 1.618 golden, 1.732 root-3, 2 double square, 2.236 root-5. At S = 60 a side is known to about
+-1 px, so the ratio to about +-0.03: 1.618 cannot be told from 1.6 or 1.625, and barely from 1.667. Say so.

### 2. DIVIDE the frame - candidate systems to try, IN THIS ORDER (simplest first; stop at the first that passes)
| # | system | exact positions along a side (fraction of the side) | angles | luck* |
|---|--------|------------------------------------------------------|--------|-------|
| 1 | halves, quarters | 1/2, 1/4, 3/4 | 0, 90, 45 | 9 % |
| 2 | thirds (rule of thirds) | 1/3, 2/3, then 1/6, 5/6 | | 20 % (1-2) |
| 3 | square module, ONE n from 4..12 | k/n for that n only; every radius and width a whole or half module | 0, 90, 45 | n=5 12 %, n=8 20 %, n=12 30 % |
| 4 | root-2 | 0.7071 (1/root2), 0.4142 (root2 - 1), 0.2929 (1 - 1/root2) | 45, 22.5 | 28 % (1-2, 4) |
| 5 | root-3 (triangle, hexagon) | 0.5774 (1/root3), 0.8660 (root3/2), 0.2887, 0.1340 (1 - root3/2) | 30, 60 | 36 % (1-2, 4-5) |
| 6 | golden / root-5 | 0.6180, 0.3820, 0.2361, 0.1459 (powers of 1/phi); 0.4472 (1/root5) | 36, 72, 108, 18, 54 | 46 % (1-2, 4-6) |
*luck = how often a RANDOM position lands within 1 px (S = 80) of some value in the rows named (my arithmetic, block 7.C).
So one hit proves nothing. A system is "found" only when it places THREE or more independent features (centres, edges,
joints) within 1 px each, or one feature by a construction (tangency, intersection).
Row 3 is the trap: "some n fits" is nearly always true. Choose n BEFORE looking at positions (section 8: frame / thinnest
stroke, or a count of repeated parts), use that single n for every feature, and do not try a second n.
Golden is tried late on purpose: 0.618 vs 5/8 = 0.007 of the side, vs 3/5 = 0.018, vs 2/3 = 0.049 - at S = 80 that is
0.6, 1.4 and 3.9 px. It can never be told from 5/8 here, from 3/5 only on the largest marks, from 2/3 always.

Ruler-and-compass steps for each division (these ARE the grid steps to animate):
- Halves: two equal arcs from the ends, join their crossings. Quarters: halve again. 45 deg: the square's diagonal.
- Thirds: draw the square's diagonal, and a line from another corner to the midpoint of the far side; they cross at 1/3.
  (Any k/n: step n equal compass openings along a slanted ray, join the last to the end, draw parallels.)
- Root-2 rectangle: swing the square's diagonal down to the base line (1 : 1.4142). Root-3: swing the root-2 rectangle's
  diagonal (1 : 1.7321). Root-5: diagonal of a double square, or a square with a golden-rectangle "reciprocal" on each side.
- Golden rectangle from a square: compass on the MIDPOINT of the base, open to a far corner (= root5/2 of the side), swing
  down to the base line. New long side = 1.618 x the square. The added piece is again golden; cutting squares off it
  repeatedly gives Hambidge's "whirling squares" and the corners of the golden spiral.
- Golden section of a segment AB: at B raise a perpendicular BC = AB/2. Circle centre C through B cuts AC at D. Circle
  centre A through D cuts AB at S. AS = 0.6180 AB, SB = 0.3820 AB.
- Golden triangle 36-72-72: legs = 1.618 x base. Bisect a base angle: a smaller golden triangle (scale 0.618) splits off.
  It is the point of a regular pentagon/pentagram, so "golden" angles = 36, 72, 108; cos 36 = phi/2.
- Golden spiral (drawn version): quarter circles in the whirling squares; each radius = previous x 0.618, each centre a
  square corner, neighbours tangent. Test: successive quarter-arc radii in ratio 0.62 +- 0.05 AND centres on one rectangle.
Division points and lines are the only places a centre or an edge may sit.

### 3. CIRCLE KIT - a short family of radii in a fixed ratio; every curve of the outline is an ARC of a kit circle
| family | radii | neighbour ratio |
|--------|-------|-----------------|
| module multiples | 1, 2, 3, 4 ... modules (or halves) | - |
| halvings | R, R/2, R/4, R/8 | 2 |
| root-2 | R, 0.707 R, 0.5 R, 0.354 R | 1.414 |
| Fibonacci | 1, 2, 3, 5, 8, 13 units | 2, 1.5, 1.667, 1.6, 1.625 |
| golden | R, 0.618 R, 0.382 R, 0.236 R, 0.146 R | 1.618 |
Test: fit radii (step b below) have about +-0.5 px each, so a ratio of two radii a < b is known to
+-ratio x (0.5/a + 0.5/b). For a = 10 px, b = 16 px that is +-0.13: phi, 1.6, 1.667 and 1.5 all pass. A family is "found"
when 3+ radii fit the SAME series and no simpler family (higher in the table) also fits; otherwise word it "drawn as".
Fibonacci IS a module system: check it as whole modules first. Most real marks use 2-4 radii, not five.

### 4. TANGENCY (the rule that makes arcs look like one curve; this is G1 continuity)
- Arc meets arc: the two centres and the joint lie on ONE line. Centres are r1 + r2 apart when the curve changes its
  bend (S-curve), |r1 - r2| apart when it keeps bending the same way.
- Arc meets line: the radius to the joint is square to the line; the centre is r away from the line.
- Fillet (round a corner between two lines with radius r): centre on the angle bisector, r / sin(half angle) from the corner.
- Circle of radius r tangent to two kit circles: its centre is where a circle of radius (r1 +- r) about the first centre
  crosses a circle of radius (r2 +- r) about the second. This one compass step places most "free" arcs.
- Test in a fit: centres-and-joint off line by <= 1 px, or tangent directions differ by <= 3 deg at the joint. If it
  passes, REBUILD with exact tangency (move the joint onto the line of centres). No kinks unless the print shows a corner.
- BIARC = two tangent arcs joining point p1 (direction t1) to p2 (direction t2), t1, t2 unit vectors along the curve.
  v = p2 - p1.  d = [ -v.(t1+t2) + sqrt( (v.(t1+t2))^2 + 2 (1 - t1.t2) (v.v) ) ] / ( 2 (1 - t1.t2) )
  (if t1 = t2: d = v.v / (4 v.t1)).  Joint  pm = ( p1 + p2 + d (t1 - t2) ) / 2.
  Each arc: n = t turned +90 deg, w = pm - p (p = its own end point), centre = p + n (w.w) / (2 n.w), radius = |w.w / (2 n.w)|.
  Turning side = sign of t x w (for the `ccw` flag; the screen is y-down, so confirm with a render). n.w = 0: that half is
  a straight line. t1 = t2 square to v: two half circles, pm = midpoint.
  Same thing by angle: an arc with chord c leaving at angle a to the chord has r = c / (2 sin a).
  This is the "equal tangent length" choice; other choices move the joint along a circle through p1 and p2. Checked
  numerically (2000 random cases: both arcs meet at pm, centres collinear with pm, end directions exact).
- Smoother than tangent (G2, curvature also continuous) cannot be had with arcs: curvature jumps at every joint. Designers
  hide it with Beziers; in our vocabulary use one more arc so neighbouring radii step gently, and say so.

### 5. STRAIGHTS on grid lines or at kit angles: 0, 90, 45, 30/60, 36/72 (pentagon), 22.5. Test: within 2 deg on a 30 px
edge (1 px end error = 1.9 deg); edges under ~10 px cannot separate 30 from 36.

### 6. PROGRESSIONS for stripes and bars (measure the stripe EDGES y_k on the centre line, then compare models)
| model | rule | numbers |
|-------|------|---------|
| equal | same pitch, same ink width | 2 |
| equal pitch, varied ink | pitch fixed; ink share changes stripe to stripe, or ALONG a stripe (halftone idea; makes a highlight) | 2 + a rule |
| arithmetic | widths a, a + s, a + 2s ... (1, 2, 3, 4) | 2 |
| geometric | widths a, a q, a q^2 ...; q = 1.25, 1.414, 1.5, 1.618, 2 | 2 |
| sphere latitudes | edges at y_k = R sin(k x step); widths thin toward the poles as cos (12 bands of 15 deg: 0.26, 0.24, 0.21, 0.16, 0.10, 0.03 R) | 1 |
Keep the model with the fewest numbers whose worst edge error is <= 1 px. Under ~8 px per stripe, arithmetic and
geometric cannot be told apart: write "drawn as". Stripes clipped by a circle end ON the circle (computed intersections).

### 7. OPTICAL corrections (real, small, and mostly below what a 40-80 px scan can show)
| correction | typical size | visible in our scans? |
|------------|--------------|------------------------|
| overshoot: rounds and points poke past the flat line | 1-3 % of height per side (one book figure: 3 % rounds, 5 % points) | 1-2 px at S = 60: borderline |
| horizontals thinner than verticals | a few % of stroke (unsourced; one search result stated the opposite) | no (< 0.5 px) |
| visual centre above the true centre | a few % of height (unsourced) | rarely |
| black bars drawn a little fatter than the white gaps they should equal | reported for the IBM bars, no figure found | no |
| joins thinned / notched where strokes meet | case by case (unsourced) | no |
Allowed only as ONE named offset applied the same way to every like feature ("all rounds overshoot the frame by 0.02 S").
A different offset per feature is not an optical correction, it is a free number.

### 8. MODULE and clear space (what a brand manual's construction sheet shows)
The mark is drawn on a square lattice whose unit "x" is one of its OWN parts (a stroke width, a bar, a letter height);
every dimension and the empty margin around it are given as multiples of x (margin often 1 x, or 1/4-1/3 of the mark
height). Recognise: divide the frame by the thinnest stroke; if frame/stroke is within 0.3 of a whole number n <= 12,
try system 3 with that n first. Pictogram lattices add the 45 deg diagonals (Aicher, Munich 1972: orthogonal + diagonal).

## Known constructions of famous marks (confidence)
WARNING: no source page could be opened (network); every entry is second-hand, from search-result summaries (RESEARCH 7).
- DOCUMENTED BY THE DESIGNER: Twitter bird 2012 - "three sets of overlapping circles" (Bowman); the co-designer also
  says it carries optical corrections, so not every edge is a pure arc. Aicher's Munich 1972 pictograms - square grid
  with 45 deg diagonals (a later study found the finished figures stray from it). IBM (Rand, 1972): 8-bar and 13-bar
  versions; bar-to-gap ratio not found. AT&T globe 1983 (Bass office; Kuyper): began with 21 lines, cut to 10- and
  12-line versions; 12 used. Gerstner: the mark as a "programme" - a table of parameters, not one fixed drawing.
- RECONSTRUCTED BY OTHERS (plausible, not confirmed): Twitter bird "15 circles" and "two circle sizes"; Pepsi globe
  from two circles at 1.618; iCloud golden circles (seen as a headline only).
- DISPUTED / RETROFITTED: Apple logo golden-circle diagram - the designer drew freehand; a measured check found most of
  the large curves are not circular arcs. "Twitter bird is golden ratio" - no designer source. The general claim that
  great logos are built on phi. Rule of thirds as a "rule": first written 1797 as a rule of thumb for landscapes.
- NOT DOCUMENTED (searched, nothing found): how the AT&T globe's stripe widths and highlight were drawn; the geometry of
  Bass's 1969 Bell; Stankowski's Deutsche Bank proportions. Measure them; do not quote a rule.
Lesson for us: a circle diagram that FITS is not proof it was BUILT that way. That is why the wording below matters.

## How to build (replaces "trace and stop")
a. Trace the scan (tools/trace.py) only as a MEASUREMENT of the outline.
b. Fit the fewest tangent arcs and lines that follow it within ~1 scan pixel (tools/arcfit.py when the coach provides it):
   1. Mark corners: places where the direction turns > 30 deg within 2 px. Corners stay corners.
   2. Between corners, start at one end and grow a span; fit a line, else a circle; keep growing while every traced
      point stays within 1 px of it. When it fails, close the span and start the next. (Greedy; a published method finds
      the true minimum. That greedy comes within an arc or two of it is my expectation, untested.)
   3. Take the direction at each joint as the mean of the two neighbours' tangents, then re-fit every span as a single
      arc or a BIARC (section 4) so all joints are tangent. Re-check the 1 px tolerance; split a span only if it fails.
   4. Merge: if two neighbouring radii differ by less than their error (section 3), make them one radius. If two arcs share
      a centre within 1 px, make them one circle. Use unit + repeat and mirrors first (agents/README.md): fit the part.
c. Read the fitted radii and centres. Look for the kit: frame ratio (1), then the division systems IN TABLE ORDER (2),
   then the radius family (3), tangencies (4), stripe model (6), module (8). Score each with the verifier.
d. Rebuild from the best system: grid steps = frame, the division drawn by its ruler-and-compass steps, kit circles
   (drawn whole as guides, centre dots); shape steps = the outline as closed paths made of arcs of those circles and
   grid lines. Place each arc by a construction when one exists (tangent to two kit circles, section 4) before using a
   measured centre.
e. Score against the scan AND against the trace. Keep the system if it is within the guard of the free arc fit
   (IoU not more than 0.01 lower, edge not more than 0.15 % R higher).

## Honesty (unchanged from METHOD A2)
A proportion that merely fits is worded "drawn as 1/phi; the scan cannot tell it from 0.6xx". "Rule" only when the
relation is a construction (tangency, shared centre, division point). Say in the first grid note which system was chosen
and which others were tried and how they scored. If no system fits within the guard, say so and keep the free arc fit -
arcs and tangency are still far better than a traced polygon.
- Golden values at this scan size are almost always "drawn as": name the simpler neighbour it cannot be told from
  (5/8, 3/5, 8/5, 5/3). Never write that the designer used the golden ratio; we do not know that for any mark in the book.
- Trying six systems raises the chance of a lucky match (luck column). Report how many were tried.
- An optical correction is named as such and applied uniformly, or it counts as a measured opening (METHOD A2c).

## Lessons from the pilot (AT&T globe, p035-06, 2026-12-06) - read before rebuilding a traced mark
Result: a traced polygon (143 points) became 5 closed paths of 28 tangent arcs. No proportional system passed the guard
(thirds, quarters, module, root-2, root-3, golden and a sevenths CONTROL all scored alike, IoU 0.74-0.78); the one reading
with a designer's logic behind it - band edges on equal 12-degree latitudes of the sphere - holds within one photo pixel.
Template: tools/builders/p035_06_att_globe.py. Tool: tools/arcfit.py (measures; it is not the final geometry).
1. Know your pixel: photo pixel in R = 1 / (mark radius in photo px). Every "within 1 px" claim uses the PHOTO pixel.
2. `python tools/arcfit.py <scan or mask> --tol 1 --overlay x.png --spec s.json`, then again at the photo pixel
   (tol ~ 220 / r_px). The piece count at the photo pixel is the honest structure. ~25 s per run.
3. Tiny arcs at tips and pieces marked [cap] are blur, not kit circles. Flat arcs (turn < 30 deg) have radii loose by tens
   of percent: never read a ratio from them.
4. Write the systems and candidate values into the builder docstring BEFORE scoring, and always include a control
   (sevenths). If the control scores like the "real" systems, the photo cannot tell - say so.
5. Look for the designer's LOGIC first, numbers second: a striped ball -> latitudes; a monogram -> one stroke weight and a
   module; a leaf/flame/wing -> two or three tangent circles; a ring -> two circles on one centre; mirror or half-turn ->
   build half. A reading with a reason beats a ratio that merely fits.
6. Test mirror / half-turn symmetry before using unit + mirror.
7. Build joints by computation (centres and joint on one line), never by eye.
8. KEEP THE GRID READABLE: at most about 8 guide circles/lines per grid step and 6 grid steps; draw frame and divisions
   first, then the kit circles the outline really uses. Do not dump every fitted circle on the page - the AT&T grid is
   too crowded and is not the model to copy for that.
9. Score every variant with verify_fill.py at the stored pose against the scan/mask; put the small table in the first
   grid note. If the guard fails keep the free tangent arcs and say so plainly.
10. Budget: about 15 tool calls per mark. Stop and report rather than polish.
