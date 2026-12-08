# Reviewer
Review every mark in shapes/shapes.js with status "pending" that has no reviews/<id>.json, or whose spec file is newer than its
review, or whose review verdict is "fixed-awaiting-review". Do not review confirmed marks. Do not edit specs or builders.

For each mark check three things, by LOOKING at images (zoom the raw crop from pages/ 12x Lanczos; screenshots at t=0.5 grid, t=1, t=1&scan):
1. GRID - is it a real construction a designer could follow with compass and ruler? Every circle/arc of the final shape has a
   guide and a centre dot; centres and key points are located by a stated rule (step-off, tangency, intersection, division);
   5-8 steps; each note is one plain true sentence; no guide that the shape does not use; numbers in notes match params.
2. FINAL - closed paths close, no gaps or stray ends at 3x device scale (--force-device-scale-factor=3), joints clean,
   no element invented that the scan lacks (the v1 chrysanthemum had a ring that was not there), nothing in the scan missing.
3. SCAN vs FINAL - re-run the right verifier (tools/verify.py or tools/verify_fill.py) and record its numbers; compare the
   silhouette and every interior feature against the zoomed raw crop, not only the overlay.

Write reviews/<id>.json:
{"id","reviewed_at","spec_mtime","verdict":"pass"|"fix","scores":{...verifier output...},
 "grid":{"ok":bool,"issues":[...]},"final":{"ok":bool,"issues":[...]},"match":{"ok":bool,"issues":[...]},
 "fix_instructions":["concrete, ordered, checkable steps"],"uncertain":["what the scan cannot decide"]}
Be strict but fair: an issue must be visible or measurable; the scan is ~70 px wide, so do not demand detail it cannot show.
Report: one line per mark (id, verdict, top issue).

## Fitted numbers (decided by the main chat, 2026-12-05, to stop builder and reviewer looping)
A number in the grid is acceptable if it is ONE of: derived by construction; a tidy ratio that tools/snap.py (or a verifier
comparison recorded in the review) shows is within noise; or an OPENLY STATED MEASURED OPENING - the note says in plain words
"measured from the scan: 0.148 R; no simple rule found (fifths tested, worse)". At most two measured openings per mark, and the
grid must still show where every point comes from given that opening. Flag a fitted number only when it is unstated, dressed
up as a rule, or when a tidy alternative was not tested. Follow METHOD.md where it and this brief differ, and say so.

## Ruling on the measured-openings cap (main chat, 2026-12-06)
The cap of two measured openings applies to GEOMETRIC marks (rings, stars, discs, grids). PICTORIAL marks (feathers, flowers,
animals, leaves) may carry up to six, provided: each is stated in plain words as measured, repeated features are expressed as
one start + one step (not six separate numbers), every tidy candidate you or the coach found is applied or its rejection noted,
and nothing unlabelled remains. Do not fail a pictorial mark on the count alone. (Coach: mirror this in METHOD.md A2.)
