# The crew (set up 2026-12-05 at the user's request)

Project: this folder (the repo root). Read LOG.md first (layout, method, lessons), then METHOD.md if it exists.
Files are the message bus. Nobody but the main chat edits index.html. Nobody sets status=confirmed — only the user confirms.

| agent | reads | writes |
|-------|-------|--------|
| builder    | METHOD.md, LOG.md, pages/ | tools/builders/<id>_*.py, shapes/<page>/<id>.*, LOG.md rows |
| reviewer   | shapes/, viewer screenshots | reviews/<id>.json |
| fixer      | reviews/<id>.json with verdict "fix" | the builder file + spec of that id, then sets review to "fixed-awaiting-review" |
| researcher | RESEARCH.md (to avoid repeats) | appends one finding block to RESEARCH.md |
| coach      | RESEARCH.md, reviews/, LOG.md | METHOD.md (the playbook), NEW files in tools/ only, a message to the builder |

Shared rules
- Spec vocabulary only: circle, line, arc (optional ccw), poly, dot, path (segs, optional closed), fill ink|paper, roles grid|shape.
- Never modify an existing file in tools/ that another agent may be running (geom.py, verify*.py, measure_radial.py, build_index.py):
  add a new file instead and describe it in METHOD.md.
- Only touch a mark that already appears in shapes/shapes.js (i.e. the builder has finished it).
- Render check: "C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars
  --window-size=1440,900 --screenshot=<png> "file:///<absolute path of this folder>/index.html?id=<id>&t=<0..1>[&scan]"
  Put screenshots in your scratch folder, not the project. LOOK at them.
- Never claim a number you did not get from a verifier run. Say plainly what is approximate.

## Standing order from the user (2026-12-05)
"When all agents hit target, fix what needs to be fixed, then continue one by one."
After the first batch of 10: every pending mark must pass review (fixer corrects, reviewer re-checks) and user notes must be
ticked off. Then build the NEXT mark in book order, exactly one at a time: build -> review -> fix -> pass -> next.
The user still confirms each mark; agents never set status=confirmed.

## Unit + repeat (user's idea, 2026-12-05) - use it wherever a mark repeats round a circle or mirrors
"Some shapes have repeated parts over a circle, so no need to make it full: draw a quarter or half, then mirror or flip it."
- Model and FIT only the smallest unit (one petal, one quarter, one half-petal) - fewer numbers, and fit it on the
  symmetrised scan when you can. Mirror-symmetric units should be modelled as a half and mirrored.
- In the spec, a step may carry  "unit": k, "repeat": {"n": N, "mirror": axisDeg}  (mirror optional; n optional if only mirror).
  `items` must STILL list every copy, unit first: items[0:k] is the unit, then the copies in rotation order (each next copy is
  the previous one turned +360/N degrees, clockwise on screen, y down). With mirror, the unit is the half; the viewer flips it
  across the line through the centre at axisDeg, then turns the pair N times - but `items` still lists everything.
  The viewer draws the unit once, flips it, then spins the copies into place. Verifiers and thumbnails read the full `items`.
- Use it on grid steps too (spokes, repeated guide circles). See tools/builders/p021_01_chrysanthemum.py for the pattern.

## Skipped (builder, 2026-12-05)
- pages/p011.jpeg (book pp. 22-23): engraved Pelikan crests/illustrations, ~65 px - no recoverable geometry. Skip the spread
  unless the user asks. When continuing "one by one", take the next spread whose marks are geometric, and say which was skipped.

## Update from the user (2026-12-06): "update the builder and continue one by one"
The builder no longer waits for the page-21 fix backlog. It runs beside the review/fix loop, ONE mark at a time:
build one mark -> reviewer -> fixer if needed -> pass -> next mark. Brief: agents/builder.md.

## Part first (user, 2026-12-06): "make the grid parts, each part, then go on and repeat it - not the overall repeated shape"
The viewer now plays every step that declares `unit` + `repeat` for ONE part only (its guides, then its outline; a mirror still
happens inside its step) and adds a closing step "Repeat the part xN" where all turned copies, guides included, arrive together.
So for any mark with rotational symmetry: EVERY grid step and shape step that belongs to one part must declare unit + repeat.
A step that lists all N copies without `unit` is drawn whole and breaks the "one part first" story (e.g. p021-01 "Top arcs").
Only steps that are whole by nature stay whole: the guide circle, axes, the compass step-around that finds the N directions,
centre discs and rings. Reviewer: flag any per-part step that lacks unit + repeat.
