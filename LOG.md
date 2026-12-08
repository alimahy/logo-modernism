# Logo Modernism, Constructed — working log

Tribute project: redraw marks from *Logo Modernism* (Jens Müller, ed. Julius Wiedemann, TASCHEN 2015) as
geometric constructions (grid + shape), animated in `index.html`. One shape at a time; the user confirms each.

## Layout
- `pages/pNNN.jpeg` — the 122 images in the PDF (NNN = PDF image index, NOT the book folio).
- `shapes/p<folio>/p<folio>-<nn>.json` — one spec per mark (grid steps + shape steps, unit circle coords).
  `.scan.png` = normalised crop, `.verify.png` = scan | overlay | clean render.
- `tools/measure_radial.py` — crop → lighting-flatten → ellipse-normalise → symmetry order + radial profile.
- `tools/builders/<id>.py` — the maths for one mark; writes the spec.
- `tools/verify.py` — rasterises the spec, fits scale/tilt, scores precision/recall vs the scan.
- `tools/build_index.py [id key=value …]` — set fields (status=confirmed) and bundle `shapes/shapes.js`.
- `index.html` — viewer. Space play, ←/→ steps, ↑/↓ marks, G grid, S scan, P present. `?t=0..1` deep-link.

## Findings (2026-12-05)
- The PDF is 122 JPEG *photos* of spreads at ~1024×768 (a few 1200×875 flat scans). Marks are 40–80 px wide,
  with page curl, perspective and a hand in frame. Contour tracing gives lumpy outlines at this size →
  the method is **model fitting**: measure a few numbers, rebuild from exact geometry, verify by overlay.
- baidu/Unlimited-SVG: image→SVG model, needs Linux + CUDA BF16 GPU (`.cuda()` hard-coded); this machine is
  Windows + 4 GB RTX 3050. It also emits free SVG, not a construction grid. Not used. (Hosted HF Space exists
  if ever wanted — would mean uploading crops to a third party; ask first.)
- Folio ≠ PDF index: pages/p010 = book p.20–21, p021 = p.43, p045 = p.90–91. Read the folio per image.
- One JPEG gives an OpenCV "bad Huffman code" warning but still decodes; file not yet identified.

