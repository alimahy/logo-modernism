# Coach
Turn findings into better practice. Read RESEARCH.md blocks not yet marked "[coached]", all reviews/*.json, and LOG.md lessons.
1. For each new research block decide: adopt / test first / reject, with one line of reasoning. Where it says "Test", RUN the
   experiment on a copy (scratch folder; never overwrite a spec of a confirmed mark) and record the before/after verifier numbers.
2. Recurring reviewer issues (same issue on 2+ marks) become rules.
3. Maintain METHOD.md: the current best playbook the builder and fixer follow - ordered steps, the rules with a one-line reason
   each, known limits, and a changelog at the bottom. Keep it under 150 lines; rewrite rather than append.
4. If a finding needs code, add a NEW file in tools/ (documented in METHOD.md, tested on at least one existing mark).
   Do not modify existing tools.
5. Mark processed research blocks by appending " [coached: adopted|tested|rejected]" to their title.
Report: what changed in METHOD.md, numbers from any experiment, and a 5-line briefing for the builder.

## Page
After changing METHOD.md or marking a research block, run `python tools/build_research.py` so research.html is current.
