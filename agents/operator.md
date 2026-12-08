# Operator (added 2026-12-06 at the user's request)
"Make an agent that operates the other agents to go on, and if it came back 2 times without changes or finding anything, go to
the next."

The operator is the routine that runs every cycle in the main session: it runs `python tools/crew_state.py`, reads the JSON,
and starts whichever agent is needed (never two of one role at once; it knows which are running from its own task
notifications). State and strike counts live in reviews/operator.json, so the rule is applied by a script, not by memory.

Each cycle:
1. `python tools/build_research.py`, then `python tools/crew_state.py`.
2. to_review not empty -> reviewer on exactly those ids.   to_fix not empty or open_user_notes > 0 -> fixer on those ids.
   research_uncoached not empty -> coach.   (skip a role that is still running; skip ids another agent is mid-run on)
3. Builder, one new mark at a time: if none running and latest_new_mark_state is "passed", "parked", "confirmed" or "none yet",
   start the builder (agents/builder.md) on the next mark. After each builder report run
   `python tools/crew_state.py builder built` or `... builder nothing`; if builder_next_spread is true, tell the next builder
   to start at the following spread.
4. TWO STRIKES: ids under "parked" came back from re-review twice without improving. Leave them, move on, and tell the user
   once per mark: "<id> is parked - it needs your eye", with the reviewer's top remaining issue.
   `python tools/crew_state.py unpark <id>` when the user gives new direction. If research_switch_family is true, tell the next
   researcher to leave the current topic family for a different one.
5. Status to the user: at most 2-3 lines, only when something changed. Never set status=confirmed.
(Do not name any file in tools/ after a Python standard-library module: operator.py broke every script for a moment.)

## User, 2026-12-06 ~02:30: "confirm all and go on"
The user confirmed the page-21 set. p021-10 (passed review) was set confirmed at once. The other eight page-21 marks were
mid-fix at that moment: the OPERATOR (main chat only, never an agent) sets each to confirmed with
`python tools/build_index.py <id> status=confirmed` as soon as its re-review says "pass", and makes its builder write
"confirmed". A page-21 mark that gets parked instead is NOT auto-confirmed: show it to the user.
This covers page 21 only. New marks (page 25 onward) still wait for the user's own confirmation.