## Shapes
| id | book page | mark | method | fit (F1 @4px) | status |
|----|-----------|------|--------|---------------|--------|
| p021-01 | 21 | Chrysanthemum mon, 16 petals | v3: n=16; petal = 2 spokes + top arc (0.25R) + shoulder fillets (0.08R); identical back row at half step, clipped by front shoulders; no ring; rc=0.14 | chamfer 0.53% R, missed 10% (v1 with ring: 0.91%, 21%) | confirmed 2026-12-05 (v3) |
| p021-02 | 21 | Four squares in a ring (yotsume) | ring inner 0.83R; square on its corner inscribed in the inner circle; 45° channels 0.03R; eye dots 0.016R | IoU 0.966, edge 0.24% R | confirmed 2026-12-05 |
| p021-07 | 21 | Two-comma swirl (futatsu-domoe) — user asked for "a hard one" | each comma = one closed path of 5 arcs (back, head, belly, tail-inside, rim); 9 numbers fitted with Nelder-Mead on a blurred comparison | IoU 0.968, edge 0.39% R | confirmed 2026-12-05 |
| p021-03 | 21 | Three notched petals | petal circles touch guide (centre .53, r .47); neighbours cross ON the centre circle (r .359); notch circles r .33 centred 1.10 out | chamfer 0.96% R, extra 6%, missed 13% | pending |
| p021-04 | 21 | Crossed hawk feathers in ring | v2 (fixer): ring .84; feather = round-ended bar, half-width .315, tip circle .50 / quill circle .372 from the crossing (both ends same radius - measured); double-line shaft, quill stub, 2×3 slits per side at 45° to the shaft; white outline .026 under the front feather; back = mirror; crossing .03 R off ring centre; quill-end down-lines NOT drawn | IoU 0.854, edge 0.79% R; blurred loss 0.0287 → 0.0153 (v1: IoU 0.850, edge 1.11) | pending |
| p021-05 | 21 | Seven interlaced circles | all radius 1/2 (grid rewritten by main chat as compass construction) | chamfer 0.52% R, missed 3% | pending |
| p021-06 | 21 | Interlocked bars in a square | square on corner; hairlines at k=.148 and 3k from the mid-lines, w .022; 4-fold | IoU 0.943, edge 0.44% R | pending |
| p021-08 | 21 | Four-point star in a disc | four lenses = disc ∩ circles r .985 centred on corners (1,1) of the square around the disc | IoU 0.956, edge 0.49% R | pending |
| p021-09 | 21 | Hemp-leaf star in ring | ring .89; regular hexagram tips .835, inner corners tips/√3; 24 thin bars w .02 | edge 0.54% R (IoU 0.72 is meaningless for hairlines) | pending |
| p021-10 | 21 | Seven pierced discs | v2 (fixer): guide-circle units; diameter stepped in three → pitch 2/3 → stepped round six → seven touching 1/3 circles → discs drawn in by half the measured hairline (g .025); holes 1/10 | IoU 0.958, edge 0.25% R (v1 0.954 / 0.28) | pending |
| p021-11 | 21 | Frame and cross in ring | ring .82; bars between squares .475/.65, half-length .445; cross half-width .085; broken ring .27–.445, channel .03 | IoU 0.937, edge 0.38% R | pending |
| p021-12 | 21 | Cherry blossom | v2 (fixer): scan re-normalised (ASPECT 1.04,110); petal = one closed path: foot on centre circle (rc .15) – straight side – shoulder arc (rs .75) – lobe arc (rb .18, touching guide, .15 off axis) – notch – mirror; back row = same lobe circles .12 off axis, ends on computed intersections; fitted on the average of the five petals | verify2: chamfer 0.97% R, extra 14%, missed 21% (v1 on the same new scan: 1.02 / 15% / 23%; on its old scan 1.25 / 20% / 28%) — petals of the print are not equal copies | pending (approximate) |
| p022-01 | 22 | Pelikan family crest, 1873 (first mark of pages/p011.jpeg = book pp.22–23) | NOT BUILT: an engraved coat of arms ~65 px wide; no geometry to recover, any construction would be invented | — | skipped |
| p025-01 | 25 | Bass brewery: red triangle over the script word "Bass" (pages/p012.jpeg, caption 10) | NOT BUILT: more than half the mark is a brush-script wordmark; the triangle alone would be a simplified stand-in | — | skipped |
| p025-02 | 25 | Bauhaus signet, Schlemmer 1922 (pages/p012.jpeg, caption 11, crop 636,328–876,570) | ring (weight .019) + nine rectangles; top of long bar and foot of neck cut by the ring's inner circle; 6 measured numbers (fixer 2026-12-06; was 7), 10 "drawn as" ties (eye 5/16 and centred on the 3/16 mark left of the axis, one 3/16 opening used four times, bar = eye/6, neck = 3/4 eye and as tall as wide, mouth = half bar, chin = 1.5 ring weights); no common module found | verify_fill IoU 0.9227, edge 0.078% R (pose 0.998,-1.15,0,-0.1); loss 0.00260 with 7 free numbers vs 0.00257 with 23 | pending |

## Lessons
- Flatten lighting (divide by a wide blur) before thresholding; raw threshold fails on the page-curl gradient.
- Fit an ellipse to the convex hull and affine-warp to a circle — removes most of the photo perspective.
- The hull radius is the *outer edge* of the stroke; the construction circle is the centreline (≈0.975 here).
- SVG: `vector-effect:non-scaling-stroke` breaks `pathLength` draw-on animation (dashes become screen px).
- Headless Chrome doesn't advance rAF for screenshots → use `?t=` to capture a given moment.

## Review 1 (user, 2026-12-05) — v1 rejected
- User: line ends looked open, the outer circle "broke" at the top, and **the original has no outer circle**.
- Cause: I assumed a ring + semicircular tips. The loose check (F1 within 4 px) scored 1.00 for a wrong model:
  at 70 px, ink between the tips reads the same whether it is a ring or back-petal tops.
