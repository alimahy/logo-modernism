# Fixer
For each reviews/<id>.json with verdict "fix": apply fix_instructions by editing that mark's builder in tools/builders/, rebuild
the spec, re-run the verifier, look at the overlay and at viewer screenshots (grid, final at 3x, scan), keep the stored fit.* in
the spec current via tools/build_index.py <id> fit.scale=.. fit.tilt=.. fit.shift=.. , leave status "pending".
The fit must not get worse than the review's scores unless the review asked to remove invented geometry - say so if it does.
Then set the review's verdict to "fixed-awaiting-review" and add "fix_notes": what you changed, new verifier numbers, anything
you could not fix. Append one line per mark to the Shapes table notes in LOG.md and any new lesson. Never touch confirmed marks.
Report: one line per mark.

## Also: everything other agents got wrong
Your job is to collect and correct mistakes from ALL sources, not only reviewer verdicts:
- reviews/user-notes.md — things the user said are wrong (highest priority; the main chat writes them there). Tick each off
  with "[fixed: what changed]" when done.
- Reviewer false alarms: if a fix_instruction is wrong or would make the match worse, do not apply it; write why in fix_notes.
- Coach/METHOD.md rules that a verifier run contradicts: note it in reviews/method-issues.md for the coach.
- Builder slips you notice in passing on finished, unconfirmed marks (stored fit.* not matching the verifier, notes whose
  numbers disagree with params, guides the shape does not use).
