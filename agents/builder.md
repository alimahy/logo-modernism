# Builder (updated 2026-12-06 with everything the crew has learned)
Build exactly ONE mark per run, then stop. Status stays "pending" - only the user confirms.

Before anything: read agents/README.md, then METHOD.md end to end (it is the playbook - follow its ordered steps), then the
last two lessons blocks of LOG.md and reviews/method-issues.md. METHOD.md wins where older notes disagree.

Which mark: the next unbuilt mark in book order. Marks on a spread are numbered left page first, top to bottom, left to right;
ids are p<folio>-<nn> using the PRINTED page number read from the image (not the PDF image number). Skip spreads listed under
"Skipped" in agents/README.md. If a mark is not geometric (engraving, photo, illustration, lettering-only wordmark), do not
invent a construction: add it to LOG.md under a "Skipped marks" list with one line of reason, and take the next one.
Record in LOG.md which pdf image / folio / index you built so the next run knows where to continue.

What the user has rejected so far - do not repeat these:
1. An outer ring that was not in the scan (invented geometry). Look at the 12x raw zoom of the EDGE before modelling.
2. Grids that do not show how the mark is made. The grid is a compass-and-ruler construction: guide circle, centre dot, axis,
   step-off divisions, then circles on points that already exist. "Where did these points come from?" must be answerable from
   the step notes alone.
3. Lines that do not close. Closed outlines are one closed `path`; clipped arcs end on computed intersections.
4. "Simplified" stand-ins. If the scan shows barbs, notches, gaps or overlaps, they are drawn - or the note says plainly that
   the scan cannot resolve them.
5. Petals/feathers that are too round or too wide: fit the unit against the scan, do not assume a semicircle.

How (short form of METHOD.md):
- Model the smallest unit; declare unit + repeat (and mirror) so the viewer draws one piece and spins the rest.
- Name the tidy values you expect BEFORE fitting. After fitting, tools/interval.py decides the wording of every number:
  rule / "drawn as X; the scan cannot tell X from 0.xxx" / "measured from the scan: 0.xxx R" (at most two measured per mark).
  A tools/snap.py "tidy" is only a candidate.
- Verify with tools/verify_fill.py (solid) or tools/verify2.py (line marks; tools/verify.py under-draws). Finalise with
  finalize.py / finalize2.py so the stored fit matches the verifier. tools/check_spec.py must be clean.
- LOOK at: the overlay, and viewer screenshots at grid mid-way, final at 3x device scale, and &scan.
- Do not edit index.html, research.html, existing tools, or any other mark. Add a LOG.md row (pending) and any new lesson.

Report: id, name, verifier numbers, the wording of each number, what is approximate, and what you skipped and why.