- Fix: stricter metric (two-way chamfer in % of R + "extra"/"missed" shares), raw-pixel Lanczos zoom of the edge
  before modelling, petals as ONE continuous `path` item (spoke–fillet–arc–fillet–spoke) so joints cannot gap.

## Lessons from review 1
- Never accept a tolerance wider than the stroke. Compare at least two candidate models with the chamfer score.
- Zoom the raw pixels (12–14×, Lanczos) on the *edge* of the mark before choosing a model; the silhouette decides.
- Don't draw a guide as part of the shape unless the scan proves it. Guides belong to the grid only.
- One-directional distance fits are degenerate (pose runs to the bound); fit pose with the two-way score.
- The score is nearly flat across shoulder radius 0.03–0.08; the eye (triangle size in the zoom) broke the tie → 0.08.
- Chained geometry goes in a `path` item; loose arcs that merely *touch* look open mid-animation.

## Review 2 (user, 2026-12-05)
- User: centre circle had a small gap at 12 o'clock in the finished drawing.
- Cause: draw-on animation leaves `stroke-dasharray: 1 1` on a `pathLength=1` path; rounding leaves a hairline gap
  where a closed path starts/ends. Fix: drop the dasharray once a stroke is complete, and close circles with `Z`.
- Lesson: check the *finished* frame at 3× device scale at every start/end point of a closed path, not just the overlay.

## Filled marks (added with p021-02)
- Spec: items carry `fill: ink | paper`, painted in order (paper = knock-out). `poly` item added. `tools/verify_fill.py` scores IoU + outline distance.
- Lighting flatten must not treat solid ink as background: pass a paper-max window as 7th arg to measure_radial.py
  (301 worked). Without it the middle of a solid mark reads grey and IoU drops to 0.80 for a correct model.
- Viewer: outline draws, fill floods, helper stroke vanishes (so the fill is exact); grid rides on top of solid marks.
- Look for the tidy relation first (here: square corners ON the inner circle, 0.83 = 0.83) - the sweep confirmed it.

## Free-form arc marks (added with p021-07)
- Normalising: for solid marks whose silhouette has notches, fit the hull ellipse at INK=0.5 (not 0.8); the soft
  halo skewed the ellipse to 77.6×87 (should be ~77×79) and squashed the mark.
- Draw a 0.2R coordinate grid over the normalised scan and READ points off it before modelling. Paper reasoning about
  "which circle" went wrong three times (lune of two circles; one belly circle) until the grid showed two different radii.
- IoU with a hard threshold ignores hairlines: the optimiser closed them (IoU still 0.966!). Compare a BLURRED render
  (sigma≈4 px at 512) against scan darkness instead; then hairline width becomes fittable.
- Model = closed `path` of arcs with tangent joins where the scan is smooth, intersections where it is pointed.
  scipy Nelder-Mead from hand-read starting values converges in seconds. Round the result, rebuild, re-verify.
- Spec/viewer: arcs may be `ccw` (a1 < a0); `path` may be `closed` + `fill`.
- Honest limit: fitted decimals, not designer's ratios. If a tidy relation is within noise, prefer it and say so.

## Review 3 (user, 2026-12-05) — the GRID must be a real construction
- p021-05: shape right, grid rejected (outer circle, spokes, half ring did not show how the mark is made).
- Rule from now on: the grid is something a designer could follow with compass and ruler. Every circle/arc of the final
  shape has its guide circle AND its centre dot in the grid; show how centres and key points are found (step-offs,
  tangencies, intersections); 5-8 steps; each note states the rule in one plain sentence.

## Batch of 10 (fork, 2026-12-05) — tools and lessons
- New tools: `tools/prep.py` (crop+normalise+coordinate-grid view), `tools/fit.py` (generic Nelder-Mead: builder exposes
  PARAMS, FREE, build(p); blurred loss; fits pose too; prints POSE), `tools/finalize.py` (build, verify with POSE, store fit,
  bundle, 3 viewer screenshots). verify*.py accept `POSE=s,tilt,dx,dy`. geom.py: cc2/cc_near, seg, rot_item, ray_circle,
  visible_arcs (clip a back shape by front polygons), finish().
