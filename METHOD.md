# METHOD — the playbook (coach; rewritten, not appended; keep under 150 lines)
Builder and fixer follow this in order; LOG.md holds the history. Numbers marked (coach) or in E were measured by coach
runs on scratch copies, 2026-12-05 / -06 (builders as they stood then); all others are quoted from LOG.md or reviews/.

## A. What a finished mark is
1. A spec whose GRID is a compass-and-ruler construction a designer could repeat, and whose SHAPE is drawn only from it.
2. Every number has a stated origin and its note uses the matching WORD (same list as agents/reviewer.md "Fitted numbers"):
   a. RULE - derived by construction (intersection, tangency, step-off, bisection, mirror, turn, the same compass opening
      as something already drawn) or read in RESEARCH 1.C. It must still pass the fit test of step 9.
   b. "DRAWN AS 1/10 R; the scan cannot tell 1/10 from 0.106" - a tidy value inside the scan's indifference interval with
      no construction behind it. Accepted, and better than a decimal, but never written as if the scan proved it.
   c. MEASURED OPENING - "measured from the scan: 0.148 R; no simple rule found (fifths tested, worse)". The grid must
      still show where every point comes from once the openings are set. GEOMETRIC marks (rings, stars, discs, grids):
      at most TWO. PICTORIAL marks (feathers, flowers, animals, leaves): up to SIX (ruling 2026-12-06) if each is stated
      in plain words as measured, repeated features are ONE start + ONE step (not six numbers), every tidy candidate
      found is applied or its rejection noted, and nothing is unlabelled. (b) does not count. None of a-c = invented geometry.
3. Nothing in the shape that the scan lacks; nothing in the scan left out unless the note says the scan cannot resolve it.
4. Closed outlines are ONE closed `path`; ends of open strokes land on computed intersections.

## B. Steps, in order
1. PICK the next mark in book order, one at a time. Engravings and illustrations with no geometry: skip and log it.
2. PREP  `python tools/prep.py pages/pNNN.jpeg x0 y0 x1 y1 shapes/pFFF/<id> <scratch>/grid.png [window]`  Crop tight (a
   neighbour's caption dot cost p021-03 0.15 chamfer). Solid marks: window 301, INK=0.5.
   Non-round outline (the hull ellipse means nothing): ASPECT="ratio,angle". If the drawing is n-fold, n >= 3, MEASURE it:
   `[INK=0.5] python tools/moment_aspect.py pages/pNNN.jpeg x0 y0 x1 y1 [window]` prints ASPECT; prep with it into SCRATCH
   and keep it only if symmetrise.py (step 4) gives a clearly lower noise_floor than the scan prepped with a round neighbour's
   ASPECT (E11: won on p021-10 and -06, drew on -03, lost on -12). Write in the builder docstring which ASPECT was used.
3. LOOK before modelling: 12-14x Lanczos zoom of the RAW crop, edge first; read points off the 0.2 R grid view.
   Write down what is there (rows, what lies on top, what touches what). Paper reasoning was wrong three times on p021-07.
4. FIND THE UNIT. Symmetry order n from measure_radial (printed by prep), then
   `python tools/symmetrise.py shapes/pFFF/<id>.scan.png n <scratch>/sym.png [mirror_axis_deg]`  -> centre, `noise_floor`
   (keep it for step 9), `asym`. Model the smallest unit only (a half-petal if mirror-symmetric); the rest is unit + repeat.
   High asym can mean copies off the ideal step (p021-12 notches 67.5-76.5 deg apart, fixer): align each unit on its own
   landmark before averaging - symmetrise.py does not.
5. DRAFT THE GRID FIRST, the traditional way (Heian Monkan 1936, RESEARCH 1): outer guide circle + centre dot, vertical
   axis, divide the circle by chord step-offs, then whole circles and ruled lines whose centres sit on marks, axes or
   crossings already drawn. Re-use the same compass opening wherever the fit allows.
   Division: 6 = the radius stepped round; 3 = every second mark; 4 = axis + perpendicular bisector; 8, 12, 16 = bisect;
   5 = name the pentagon construction (or say "with a protractor" honestly). "Every 60 degrees" is not a step.
   NAME the tidy values you expect (ring edge, module, "touching") BEFORE fitting, in the builder docstring: named in
   advance it is one candidate; found afterwards in a list of 31 it is luck one time in three (E6).
6. WRITE THE BUILDER to the fit.py contract: PARAMS, FREE (a real assignment, not inside a comment), optional STEP,
   build(p), last line finish(...). Use geom.py (cc_near, seg, rot_item, ray_circle, visible_arcs).
   - Tie numbers in build(): a derived value is computed, never a second free number. One relation that removes several
     numbers at once (outer = 3 x inner, same opening) is worth more than any single tidy constant (RESEARCH 2.E).
   - Notes are f-strings of the params at the params' precision. Never type a number into a note by hand.
   - Repeats: `"unit": k, "repeat": {"n": N, "mirror": deg}`; `items` still lists every copy, unit first.
   - Thin lines inside a solid mark: thin filled `poly` bars. Outline stroke 0.018 by eye (do not fit stroke width). A straight
     white hairline's width is WEIGHED, not fitted: tools/hairline.py on the raw crop (D); note "measured", keep it out of FREE.
7. FIT  `POSE=... python tools/fit.py tools/builders/<file>.py <scan>`  (blurred loss, pose included; start values from
   step 3). n-fold mark: fit the UNIT on the symmetrised scan, verify on the ORIGINAL. Compare two models if two readings.
8. VERIFY with the fitted pose, always: `POSE=<from fit.py>` + verify2.py (line marks) or verify_fill.py (solid marks).
   verify2.py is the fixer's corrected verify.py (the old one loses most of a 1-px mask; p021-03, same spec and pose:
   0.953 old / 0.869 new) - never compare across the two. The default pose search cannot reach off-centre scans.
