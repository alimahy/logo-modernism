# ANALYSIS — 68 marks in, what we learned and how to do the rest faster
Analyst, 2026-12-06. Sources: logs/stats-builder*.jsonl, logs/builder*.md, reviews/*.json, LOG.md, METHOD.md, RESEARCH.md
(blocks 1–6), the tools, all 68 specs, and my own read-only measurements (re-run verifiers, counts per spec, a count of
marks on every page image).

**The short version**
- Drawing a mark was never the slow part. The first twelve were on disk about 70 minutes after the pages were extracted.
  The following hours went into review, fixing, wording of numbers and tool-building on those same twelve marks.
- The fast batch made 55 marks with about 155 tool calls. But 39 of them came from three generators, and of the 16
  one-off marks only 4 got a real construction; the other 12 are traces or part-traces.
- The rest of the book is not like the pages done so far. It is 105 photos holding roughly 2,600 marks (my estimate,
  range 2,300–3,000), nearly all one-off marks on catalogue pages of 30–50 per spread.
- So the evidence for the rate that matters most (a fast, honest construction of a one-off mark) rests on 4 marks.
  Run one catalogue spread as a pilot before planning the whole book.

Words used below. **IoU** = how much the drawing and the scan overlap (1.00 = identical silhouettes). **Edge** = average gap
between the two outlines, in % of the mark's radius R. **Trace** = an outline copied from the scan's pixels, no construction.
**Tool call** = one action by an agent (run a script, read a file, look at an image); the counts are self-reported by the
builders and each counted a little differently. `pages/pNNN.jpeg` is a photo file; `p026-08` is a mark on book page 26.

---
## 1. What was built

| kind | marks | which | how made | tool calls per mark | IoU (min – median – max) | what the score tests |
|---|---|---|---|---|---|---|
| Geometric construction, slow loop | 13 | p021-01…12, p025-02 | compass-and-ruler grid, numbers fitted then tied | not logged (section 2) | 0.74 – 0.95 – 0.97 (8 solid marks; 3 line marks store a line score; p021-01, -02 store none) | **real test** |
| Geometric construction, fast | 4 | p026-08, -09*, -11, -13 | same idea, one fit pass | 3–5 (+1.3 shared) | 0.88 – 0.93 – 0.95 | **real test** |
| Parametric family (one generator, many marks) | 33 | p031-01…13 dots, p032-01…20 H forms | one script, a few numbers per variant | 14–17 for the first, 1 for each further | dots 0.77 – 0.83 – 0.85; H 0.80 – 0.89 – 0.90 | **partly given** |
| Hybrid (real circles/lines + traced rest) | 8 | p025-01, p026-01, -02, -04, -05, -07, -14, p035-04 | fitted ring/disc/rhombus, the rest traced | 3–8 | 0.87 – 0.97 – 0.98 | mostly **circular** |
| Traced | 10 | p026-03, -06, -10, -12, -15, p035-01, -02, -03, -05, -06 | outline copied from the scan | 1–6 | 0.93 – 0.97 – 0.996 | **circular** |
| **Total** | **68** | | | | | |

\* The stats file calls p026-09 "parametric" (a module lattice); it is one mark, so it is counted with the constructions.

Three kinds of score, said plainly:
- **Real test (17 marks).** The drawing is made from a few numbers and compared with a scan that knows nothing of the
  drawing. A good score means something.
- **Partly given (33 marks).** The H scans were stretched onto the frame the generator assumes, so outer size and centre
  are given and only the inside (bar weights, stubs) is tested. The dot scans were mapped through the lattice fitted to
  the same dots, so the score tests dot size and that no dot is missing or extra, not dot position. Red and black both
  count as ink: colour is not tested.
- **Circular (18 marks).** A trace is scored against the scan it was copied from. The number only says how much the
  simplification moved the outline. p026-01 and p026-06 are a small exception: their score does test mirror / half-turn
  symmetry.

Note the order: traces score highest (0.97), real constructions lower (0.93–0.95), families lowest (0.83–0.89).
**The less a mark was really tested, the better its score looks.** IoU cannot be used to rank the 68.

Housekeeping found on the way:
- All 12 page-21 specs say `confirmed`, while LOG.md's table lists p021-03…12 as pending. I did not resolve this.
- p029-01 (the Biennale "333" poster) was not in shapes/ or in the stats when I read them (builderC still working).
- I re-ran the solid-mark verifier on all 63 marks that store an IoU: all reproduce; four drift by 0.002 IoU or less
  (p021-06, p026-04, -09, -13). p035-04 reproduces only against its own target `p035-04.flat.png`. The run took about 40 s.

---
## 2. What each kind cost, and why

### Fast batch (55 marks, four builders at once)
| builder | marks | tool calls (self-reported) | per mark | wall-clock by file times |
|---|---|---|---|---|
| A — p.26 left + middle column | 7 one-offs | 38 | 5.4 | brief 12:58 → last stat 13:16 |
| B — p.26 middle + right column, Bass | 9 one-offs | 32 + ~12 shared = 44 | 4.9 | → 13:11 |
| C — p.31 dot family | 13 (one generator) | 26 | 2.0 | → 13:06 |
| D — p.32 H family + p.35 colour logos | 26 (two generators) | 36 + 11 = 47 | 1.8 | → 13:12 |
| **all** | **55** | **~155** | **2.8** | **~18 min, about 70 agent-minutes** |

The 2.8 average flatters the method. Split it:
- **39 marks from three generators: ~73 calls, 1.9 each.** The first mark of a family cost 14–17 calls, each further 1.
- **16 one-off marks: ~82 calls, 5.1 each.** Of these, 4 are constructions, 7 hybrids, 5 traces.

Where the calls went, from the builders' own "slow part" notes:
| what | cost | note |
|---|---|---|
| Reading docs, looking at the spread, writing a shared helper | ~12 calls per builder, once | B counted it separately; the others folded it into the first mark |
| Finding the photo's distortion (stretch, shear, page bend) | the named "slow part" for A, B and D | each builder solved it alone, differently |
| Making a usable scan of a coloured mark | 6 calls for six logos (D), a workaround for Bass (B), a custom route for the dots (C) | prep.py only reads darkness |
| Understanding a family's scheme (module, stub rule, lattice) | 14–17 calls, then free | where the big saving is |
| Drawing + scoring a one-off once the scan is good | 3–4 calls | "nothing slow" in 10 of 16 notes |
| Interval tests, review, fixing | 0 | switched off for the batch |

### Slow loop (13 marks)
No tool calls were logged for the slow loop, so its cost is rebuilt from file times and the review files. Estimates are marked.
| stage | when | what happened |
|---|---|---|
| First build of 12 marks | 12-05 21:45 → 22:54 | all 12 specs on disk about 70 min after page extraction, base tools included: **~6 min per mark** |
| Review / fix / coach loop | 22:58 → 00:13, on to 02:40, then 12-06 12:14 → 12:57 | **20 review rounds on 9 marks, 63 fix instructions** (4–7 per round); plus 1 round and 10 instructions on p025-02 |
| Coach and research alongside | same hours | 4 rewrites of METHOD.md, 12 numbered experiments, 5 research blocks (604 lines), about a dozen new tools, about 30 saved interval-test runs |

- Active time after the first build: about 3–4.5 hours with 4–6 agents running (builder, reviewer, fixer, coach,
  researcher, operator). **Estimate: 12–25 agent-hours for 10 marks, about 1–2.5 agent-hours per mark**, against about
  1–3 agent-minutes per mark in the batch.
- What those hours bought in match score — almost nothing:

| mark | before → after the loop | where the change came from |
|---|---|---|
| p021-10 | IoU 0.954 → 0.958 | re-based on thirds, after the **user's** question |
| p021-08 | 0.9579 → 0.9584 | — |
| p021-11 | 0.9431 → 0.9422 | (eight fitted numbers became two) |
| p021-06 | 0.947 → 0.952 | re-normalised scan, not the model |
| p021-03 | line error 0.87 → 0.69 % R | tighter crop + re-normalised scan |
| p021-04 | 0.850 → 0.855, edge 1.11 → 0.76 | rebuilt after the **user's** note |
| p021-12 | line error 1.02 → 0.97 | rebuilt after the **user's** note |

- What they did buy: grids a designer can follow, fewer loose numbers (p021-11: 8 → 2; p021-10: everything on one guide
  circle), and honest wording ("rule" / "drawn as" / "measured"). That is real value, but it is explanation quality.
- The changes that visibly improved a drawing or its grid (feathers, cherry blossom, seven circles, seven discs) all
  started from the user looking for a minute (reviews/user-notes.md), not from the agent review rounds.

---
## 3. What paid off and what did not (value for effort, best first)

| # | tool or method | cost | what it gave | verdict |
|---|---|---|---|---|
| 1 | **Family generator** (p032_h_family.py, p031_hexdots.py) | 14–17 calls once | 33 marks, 1 call each after the first; one measured number per family | Best by far — but families are rare in the rest of the book |
| 2 | **One run script for a whole page** (logs/builderD_run_h.py: rectify, build, verify, check, bundle 20 marks) | ~15 lines | removes per-mark handling completely | Make it the standard |
| 3 | **Survey / contact sheets** (builderA_lib survey mode, D's mask sheet, C's colour sheet) | 1 call | "the one check that mattered" (C); catches wrong blobs and thresholds | Keep; do it first, not after |
| 4 | **The user's one-minute look** | 1 minute | the source of every real redraw on p.21 | Highest value per minute in the project |
| 5 | **Direction-snapped trace** (builderB_common.snap_trace): print the ruling offsets, find the common module | 3 calls per mark | showed the 11×11 module of p026-09 "in one look"; the structure of p026-08 | Good as a way to *see* structure; weak as a final drawing |
| 6 | **Mirror / half-turn mean, keep one half** (builderA_lib) | few lines | halves the numbers, makes the trace symmetric, gives the only real test a trace can have | Keep; needs viewer mirror support |
| 7 | **Corner rectify for rectangles** (builderD_rectify.py) | 42 lines | made the H family measurable at all | Keep until page-level rectify exists |
| 8 | **Tying numbers in the builder** (one relation removes several numbers) | thinking, no tool | p021-11: 8 → 2 numbers; p021-10 thirds | High value, cheap |
| 9 | check_spec.py lint, verify_fill / verify2 | seconds | catches open outlines, missing dots; the score | Keep; run for all marks at once |
| 10 | Plain trace (tools/trace.py, 22 lines) | 1 call | any mark "done" in a minute | Cheap, but a copy, not a construction: 27–318 outline points per mark |
| 11 | Own-ASPECT from ink moments (research 3) | a tool + a gate test | won on 2 marks, draw on 1, lost on 1 | Marginal; page-level rectify would replace it |
| 12 | Interval tests + snap (research 2) | ~5 s per point, many runs per number | mostly one answer: "the scan cannot tell" (1 px = 0.025 R). The placebo run found "tidy" values in 46 of 140 random numbers | The *wording rule* is worth keeping; running the tool on every number is not |
| 13 | Agent review → fix rounds | 20 rounds, 63 instructions | labels and grids better; scores unchanged | Too heavy as a default; use on a sample |
| 14 | Hairline weighing (research 4) | a tool, a long experiment | one mark (p021-06); the gamma question stayed open | Little |
| 15 | Mon drafting sources (research 1) | long read | the step-off vocabulary for grids; its one hard rule failed on the tomoe (0.92 vs 0.97) | Useful for p.21 only |
| 16 | Symmetry-order theory (research 5) | long read, no tool yet | nothing so far | Untested; item 6 already does the practical part |
| 17 | Page as a tilted flat plane (research 6) | long read, no tool yet | explains the two builders' different numbers on p.26 on paper | **Untested**, but aimed at the batch's biggest cost — test it first (section 6) |

Candid summary: the research and coaching produced careful, honest method for one page of Japanese crests photographed at
40–80 pixels. Much of it measures things the photo cannot resolve. The batch's plain helpers gave more per hour.

---
## 4. What should have been done differently from the start (most important first)

1. **Survey the whole book before building anything.** One contact sheet per spread would have shown on day one that
   pages 21–35 are the essay section (crests, 1920s pictorial marks, two families, colour logos) and the other ~100
   images are mostly catalogue grids of one-off marks. The method was tuned for many hours on the least typical page.
2. **Ask for a better source first.** Marks are 40–80 px wide; one pixel is 0.025 R. Hairlines, small gaps, stripe counts
   and most "is it 1/3 or 0.34" questions are below that. A few images (pages/p050.jpeg, p086.jpeg) are flat 1200×875
   scans with far larger marks. A proper scan of the book would do more than every tool written so far.
3. **Flatten each page once, then crop.** Every builder met the same shear and stretch and solved it per mark in a
   different way (A's first note: "Rectify the whole page once"). It is why scans on p.26 are inconsistent.
4. **Decide the quality levels up front** (construction / part-construction / honest trace) and store the level in the
   spec. The slow loop assumed everything must reach the top level; the batch assumed nothing must.
5. **Separate "is the drawing right" from "are the labels right".** The first needs a human glance or one overlay; the
   second took 63 fix instructions. Do labels with a template and a lint, not review rounds.
6. **Batch tools from day one.** Verify, lint and bundle all marks in one command (40 s for 63 marks). The slow-loop
   tools handle one mark and need a hand-typed pose.
7. **Log cost from the first mark.** The slow loop has no tool-call or time record, so its cost can only be estimated.
8. **Count the ink blobs against what the eye sees before fitting** (A, p026-05) and **fit the simple model first,
   trace only if it scores badly** (B, p026-08).
9. **Put the missing format pieces in before a batch**: ellipse, colour, mirror, a mask to overlay. Four builders worked
   around the same gaps.
10. **Private scratch folder and private output names for every agent.** Two screenshots were overwritten by another
    agent in the slow loop.

---
## 5. Quality debt in the fast batch

| debt | where | why it matters |
|---|---|---|
| **Two distortion recipes on one page** | p.26. Builder A: stretch 1.069 (left column), 1.052 (middle column), plus a per-mark shear of −4.7° to +1.7°. Builder B: stretch 1.033 and no shear for everything, including p026-08…10, which sit in the *same column* as A's p026-06, -07 | Neighbours are levelled differently. Research block 6 (untested arithmetic on the logs) puts a size on it: the middle column should be 1.049–1.055, so A's 1.052 fits and B's 1.033 leaves 1.5–2 % stretch in p026-08, -09, -10 (B's own log: p026-09 is 2.6 % taller than wide). A's shear for p026-07 (−3.0°) is a guess; block 6 also disagrees with A's shear on p026-01 and -06 by about 1.7° |
| Circular scores shown like real ones | 18 traced / hybrid marks | Nothing in viewer or spec says that 0.97 here means less than 0.93 on a construction |
| Traces with no construction | 10 traced, most of 8 hybrids; 27–318 outline points each | For 7 of them the builder already named the simple model it should have been (p026-02, -03, -05, -06, -07, -10, -14) |
| Soft numbers | dot radius 0.30 (0.26 by eye); H bar weight 0.27 (0.26–0.28); hairline 0.076 from packing, not seen; p026-10 has 27 measured offsets, -12 has 24, -14 has 23 | Said honestly in the notes, but untested |
| Scans a re-run would silently spoil | p026-01…07: prep puts the unlevelled scan back; deshear twice double-shears. p031: scans need `lattice.json` and detection scripts that exist **only in builderC's temp scratch folder**. p032 / p035: regenerate through the run scripts in logs/; the builder alone drops the stored fit | One wrong command breaks the overlay without an error |
| No colour in the viewer | 13 dot figures (red shown black), Bass triangle, six p.35 logos | For the dot family the red/black pattern *is* the design |
| No ellipse | p026-11 oval eye is two 72-sided polygons | Hides that the shape is two axes |
| Flat studies of shaded logos | p035-01…06 | Silhouettes of 3D colour logos; p035-04 scores 0.87, edge 2.9 % R; no distortion correction on that page |
| Column 5 of the H family | p032-05, -10, -15, -20: IoU 0.80–0.84 against 0.86–0.90 | Page bend at the gutter; block 6 says its flat-page model will not cover this |
| Small detail lost | VOX letters (~6 px), wedges of p026-03, figures in the ring of p026-04, rays and letters of p026-05 | Blobs or left out |
| Not looked at one by one | generators were checked on a contact sheet; the logs record no per-mark viewer look for most marks | What the score cannot see stays unseen (p026-04: ring slivers in the trace made IoU go *up*) |
| Misc. | p026-14 figure not symmetrised; status mismatch (section 1) | |

A light quality pass (about half a day, no rebuilding of traces):
1. Re-level all 15 marks of p.26 with **one** page-level correction (block 6) and re-run the builders; compare scores.
   This is also the test of block 6.
2. Add `kind` and `score_kind` (real / partly given / circular) to all 55 specs from the stats files.
3. Copy builderC's scratch scripts and `lattice.json` into the project; store each scan's recipe in its spec.
4. One contact sheet of all 55 final frames next to their scans; the user ticks or crosses each (about 10 minutes).
5. Upgrade the 7 traces whose builder named the simple model, starting with p026-10, -07, -02.

---
## 6. A faster pipeline for the rest of the book

**What is left (an estimate).** 105 page images remain (pages/p018.jpeg – p122.jpeg). I counted marks by eye on 18
evenly spaced images: 464, or 26 per image → **about 2,700**; 3 of the 18 had none. A crude automatic detector found
1,521 on the 105; on 8 spreads it caught 59 % (139 of 237) → **about 2,600**. The two figures lean on the same eye
counts, so they do not confirm each other. Planning figure: **2,600 marks, range 2,300–3,000**. Catalogue spreads carry
30–50 marks in a regular grid of columns with captions; designer-profile spreads carry 8–30.

| step | what | existing tool | missing |
|---|---|---|---|
| 1 | **Rectify the page once.** Proposal from research block 6, **untested**: treat the page as flat but tilted — one vanishing point for the horizontals plus one horizontal scale, three numbers per page, replacing every per-mark ASPECT and shear. The scale needs one known-round mark, a ruler measurement, or the camera data | builderD_rectify.py (single rectangle), builderA_lib.deshear | a page-level tool. Test on pages/p013.jpeg first: 5 of 7 of A's slopes agree within 0.6°, two are off by 1.7°. It will not fix columns on the gutter bend (p032 column 5); those keep D's corner warp |
| 2 | **Find every mark automatically**, crop boxes in one file per spread | my scratch detector (59 % recall: loses thin outline marks, sometimes a whole page) | use the catalogue grid (column rules + caption blocks), not blobs; a person corrects the list on the sheet |
| 3 | **Survey sheet**: all crops of the spread, numbered, at 8× zoom, with blob count, symmetry guess, straight-edge directions | builderA_lib survey mode, snap_trace offsets, symmetrise.py | one script per spread |
| 4 | **Sort into kinds** on the sheet: family / lattice-rectilinear / circles-and-arcs / lettering or pictorial | — | one line per mark in a spread file; the agent decides, the user can overrule |
| 5 | **Build by kind**: family → generator; rectilinear → module from ruling offsets; circles → fit circles and lines, then tie; pictorial → mirror-mean + snap-trace, labelled as trace | the two generators as patterns, builderB_common, builderA_lib (fit_circle, fit_line, mirror_mean), fit_ss.py, geom.py | merge A's and B's helpers into one frozen library; a template per kind so labels come out right the first time |
| 6 | **One verify for the whole spread**: build, score, lint, bundle, one contact sheet of final frames beside scans | logs/builderD_run_h.py is the pattern; verify_fill, verify2, check_spec | generalise it; add an ink-amount check for thin strokes (D: IoU favours fat strokes) |
| 7 | **Sampled review**: the user looks at each spread's sheet (1–2 min); an agent reviewer takes ~10 % plus anything crossed | reviewer brief; interval.py for a disputed number only | — |

**Format changes needed first** (each was asked for by a builder):
- `ellipse` item (B). Colour per item or step, shown by the viewer (`style.colors` is already in the p031 specs, unused).
- `repeat.mirror` for traced halves, with an axis that need not pass through the centre (A, B).
- `mask` field so the viewer can overlay the silhouette of a colour logo (D).
- `kind`, `score_kind`, and a `scan_recipe` record (page, crop, rectify numbers) so any scan can be regenerated.
- prep.py: a colour-channel option (B) and no hull-ellipse squeeze for non-round marks (A, D).
- Bundle size: shapes.js is 541 KB for 68 marks (8 KB each). 2,600 marks would be about 21 MB in one file. Split it
  per spread, load on demand, and let family members store parameters instead of hundreds of items.

**Agents and collisions.** Four to six builders. One agent owns a **whole page image**, never a column (p.26 was split
between two builders and got two recipes). Each writes only its own shapes/pFFF/ folder, log, stats file and scratch
folder. The shared library is frozen before the batch: no agent-named tools. Only the coordinator runs build_index.py
and edits LOG.md. Steps 1–3 run once for the whole book before any builder starts.

**Effort, with the arithmetic (all estimates).**
- Observed: 16 one-off marks by 2 builders in about 18 minutes → 2–3 agent-minutes and 5 tool calls per mark, mostly at
  trace quality. Real constructions: 4 marks only, 3–5 calls each plus shared setup.
- Planning rate for an honest construction with templates and a rectified page: **4–8 agent-minutes per mark** (2–3×
  the observed rate, because a construction needs a model and the evidence is thin).
- Building: 2,600 × 4–8 min = **170–350 agent-hours**. With 5 agents: 35–70 hours, about 40–75 marks per hour.
- Sampled review: 10 % = 260 marks × ~10 agent-minutes ≈ 45 agent-hours. User: ~90 spreads × 2 min = 3 hours.
- Setup (steps 1–3, format changes, library, templates): 15–30 agent-hours.
- **Total: roughly 230–430 agent-hours**, i.e. about 5–10 agent-minutes per mark all in.
- The slow loop at 60–150 agent-minutes per mark would need **2,600–6,500 agent-hours**: about 6 to 28 times more
  depending on which ends are compared, about 15 times in the middle. Not feasible for the whole book.

**Pilot before committing.** Run steps 1–7 on one catalogue spread (pages/p038.jpeg, about 48 marks, mostly geometric)
with one agent, logging calls and minutes per mark. That replaces the 4-mark evidence with 48 and fixes the estimate.

---
## 7. Open decisions for you

| # | decision | my recommendation |
|---|---|---|
| 1 | **All ~2,600 marks, or a selection?** | Decide after the pilot. A curated 300–500 of the clearest geometric marks at construction level may serve the tribute better than 2,600 at mixed levels |
| 2 | **Can a better source be had** (flat scans, higher resolution)? | Ask before anything else. It lifts the ceiling on every mark and removes the distortion work |
| 3 | How much real construction for pictorial and lettering marks? | Construct what is geometric (rings, bars, modules, mirror halves); trace the rest and say so. No review rounds spent on turning an insect into compass work |
| 4 | Should traced marks look different in the viewer? | Yes: a small "traced" badge, no compass-grid animation, and a score shown only where it is a real test |
| 5 | Re-level p.26 with one recipe? | Yes, as step 1 of the light quality pass; it doubles as the test of research block 6 |
| 6 | Keep the full review → fix → coach loop? | Only for a showcase set you pick (say 20–30 marks). Everything else: lint + contact sheet + your glance |
| 7 | Keep interval tests? | Keep the three words (rule / drawn as / measured). Run the tool only when a number is disputed |
| 8 | Colour in the viewer? | Yes; a small change that the dot family and the red marks need |
| 9 | Are flat studies of 3D colour logos (p.35) wanted? | Probably not; they are silhouettes of something else. Keep as a note or drop |
| 10 | Researcher and coach agents: continue? | Pause both after block 6 is tested. Their output has outrun what a 60-pixel photo can use; restart if a better source arrives |