- Non-round silhouettes (3, 6, 10, 12): the hull-ellipse is meaningless; use `ASPECT="ratio,angle"` borrowed from a
  neighbouring round mark (p.21: ~1.03–1.045 at 115–150°) and min-enclosing circle.
- Nelder-Mead needs an explicit initial simplex (default step on a 0 value is 0.00025 → pose shift never moved).
- Do NOT fit stroke width with an amplitude-free loss: it shrinks to half. Set outline stroke by eye (0.018).
- Thin lines inside a SOLID mark: draw them as thin filled bars (`poly` + ink); the viewer's stroke is only a helper for fills.
- After fitting, look for tidy relations and adopt them if the loss barely moves (m3: petals cross on the centre circle;
  m6: outer lines = 3 × inner; m8: corner circles centred exactly on the square's corners; m10: disc r = 1 − pitch).
- Pure-python visibility clipping inside the loss makes a fit take minutes; use a coarse step while fitting.
- Photo distortion differs per mark; three-/five-fold marks (3, 12) show it most: one petal fits, the others drift.
- Illustrative engravings (p.22 Pelikan crests) are out of scope for compass-and-ruler reconstruction at this resolution.

## Unit + repeat (user's idea, 2026-12-05)
- Steps can declare `unit` + `repeat {n, mirror}`: the viewer draws one unit, flips it, spins copies into place. `items` still
  lists all copies so verifiers are untouched. Applied to p021-01 (petals, spokes) and p021-02 (squares, eyes); scores unchanged.
- Rotation fan-out checked in screenshots; the mirror flip path is written but not yet exercised by any mark.

## Next (after confirmation)
- Remaining 11 mon on p.21, then a page-cropping pass (component clustering, captions dropped) with folio index.
- Extend spec/viewer for filled shapes (closed paths) — most of the book is solid black marks.

## Fixer pass on the user's three rejections (2026-12-05) — lessons
- tools/verify.py draws its mask with colour 1 + LINE_AA: partly covered pixels round to 0, so most of a 1-px line is missing
  (p021-12: 1328 mask pixels for the whole flower). `chamfer`/`missed` are inflated and change with the pose by chance
  (same spec: 4.5 at one pose, 2.1 at another). Use tools/verify2.py (same metrics, mask at 255 then thresholded; wider scale
  search) and tools/finalize2.py for line marks. Old line-mark scores in this table were made with verify.py.
- Irregular hand-drawn marks (p021-12): turn each repeat upright on ITS OWN landmark (the notch), mirror, average - the mean
  petal is sharp and a 5-6 number model fits it in seconds. Averaging at ideal 72° steps smears it. Then place at ideal steps
  and report the drift instead of bending the model.
- Normalising a non-round mark: maximise n-fold self-similarity over ASPECT (ratio, angle) but stay inside what round marks on
  the same page show; p021-12 went from borrowed 1.03@145 to 1.04@110 (its own hull ellipse says 1.03@115).
- A feature list from looking (p021-04: "squarish tips, narrow quill ends") can be wrong: turn the feather horizontal and print
  the width every 0.04 R. Both ends were half circles of one radius; the asymmetry was position along the shaft.
- Slits/hairlines inside a solid: find them with brightness profiles along lines parallel to the shaft (peaks = slits, the
  offset between two profile lines gives their angle), then draw thin paper polys ending on the computed outline.
- Viewer mirror (`repeat.mirror`) flips about a line through the ORIGIN. If the mark's mirror axis is off-centre, put the
  spec origin on that axis and move the ring instead (p021-04); the stored fit.shift carries the offset.
- Re-basing units changes nothing but fit.scale (p021-10): "hull = guide − g/2" turned a fitted 0.675 into 2/3 exactly.


## PAUSED by the user 2026-12-06 ~00:13
All agents stopped mid-run and both timers cancelled. On resume: re-create the two timers (operator cycle every 5 min, see
agents/operator.md; research run every 30 min), run `python tools/crew_state.py`, and restart from its output.
Interrupted work (check before trusting): fixer on p021-03/-05/-06/-08/-09/-11 (some builders edited, reviews may not be
updated); coach on research block 3 (METHOD.md may be untouched); researcher block 4 (may be unwritten); builder on the first
mark of pages/p012.jpeg (may have left a partial builder and no spec).

## STOPPED by the user 2026-12-06 ~02:40
All agents stopped again (fixer on eight page-21 marks, coach on block 3, builder on the first new mark) and both timers
cancelled. Nothing restarts by itself. Same resume steps as the pause note above; check interrupted builders before trusting.

## Spread pages/p012.jpeg = book pp. 24–25 (builder, 2026-12-06) — mark list, written before building
Folio read from the image: "25" printed sideways at the bottom right of the right page; the left folio is under the reader's
thumb (illegible, 24 by sequence). Left page = running text, no marks. Right page, top to bottom (caption numbers 10, 11):
1. p025-01 — Bass brewery, red triangle over the script word "Bass" (caption 10, c. 1875).
2. p025-02 — Bauhaus Weimar signet, Oskar Schlemmer 1922: profile of bars and squares in a thin circle (caption 11).

### Skipped marks
- p025-01 Bass: more than half of the mark is a brush-script wordmark (lettering, no compass-and-ruler construction); the
  triangle alone would be a "simplified stand-in". Not built. Judgment call - the user may ask for the triangle on its own.

Built: p025-02 (pdf image p012, folio 25, index 2), pending. The spread is finished; the next run starts with the first mark of
pages/p013.jpeg (read its folios first).

### Lessons from p025-02 (the first mark that is LARGE in the photo: 216 px, 1 px = 0.009 R)
- tools/fit.py fills with LINE_AA, which paints ~0.65 px beyond every filled edge: on this mark every solid came out 0.006 R too
  thin (bar 0.046 fitted against 0.054 by edge profile). New tools/fit_ss.py (4x supersampled, same contract) and
  tools/interval_ss.py (interval.py run with that renderer). Measured on this mark only; the scan is always 512 px, so the same ~0.006 R per width is to be expected on other solid marks (not checked).
- Hairlines next to solids: the default SIG=4 compares a blurred model with the unblurred scan and trades ring width against
  amplitude (ring 0.0235 fitted, 0.018 by edge profile; 68 % of the loss sat on the ring). Use SIG=1.5.
- No symmetry -> no symmetrise.py floor (n=1 prints 0; the ring alone rotated in 16 gives 0.004, larger than the whole loss -
  misregistration, useless). Floor used: loss of the rigid model minus loss when each group of parts gets its own tilt + shear
  (0.00257 - 0.00248 = 0.0001). With it interval half-widths are 0.002-0.005 R for bar edges, 0.0006 for the ring weight.
- The loss does not see the ENDS of hairlines (open intervals): read them off a half-level profile along the line in the
  de-rotated scan instead.
- verify_fill's IoU moves by 0.01-0.02 with 0.05 deg / 0.3 px of pose on a mark with a 4 px ring: compare models at each one's
  best pose from a small search, never at one shared pose.
- A rectilinear mark has ~20 independent edges; with no module (18 final edge positions, origin on the axes, u 0.03-0.13 R: rms
  0.727 of random against 0.734 for 40 random sets) "at most two measured openings" cannot be met
  honestly. Seven stayed measured. Relations found after the fit were adopted only as "drawn as" and only when all of them
  together cost less than the floor (here +0.00003). interval.py's candidate list cannot test such ties, so its rule (dloss <=
  NOISE/2, verifier not worse) was applied by hand with fit_ss.py refits. Tidy openings get their own grid step (radius halved
  four times -> sixteenths; the eye side in eighths and sixths) so the notes can point at a mark instead of a fraction.