9. TIDY - after every number the construction ties has been tied in build(), two tools in this order:
   a. `NOISE=<noise_floor> POSE=... python tools/snap.py <builder> <scan> line|fill <param ...>`  lists tidy candidates.
      Name the params. Its verdict "tidy" proves nothing by itself (E6); it only says which values are worth step b.
   b. `NOISE=<noise_floor> POSE=... python tools/interval.py <builder> <scan> line|fill [param ...]`  re-fits everything
      else at each value and prints the indifference interval, h, the chance of a lucky hit and, for each candidate
      inside it, the WORD for the note (A2). Use that word. Adopt a value, re-run step 7, then scan what is left.
   A T2 value (sevenths, eighths, sqrt forms, 2b, 1 - b) is never a rule by nearness alone. `open_end` or `jagged`
   means two numbers stand in for each other or the floor is too coarse: tie one, or decide in the 12x zoom (E4, E5).
10. LINT  `python tools/check_spec.py shapes/pFFF/<id>.json`  must print "ok": true; explain every non-zero count (5-8 grid steps).
11. FINALIZE  `python tools/finalize2.py <id> <builder> line|fill "<POSE>" <scratch>`  (finalize.py with verify2), then LOOK
   at the three screenshots and at the finished frame at 3x at every start/end point. Status stays "pending". LOG.md row.

## C. Rules (each with its reason)
Grid
- Centre dot at (0,0) in step 1, and a dot for every centre (missing on p021-08, -09, -11). If a part's own centre is
  measurably off the origin, dot both and say so in the note (p021-04: crossing 0.03 R off the ring centre, fixer).
- Every shape circle/arc has its guide circle in the grid; every guide is used later. (Unused: p021-05 twice, p021-10.)
- Each note is one plain true sentence that says the RULE, not only the number; no empty notes. (p021-11: 4 empty.)
- Draw a guide only after the things it is built from exist. (p021-03 drew lines to a ring made three steps later.)
- Show a repeated guide once and repeat it with unit + repeat; 20 circles in one frame is unreadable. (p021-12, -05.)
- Guides must fit the viewer box (+-1.22); if a centre lies outside (p021-03, -08) report it. Do not shrink the mark.
- When a tidy construction misses the scan by a hair, keep it and name the leftover: tidy skeleton plus ONE measured gap
  or pen width, both drawn in the grid (p021-10: touching circles 2/3 and 1/3, ink inset 0.025: 0.9578 / 0.250, fixer).
Shape
- No ring, outline or stroke unless the raw zoom proves it. (v1 chrysanthemum ring; F1 at 4 px scored it 1.00.)
- One continuous `path` for chained geometry; closed + fill for solids. Loose arcs that merely touch look open.
- A back row STARTS as the front row turned half a step, clipped at COMPUTED intersections (visible_arcs), no floating
  ends - then test it: p021-12's back lobes sit 0.12, not 0.15, from their axis ("same petal": 15x the loss, fixer).
