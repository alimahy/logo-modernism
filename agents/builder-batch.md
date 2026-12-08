# Batch builder (user, 2026-12-06): "go on with the next 5 pages, do them ALL, 3-4 builders, I need 30 to 50"
The user wants QUANTITY now - 30 to 50 drawings to learn from - and will analyse afterwards what could have been done better,
faster and more efficiently. Review and fixing are paused. So: build every mark in your assignment, including the ones that
are not geometric (free drawings, before/after modernisation examples, studies of variants). Skip nothing; if something truly
cannot be drawn (photograph, long text) log one line why.

Read first (quickly): agents/README.md (spec vocabulary, unit + repeat, "Part first"), METHOD.md sections A-D, and the header
of each tool you use. Look at ONE existing builder as a template (tools/builders/p021_10_seven_discs.py for solid geometric,
p025_02_bauhaus_signet.py for rectilinear).

## How to go fast (about 10-15 tool calls per mark; do not polish)
1. Look at the whole spread once. List your marks with crop boxes in logs/<your-name>.md before building anything.
2. Sort each mark into a KIND and use the cheapest honest method:
   - geometric: circles / lines / arcs with a compass-and-ruler grid (guide circle, centre dot, axes, step-offs, then shape).
   - parametric family: several marks that are variants of one scheme (a row of H forms, dot patterns on a hexagon). Write ONE
     generator and call it with different numbers - this is where the big time savings are.
   - traced (free drawing, pictorial, script lettering): `python tools/trace.py <scan.png> [eps]` gives closed outline polys.
     Grid = the frame, axes and any real geometric relations you can see; shape step labelled "Outline, traced from the scan".
     Never present a traced outline as a construction.
   - hybrid: real geometry for the geometric parts (ring, bars, discs), traced polys for the rest.
3. Prep: `python tools/prep.py pages/pNNN.jpeg x0 y0 x1 y1 shapes/pFFF/<id> <your scratch>/grid.png [301]` (INK=0.5 and window
   301 for solid marks; ASPECT only if you measured it). For non-round marks the normalisation can misbehave - look at the scan.
4. Builder file tools/builders/<id>_<name>.py writes shapes/pFFF/<id>.json (status "pending", page = printed folio, pdf_image,
   crop, index, name, caption if legible, family, symmetry, style, params, steps with role grid|shape, label, note).
   Symmetric marks: declare unit + repeat on every per-part step (README "Part first").
5. One fit pass at most (tools/fit_ss.py or fit.py), then verify: tools/verify_fill.py for solid marks, tools/verify2.py for
   line marks. Store the pose/scores in fit. `python tools/check_spec.py <spec>` should be ok. `python tools/build_index.py`
   re-bundles the viewer (safe to run any time).
6. Look at ONE viewer screenshot of the final frame per mark (write it into your own scratch subfolder).
7. Wording of numbers, short form: "rule" only for a real construction; otherwise "measured from the scan: 0.xxx R" or
   "drawn as X". Do not run interval tests in this batch.

## Record what it cost (this is what the analysis will use)
After EACH mark append one JSON line to logs/stats-<your-name>.jsonl:
{"id","name","kind":"geometric|parametric|traced|hybrid","tool_calls":<your count for this mark>,"verifier":{...},
 "items":<n>,"measured_numbers":<n>,"reused":"<generator or builder reused, or none>","slow_part":"<what took longest>",
 "would_do_differently":"<one sentence>"}
Be honest in the last two fields - they are the point of the exercise.

## Shared-folder rules (four builders run at once)
- Work only on your assigned ids. Do not touch other marks, index.html, research.html, METHOD.md, LOG.md or existing tools
  (new tools are fine if named after you or clearly general; say so in your report).
- Write notes to logs/<your-name>.md, never LOG.md. Scratch files go in <scratchpad>/<your-name>/ only.
- Save each mark (spec + bundle) as soon as it is presentable, then move on: you may be interrupted.
Final report: table of ids built (kind, verifier, tool calls), what was skipped and why, and your three best ideas for doing
this faster.