- The shared scratchpad is used by several agents at once: finalize2.py's shot.png was overwritten mid-run by another agent's
  screenshot (a hexagram appeared in the p025-02 strip). Give finalize a private shots folder.

## Fixer pass 2026-12-06 (grid labels and tidy values; one line per mark)
- p021-04: p021-04 feathers: labels only. Slits = one start (0.075, measured) + one step (drawn as 1/12); ring 5/6, end radius 5/16, quill 3/8, tip 1/2, stub 4/5 all 'drawn as'; four measured openings left (crossing offset .030, gap .026, hairline pen .015, slit start .075). verify_fill IoU 0.8553 / edge 0.764 (was 0.8536 / 0.788). Lesson: on a 2-fold mark the noise floor is as big as the loss - interval.py is open-ended for small features; only the verifier guard decides.
- p021-12: p021-12 cherry blossom: labels only. Lobe offset tied to the centre circle (same opening, 0.15); shoulder radius 'drawn as 3/4'; back-row offset 'drawn as 1/8' (was .120); five measured openings stated (centre .15, lobe .18, shoulder angle 8.7 deg, stamen ring .27, head .03); psi = 0 and 'centre on the 3/4 level' tested, worse. verify2 chamfer 0.976 / extra 0.141 / missed 0.207 (was 0.970 / 0.135 / 0.207 - the 1/8).
- p021-05: p021-05 seven circles: unused outer circle/spokes and hexagon steps gone (earlier fixer), compass step-around kept, 5 grid steps, unit + repeat; no measured number at all (the radius is the unit). verify2 chamfer 0.431 / missed 0.015 (verify.py 0.528 / 0.036 as in the review).
- p021-08: p021-08 star in disc: tangent square constructed (c = 1 tied), quarter-arc guides inside the view, centre dot, 5 grid steps; one measured number, the hairline 0.028 R (corner radius 1 - g/2 = 0.986; interval [0.008, 0.049]). verify_fill IoU 0.9584 / edge 0.454 (default pose 0.9584 / 0.486; review 0.9579 / 0.491).
- p021-06: p021-06 interlocked square: k = 0.147 measured, stepped three times (3k and the cut ends tied); cuts described by the lines they lie on; hairline 0.022 = second measured. Scan re-prepped with the mark's own ASPECT 1.048,125 (moment_aspect.py): noise floor .003825 -> .003122, verify_fill 0.9474 / 0.388 -> 0.9520 / 0.355, k unchanged.
- p021-09: p021-09 hemp star: radius stepped in six (tips 'drawn as 5/6'), last sixth in three (ring edge 'drawn as 8/9'; interval [0.863, 0.907] also holds 7/8, the tool's own pick - the scan cannot tell them apart), tips by compass step-around, diameters as guides; one measured number, pen width 0.02. verify_fill IoU 0.7377 / edge 0.508. Lesson: on hairline marks the interval guard's IoU term rewards any thicker line - judge tidy ring edges by loss + edge, and say which tidy value was named in advance.
- p021-11: p021-11 frame and cross: one module u = 0.089 (measured, interval +-0.0003) and one channel g = 0.027 (measured) replace eight fitted numbers; ring edge = 1 - 2u = 0.822, NOT 5/6. verify_fill 0.9422 / 0.343 (default pose 0.945 / 0.349; review's old spec 0.9431 / 0.355). The reviewer's better-scoring set = u .09 + two different gaps = a third measured number; not adopted, said in fix_notes.
- p021-03: p021-03 three petals: crop tightened (the 'caption dot' was mark 6's corner) + ASPECT 1.048,125; dp 0.529 the one measured opening; notch centre = the same opening stepped again (drawn as 2 dp), notch radius drawn as 3/10; guides inside the view, unit + repeat. verify2 chamfer 0.691 / extra 0.064 / missed 0.103 (old spec, old scan, verify2: 0.869 / 0.063 / 0.113). Lesson: when two numbers stand in for each other (open interval), tie one to a compass step first - the other then gets a closed interval and a word.
- p025-02: p025-02 Bauhaus signet: labels and grid only. Eye square drawn centred on the 3/16 mark left of the axis (right side 1/32, was measured .0293; loss +0.000012, floor/2 0.00005) -> six measured openings (ring weight .0186, eye top .662, foot line .226, lower bar edge .111 and width .088, chin end .262), each naming the tidy value tried; step 2 renamed 'A ruler on the axis' and says the marks are no proven module; sixths moved to the long-bar step, eighths to the neck step; unused 6/16, 7/16 ticks gone. verify_fill at the stored pose 0.9227 / 0.078 (was 0.9221 / 0.078). Lesson: fit_ss prints the loss to 5 places and one Nelder-Mead run wanders by 0.001-0.003 R at the same printed loss - to judge a tie against a floor of 0.00005, print 7 places, restart once, and keep the stored values when the refit gains less than the floor (the refit moved a hairline end the loss cannot see). Second lesson: a tie can pass the loss by pushing ANOTHER measured number out of its own interval (bar = 5 ring weights passed only with the ring at .0179, interval .0186 +- .0006): check where the other numbers went before calling it tidy.

## 2026-12-06 fixer pilot (DESIGN-RULES): p035-06 AT&T globe rebuilt as tangent arcs
- New tool tools/arcfit.py (fewest tangent arcs + lines per closed outline; CLI + import; read its Pitfalls). New builder
  tools/builders/p035_06_att_globe.py (builds AND scores the spec; p035_flat_studies.py and logs/builderD_run_f.py now skip index 6).
- p035-06: 5 traced polygons / 143 points (IoU 0.975, edge 0.07 vs its own mask) -> 5 closed paths of 28 arcs from 46 measured numbers
  (IoU 0.921, edge 0.38, fixed pose). Each band edge = flat arc + tangent curl; ends on the frame circle. Status pending.
- Finding: the ten band edges cross the centre line at sin(k x 12 deg), k = -3..6, all within 0.033 R (1 photo px = 0.032 R; mean 0.012);
  equal pitch, 10 / 11.25 / 15 deg, k/7, k/8, k/12, k/16 and golden cuts are all worse. Shown in the grid as a reading only:
  with the edges ON the latitudes the score is 0.860, outside the guard. Six-number kits (quarters, thirds, module 10, root-2,
  root-3, golden) score 0.74-0.78 and a sevenths control 0.75: at 62 photo px the scan cannot tell the systems apart.
- Lesson: the DESIGN-RULES guard (IoU -0.01) is finer than the photo on small marks: a mean edge shift of 0.012 R (0.4 photo px)
  already costs 0.06 IoU on thin bands. Judge a proportion by "features within 1 PHOTO pixel" and report the guard separately.
- Lesson: out-of-view centres (flat arcs, R 1.5-2.3) are drawn as clipped grid arcs; check_spec reports out_of_view 4 (curl circles
  reaching past +-1.22) - told to the main chat.
- Correction to the block above (same day): the 12-degree reading is NOT in the spec's grid (a guide the ink does not use); it is in
  the first grid note, params and the builder (SHOW_LATITUDES=1 adds the two steps). It beats the controls on the MEAN (0.012 R;
  k/16 0.020, 11.25 deg 0.027, golden cuts 0.025); k/16 has a smaller worst case (0.031 vs 0.033). Free phase: 11.6-12.6 deg all stay
  within one photo pixel (0.0325 R). Final spec: 5 steps, 53 items, 28 arcs. arcfit at 1 frame px scores 0.964 / 0.13 (52 pieces).
  Rule conflict logged in reviews/method-issues.md.

## STOPPED by the user 2026-12-06 (afternoon)
All agents stopped, no timers running. State: 69 marks bundled. Design-rules rebuild (agents/DESIGN-RULES.md): fixer1 done
(p026-01..04), fixer3 done (p026-10,-12,-14,-15), fixer2 INTERRUPTED (p026-05,-06,-07, p025-01: see logs/stats-fixer2.jsonl
for what finished), fixerRio INTERRUPTED (p035-03 from sources/p035/rio2016.svg), fixerWeb INTERRUPTED (p035-06 AT&T, then
-02 DC, -05 Thomas Cook from sources/p035). Research timer off (default DNS broken; see sources/README.md for the curl route).
Open decisions are listed in ANALYSIS.md section 7.