- Model the front/back order, asymmetric ends and interior lines the 12x zoom shows. "Simplified" is no result (p021-04).
Fitting and scoring
- Tolerance never wider than the stroke. Two-way chamfer + extra/missed for lines; IoU + edge for solids. Nelder-Mead
  needs an explicit initial simplex (fit.py has one); coarse clipping step while fitting.
- IoU is blind to hairlines (p021-08, rho = 1: IoU RISES 0.9556 -> 0.960, loss +71%, coach): judge gaps by loss + zoom.
- Three- and five-fold marks show photo distortion most: one petal fits, the others drift. Report it; do not bend it.
Honesty
- Only numbers from a verifier run; say what is approximate; agents never set status=confirmed. A measured opening says
  "measured" and names the tidy values tried. "Heian Monkan 1936 rule" only for rules in RESEARCH 1.C, else "tangency geometry".

## D. Coach tools (they write nothing in the project except an output file you name)
- tools/check_spec.py [spec ...] — joint gaps, open fills, loose ends, missing guides or dots, guides out of view, empty notes.
- tools/symmetrise.py scan n out [mirror] — mean of the n copies, centre, noise_floor, asym.  tools/snap.py — step 9a.
- tools/interval.py builder scan line|fill [params] — profile of the blurred loss over one number, everything else and
  the pose re-fitted. strict = dloss <= NOISE/2, lenient = dloss <= NOISE, h = half the strict width; chance = share of
  [0.05, 1] within +-h of a candidate of a tier (T0 same opening as another free number, T1 {1/2 1/3 2/3 1/4 3/4 1}, T2
  the rest); a candidate also needs the verifier not worse. env STEP (0.0025), SPAN (0.05), PROFILE=1. ~5 s a point.
- tools/moment_aspect.py — NEW (RESEARCH 3). Raw crop args -> ASPECT from the ink's second moments (already in prep's
  convention), centroid, skew. A .scan.png -> the stretch LEFT in it: a check only, never fed back to prep. INK as in prep.
- tools/hairline.py spec [page [window]] — NEW (RESEARCH 4). Width of each straight white cut in solid ink = lightness summed
  across it / (paper - ink), at G = 1 and 2.2, and its offset from the spec line. Page given = raw pixels (env INK, ASPECT as prep).

## E. Experiments (coach, scratch copies, nothing in the project changed; intervals are [strict], h in R)
1. p021-07 tomoe: Heian Monkan head = R/2 IoU 0.9205 against 0.9738 refitted: fails. 2. Fitting on the symmetrised scan gives
   the same params to 0.001 (p021-08, -10).
3. p021-10 (22:59 builder). Touching discs d = 2/3, r = 1/3: IoU 0.941 / edge 0.45 vs 0.9551 / 0.267. interval.py:
   d [0.673, 0.681], h 0.004, 2/3 outside the lenient band -> skeleton + gap rule of C. Holes rh [0.097, 0.115]: "drawn as 1/10".
4. p021-08. c and rho both free: either profile flat over +-0.05 (they stand in for each other). c tied to 1: rho
   [0.976, 0.996], h 0.010; rho = 1 is lenient-only and edge 0.447 -> 0.508: build R minus ONE measured hairline (0.986).
5. p021-03 (verify2.py). dp [0.524, 0.532], h 0.004: measured 0.529. Notch: (rn = 1/3, dn 1.106) chamfer 0.816; (dn = 2 dp,
   rn 0.289) 0.804; both at once 1.04. The scan pins only dn - rn = 0.77 R: ONE half "drawn as", the other measured.
6. PLACEBO (snap.py, 7 numbers): at least one "tidy" on 3/7 real, 46/140 random, 0/7 after a 0.0137 shift: it proves nothing.
7. p021-07 head radius, the rest refitted: minimum 0.445, strict [0.432, >= 0.455], h >= 0.011; 3/7 lenient-only and T2:
   no rule. p021-06 k (t = 3k, m = k tied): [0.141, 0.153], h 0.006; 1/7 inside by loss but IoU 0.9486 -> 0.9402: measured.
