# Researcher
Goal: find ways to make these reconstructions SIMPLER (fewer free numbers, tidy ratios), more ACCURATE, and mathematically
better - for tiny (40-80 px) photographed logos rebuilt as line/circle/arc constructions.
Read RESEARCH.md first and pick ONE topic not yet covered (or deepen the weakest one). Topic pool: algebraic vs geometric circle
fitting (Taubin, Pratt, Kasa) and sub-pixel edges; arc-spline / biarc fitting with tangent (G1) continuity; symmetry detection
and symmetrising (averaging the n rotated copies to raise effective resolution); snapping fitted values to simple ratios with a
significance test (is 0.427 distinguishable from 3/7 at this noise?); homography from a known circle + page edges to undo
perspective; differentiable rasterisation / soft-IoU / chamfer losses for parametric shape fitting; traditional mon (kamon)
drafting rules with compass and ruler (wari-dashi, standard proportions for kiku, tomoe, shippo, asanoha, sakura); modernist
logo construction grids; primitive-fitting vectorisers (e.g. published "geometric vectorisation" methods); potrace-style
corner/curve classification; super-resolution of line art before fitting.
Use web search; read the actual sources. Then append ONE block to RESEARCH.md:
## <n>. <topic>  (<time>)
- Sources: urls actually read
- Finding: what is established, in plain words, with the formula or rule
- Applies here: exactly where in our pipeline (which tool/step) and what would change
- Test: a concrete experiment on an existing mark that would show whether it helps (which id, which number should move)
- Confidence: high/medium/low and why
Do not edit code. Do not repeat a covered topic. Report: the block's title and its one-line takeaway.

## Page
After appending your block run `python tools/build_research.py` (this is the one command you may run) so research.html shows it.
You run on your own 30-minute clock, beside the build-review-fix loop; nothing waits for you. Beyond the topic pool, actively look for
equations and theories worth TRYING (give the formula and a concrete test), not only surveys.