8. Ring inner edge = 5/6? p021-02 [0.827, 0.839] inside; p021-11 [0.816, 0.828] OUTSIDE; p021-04 (old model) says
   nothing. Not shared; name 5/6 BEFORE the next ring. Settings spread (SIG 3 / 4 / 5) is far narrower than h.
11. RESEARCH 3 (2026-12-06), tools/moment_aspect.py: synthetic stretch 1.10 recovered to 1.0011 with ASPECT "rho, theta - 90".
   Own ASPECT, noise_floor then stored-spec IoU / edge: p021-10 .00236 -> .00068, .9564 / .261 -> .9686 / .163 (confirmed: scan
   NOT replaced); p021-06 .00383 -> .00312, .9469 / .376 -> .9526 / .339; p021-03 a draw; p021-12 .0252 -> .0261, worse.
12. RESEARCH 4 (2026-12-06), tools/hairline.py, p021-06. Synthetic w .022 at raw size, noise + JPEG: blurred in light, G=2.2 reads
   .0227 (G=1 .0315); blurred after encoding, G=1 reads .0229 (G=2.2 .0151). Which G? erf on the four sides of the raw crop: sigma
   0.006 R (0.24 raw px; SIG is 0.018), sharpening halo; the control picks G 1.4 BOTH ways: undecided, gap test (p021-10) not run.
   Eight cuts, raw: W .0215 (G=1, sd .0014) .. .0210 (G=2.2, sd .0006), short - long +.001, windows .06-.12 R: .0207-.0228. Control
   WITH an unsharp mask, w .022: encoded world reads .0230 .. .0207 (like the scan: both close, depth 1); light world .033 .. .025.

## F. Known limits
- Scans are 40-80 px photos: about 1 px = 0.025 R. Gaps under 0.03 R and stripe counts are fit-only. Straight white hairlines are
  weighed (E12) and quoted as W(G=1) .. W(G=2.2) - an UPPER bound: sharpening after an optical blur makes both read 15-50% high.
- interval.py thresholds are provisional. Measured h: 0.004-0.006 on clean 4- and 6-fold solid marks, 0.009-0.010 for a hole,
  >= 0.011 on the tomoe. A T1 hit needs h <= 0.004 for chance 0.05: rules come from build() ties, RESEARCH 1.C, or a named value.
- The floor includes misregistration and is an underestimate for 2-fold marks. Where it is large against the loss
  (p021-03, -04, -09: 0.008-0.013) the interval is open or 0.02-0.04 wide and only the verifier guard decides.
- moment_aspect.py: a stretch under 1.01 on a solid scan, or 1.02 on a line / hairline scan, is noise (E11). n >= 3 only
  (never the tomoe), tight crop (ink counts by r^2); it cannot make hand-drawn unequal copies equal (p021-12).
- Chance figures assume a number spread evenly over [0.05, 1] (RESEARCH 2.D). Neither snap.py nor interval.py can see a
  rule that needs a new parameter (the p021-10 gap): look at sums and differences yourself.
- Re-running any builder writes status "pending" and drops fit.* (finalize restores it). Confirmed p021-01, -02, -07 builders end
  in save(): NOSAVE does not stop them, never run or import them. Other confirmed marks: NOSAVE=1 only. FREE must be a real
  assignment. check_spec.py cannot tell whether a guide is used, a note true, or the model right (p021-07: 0.0027 R joint gap).
- hairline.py: tested on p021-06 only; no dark strokes, arcs or gaps between shapes (p021-08, -10). scan.png at G=2.2 reads 13% low.

## Changelog
- 2026-12-05 coach #1, #2: first version; RESEARCH 1, 2 TESTED (E1-E8): check_spec, symmetrise, snap, interval; A2's three words.
- 2026-12-06 coach #3: RESEARCH 3 TESTED (E11): own ASPECT from tools/moment_aspect.py, gated by noise_floor (step 2); A2c ruling.
- 2026-12-06 coach #4: RESEARCH 4 TESTED (E12). ADOPTED: weigh straight white hairlines with NEW tools/hairline.py on the raw
  crop (B6): p021-06 w 0.021-0.023 (0.016-0.018 if the blur was optical) where the fit gave [0.009, 0.034]. NOT adopted: linear-light fitting, "the gaps are
  tone curve" - the scans cannot decide the gamma, so Test 3 was not run. E1, E2, E11 and the older changelog shortened.
