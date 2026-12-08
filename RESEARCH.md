# Research findings
One block per topic, appended by the researcher. The coach marks each block once processed.

## 1. Traditional mon drafting (wari-dashi): what the craft sources actually fix, and what they do not  (2026-12-05 22:58) [coached: tested]
- Sources (all opened and read; nothing here comes from a search snippet):
  - PRIMARY: 『全国紋章之規劃統一 平安紋鑑』, Kyoto dyers' guild mon-uwae section, 1936, NDL Digital Collections
    https://dl.ndl.go.jp/pid/1073121 frames 137-138 ("紋の割方" / "紋の割方法"), read as page images via
    https://dl.ndl.go.jp/api/iiif/1073121/R0000137/full/1600,/0/default.jpg and .../R0000138/... (plus pct-region zooms).
    Hand-lettered old kana at ~900 px per quarter page: my readings are marked [sure] / [unsure] below.
  - https://crd.ndl.go.jp/reference/detail?page=ref_view&id=1000253341 and ...id=1000242991 (NDL reference desk: which books hold the method)
  - https://archive.bridgesmathart.org/2018/bridges2018-463.pdf (Tabing, "Mathematics in Drafting Japanese Crest Designs", Bridges 2018)
  - https://archives.yamagata1.jp/26/ (working mon-uwaeshi, process), https://www.tokyoupdates.metro.tokyo.lg.jp/post-695/ and /en/post-293/ (Hatoba workshop)
  - https://www.dainippon-tosho.co.jp/mathful_diary/2014/0110.html , https://kross-design.blogspot.com/p/blog-page_8595.html ,
    https://www.natubunko.net/paint/kamon-p007.html (tutorials, NOT craft sources), https://ja.wikipedia.org/wiki/菊花紋章 ,
    JAANUS shippo/asanoha entries (definitions only, no numbers).
  - Not reachable (do not cite): nara-k ketcindy futatsu-domoe page, oshiete.goo, spacelan matsui-km, mizukokoro.
- Finding:
  A. METHOD (craft sources, high confidence). A mon is specified by ONE number, the diameter of its circle (Heian Monkan f.137
     header, read from a zoom: "凡て紋は圓経を主として示し…紋の大小に準じて作くる物なり"; Hatoba: drawn at 21 mm women's / 38 mm men's). Step 1 is always "wari": draw the circle and a vertical axis, then divide the
     circumference into n equal parts by stepping a compass chord round it. Step 2 uses only whole circles (bunmawashi, a bamboo
     compass with a brush) and ruled straight lines; every curve is an arc of a full circle whose centre sits on a division mark,
     an axis, or an intersection already drawn. The same compass opening is re-used as often as possible ("其まま", "同じ分廻し").
  B. THE DIVISION TABLE (Heian Monkan f.137, for a circle of diameter 1 sun = 10 bu; chord the compass is set to):
       3: swing the circle's own radius from the end of the axis [sure, from the figure]      exact chord 8.66
       4: 7 bu [sure]                 exact 7.07     |  5: 6 bu [sure]                 exact 5.88
       6: the radius itself [sure]    exact 5.00     |  7: 4 bu 2-3 rin [digit unsure] exact 4.34
       8: 3 bu 7-8 rin [digit unsure] exact 3.83     |  9: 3 bu 3-4 rin [digit unsure] exact 3.42
      10: 3 bu [sure]                 exact 3.09     | 12, 14, 16, 18, 20: the source says only "…割も是にて割るなり"
     (12 "is also divided with this [the 6]", likewise 14/7, 16/8, 18/9, 20/10) [sure]; that this means halving each step is MY
     inference. So 16 (kiku) comes from the 8-division, and the back row of an 八重 kiku sits on the 32 (Wikipedia: the imperial
     crest is "32弁の八重菊", 16 front + 16 back) - this supports our half-step back row in p021-01.
     Note the tradition works in bu and rin of a 1-sun diameter (tenths and hundredths) and corrects by eye ("少し"); 5 -> 6 bu and
     4 -> 7 bu are 2% and 1% off the exact chord. It is a workshop rule of thumb, not exact Euclid.
  C. PER-MON RULES readable in the same source (f.138), R = the outer guide circle ("外輪") the artisan draws first:
       - Janome (snake eye): "中の丸は三分の一を以て定むべし" - inner circle = 1/3 of the outer. [sure]
       - Shippo: keep the compass at the circle's own opening, stand it on the four-direction marks, mark where those arcs
         cross, stand the SAME compass on those crossings - "it divides by itself". [sure of 'same opening'; figure agrees]
         => the four inner arcs have radius R and centres at (+-R, +-R), the corners of the square round the circle; they meet
         on the circle at 0/90/180/270 deg; the arc comes within (sqrt2 - 1)R = 0.414R of the centre. Zero free numbers.
         (The figure also shows a double outer line and small circles at the four tips: ring width and tip dots are extra.)
       - Futatsu-domoe: "外輪の半分を以て一の印の中心にして...かしらを廻し", then "shift the compass slightly to mark 二" for
         the tail. => head radius = R/2 centred on the axis at R/2 (heads touch at the centre, as in yin-yang); the tail arc is
         the same opening from a second, slightly displaced centre. [head = half: fairly sure; tail wording unsure]
       - Mitsu-domoe: an inner guide ring taken as a fraction of the outer [I read 四分一, unsure], six division lines; compass
         on marks 1-2-3 draws the three tails, on 4-5-6 the three heads.
       - Hitotsu-domoe: take the 6-division; head from mark 一, tail with the same compass from mark 二. [partly unsure]
       - Maru-ni-futatsu-biki: the bars are set out by stepping SEVEN equal small circles along the centre line. [sure]
       - Rhombus: shortened by 1/8 of the outer ring; Izutsu: band = 1/10. [numbers sure, what they measure unsure]
       - Five-petal flowers, the nearest sourced analog for sakura: Kikyo - draw the outer ring, divide in 5, rule the pentagon
         ("五角に筋を引き"), then a middle ring ("中輪") and draw the shape on it [sure of the sequence; no ratio given].
         Neji-ume - "外輪の半分を以て中輪を廻し五つに割て…": the middle ring is HALF the outer ring, on the 5-division. [fairly sure]
         Katabami / ken-katabami: 3-division, petals as full circles round a small centre ring [figure; text unsure].
       - Maru-ni-mitsu-biki: bar thickness "is decided at the time by the weight wanted" - i.e. line weight is NOT a fixed ratio.
     I zoomed all 24 worked crests of f.138: fan, kikyo, mitsu-kashiwa, neji-ume, mitsu-domoe, futatsu-domoe, sangai-bishi,
     matsukawa-bishi / katabami, kiri, mitsuwari-hanabishi, chigai-kuginuki, maru-ni-futatsu-biki, gion-mamori, shippo, mokko /
     ken-katabami, uzumaki, hitotsu-domoe, janome, tachibana, maru-ni-mitsu-biki, tachi-aoi, mukai-icho. NO kiku, sakura,
     asanoha, yotsume/meyui or hoshi. For those I found NO traditional numeric proportions anywhere online. Printed sources that
     may have them, located but not read: Awasaka Tsumao『卍の魔力、巴の呪力』pp.144-164 (17 crests);『標準紋章集成 改訂版』
     pp.221-224;『正しい家紋台帳5000』(ed. Yoshizawa) pp.270-271 (30 division diagrams);『紋切形』1848, NDL frames 21-22.
  D. NOT CRAFT - mathematician/tutorial level: seven discs (shichiyo): trisect the diameter, each disc has diameter D/3, the six
     outer discs touch the centre one, each other and the enclosing circle (Tabing). Three touching tomoe heads inside a circle:
     r = R/(1 + 2/sqrt3) = 0.4641R (two tutorials agree: 100 px heads in a 215.44 px circle; "radius = half the chord").
  E. MY OWN DERIVATION, not sourced: ring of n equal discs touching each other and an enclosing circle of radius R:
     r = R sin(pi/n) / (1 + sin(pi/n)) (n=6 gives R/3, matching D). Asanoha: hexagon corners at R on the 6-division, inner
     points at R/sqrt3 = 0.577R on the half-step (centroids of the six triangles); every line joins a centre, a corner or a
     centroid, giving six 60/120-deg rhombi of side R/sqrt3 (consistent with JAANUS "six identical diamonds round a point").
- Applies here:
  - Builders (tools/builders/<id>_*.py), grid steps: start every mon grid the traditional way - outer guide circle, vertical axis,
    then the n-division as chord step-offs - before any shape circle. That is exactly the "real construction" Review 3 asked for.
  - Which R: the craft ratios are fractions of the circle the artisan DRAWS (the 外輪 guide; for a ringed mon the ring is a
    separate, later decision). Our normalisation uses the hull = outer ink edge, and LOG notes the centreline is ~0.975 of it,
    so test each ratio against both radii before accepting or rejecting it.
  - Ratio snapping (when the coach builds it) - a HYPOTHESIS for the candidate set, not an established list: only 1/2 (tomoe
    head, neji-ume middle ring) and 1/3 (janome) are read with confidence as fractions of the outer ring; 1/4, 1/8, 1/10 appear
    but I am unsure what they measure. Plus "same opening as the circle" (shippo, 6-division). Try these before arbitrary p/q.
  - Marks already built that this touches (ids from tools/builders, values as written in those files, not re-verified by me):
    p021-10 seven discs has d = 0.675 ("fitted 0.677") with disc radius 1 - d: the tangency rule (D) says d = 2/3, r = 1/3
    exactly - see Test. p021-12 cherry blossom (5 free numbers): try the kikyo/neji-ume order - pentagon first, then a middle
    ring at 1/2 - as the GRID, and check whether any fitted radius lands on 0.5. p021-09 hemp star (ri 0.89, rt 0.835): inner
    points at rt/sqrt3 if E holds. p021-05 is seven interlaced circles of r = 1/2, NOT the four-arc shippo of Heian Monkan, so
    the shippo rule in C does not apply to it (its r = 1/2 is the 6-division's own "same opening" logic).
    p021-01 kiku, p021-02 yotsume: keep the fitted values, there is no rule to cite.
  - Honest wording in step notes: say "Heian Monkan 1936 rule" only for C; say "tangency geometry" for D/E.
- Test (needs NEW variant files or the PARAMS env override; do not edit the existing builders - README rule):
  1. p021-10, tools/builders/p021_10_seven_discs.py: rebuild with PARAMS='{"d": 0.6667}' (the builder derives the disc radius
     as 1 - d, so this is the touching-discs rule and removes one free number) and score both specs with tools/verify_fill.py.
     0.677 vs 0.667 is 0.01R, well under a pixel at this size. If IoU and edge distance are unchanged within run-to-run noise,
     adopt 2/3 and write the step note as "trisect the diameter". If the scan clearly prefers 0.677 (visible gap between
     discs in the overlay), then the discs do not touch and the note must say so. Number that should move: none (IoU, edge).
  2. p021-07, tools/builders/p021_07_tomoe.py. Current values: rh = 0.427, head centre (0.01, -0.445), heads miss by 0.036R,
     9 numbers; LOG reports IoU 0.968, edge 0.39% R. NOTE: its PARAMS env var only sets START values - FIT=1 still optimises all
     nine - so a tied fit needs a variant file. (a) hx = 0 and rh = |hy| (heads touch at the centre; 7 numbers): report the
     s = 2*rh it lands on. (b) s = 1 fixed, i.e. rh = |hy| = 0.5 as in Heian Monkan (6 numbers). Rule "helps" if IoU >= 0.96 and
     edge <= 0.5% R. My expectation, stated before running: (a) may hold, (b) will NOT - 0.427 is far from 0.5, this book's
     mark has slimmer heads than the 1936 pattern. A fail is still useful: the tradition fixes the METHOD (centres on the axis
     and division marks, repeated openings), not this drawing's numbers.
- Confidence: HIGH that mon are built as equal division + whole circles + straight lines with re-used compass openings, and
  that the chord table and the janome/shippo rules say what is written above (primary source, figures agree with the text).
  MEDIUM for the tomoe readings (cursive text, and tails are adjusted "a little" by eye). LOW that any of this gives the true
  proportions of the specific kiku, sakura, asanoha, yotsume and seven-disc drawings on book p.21: no traditional numbers were
  found for them, and D/E are geometry, not documented craft rules.

## 2. When may a fitted decimal be called a rule? Model selection for snapping, and the chance of a lucky match  (2026-12-05 23:14) [coached: tested]
- Sources (depth of reading stated for each; nothing below comes from a search snippet):
  - READ IN FULL (text extracted from the PDF): K. Kanatani, "Uncertainty Modeling and Model Selection for Geometric Inference",
    IEEE PAMI 26(10), 2004 - https://iim.cs.tut.ac.jp/member/kanatani/papers/pamodel2.pdf (eq. numbers below are the paper's).
  - READ IN PART (overview of the method, sec. 3.1(b) equal angles, 3.2 placement, 3.3 equality, limitations; NOT sec. 1-2,
    3.1(a) or the evaluation tables): Li, Wu, Chrysathou, Sharf, Cohen-Or, Mitra,
    "GlobFit: Consistently Fitting Primitives by Discovering Global Relations", SIGGRAPH 2011 -
    https://geometry.stanford.edu/lgl_2024/papers/lwcscm-gfcfpdgr-11/lwcscm-gfcfpdgr-11.pdf
  - FRAGMENT ONLY (introduction, framework paragraph, constraint table; from a truncated Internet Archive copy of
    orca.cardiff.ac.uk/14812/1/GMP2002.pdf): Langbein, Marshall, Martin, "Numerical Methods for Beautification of Reverse
    Engineered Geometric Models", GMP 2002. Used for one sentence only (C below).
  - Read through a summariser, counts recomputed by me: https://en.wikipedia.org/wiki/Farey_sequence ,
    https://en.wikipedia.org/wiki/Wilks%27_theorem , https://en.wikipedia.org/wiki/Bayesian_information_criterion
  - Project files read: tools/snap.py, tools/fit.py, METHOD.md (E1-E5, F), reviews/p021-06.json and p021-10.json (scores and
    fix_instructions).
  - LOCATED, NOT READ - attribute nothing to them (Cardiff, HAL and core.ac.uk refuse automated fetches): Langbein et al.
    "Approximate Geometric Regularities" (IJSM 2001, said to cover "special values"), "Choosing consistent constraints for
    beautification" (CAD 2004), Favreau et al. "Fidelity vs. Simplicity" (SIGGRAPH 2016). Worth a manual download by the user.
- Finding:
  A. SOURCED - geometric model selection (Kanatani). Fitting N noisy points to a model with p parameters whose true shape is
     a d-dimensional manifold given by r constraints, with residual J (sum of squared distances) and noise level eps:
       G-AIC = J + 2(Nd + p) eps^2  (eq. 20)        G-MDL = J - (Nd + p) eps^2 log(eps/L)^2  (eq. 41), L = a reference length
     - The noise level is NOT a free parameter of each model. Estimate it once from the most general model, which is assumed
       true: eps^2 = J_general / (rN - p_general) (eq. 45), and use that same eps for every tidier candidate.
     - Fixing k numbers (a "degeneracy": the tidy model lies inside the general one) is therefore accepted when
       J_tidy - J_free < 2k eps^2 (G-AIC) or < k eps^2 * 2 ln(L/eps) (G-MDL). With eps/L = 1/200 the MDL allowance is 5.3x the AIC one.
     - Where the MDL term comes from (eq. 24-26): a free parameter must be written down to a precision equal to its own
       standard error, delta_u = eps/sqrt(lambda), over a range L, costing log(L/delta_u). A FIXED value costs nothing.
     - Why "uncertainty" exists when the same algorithm always returns the same answer (sec. 2-4): the ensemble is the set of
       other reasonable algorithms/settings (he cites work that varies thresholds rather than adding pixel noise). Averaging n
       such runs acts like dividing eps by sqrt(n).
     - Experiments (sec. 9, 11 points, 1000 trials): G-AIC separates a line/circle from an ellipse sharply but sometimes keeps
       the general model when the tidy one is true; G-MDL finds a true degeneracy "almost 100%" but "judges an ellipse to be
       a line over a wide range" and "almost always judges an ellipse to be a circle for beta < 1.1". His words: G-AIC "is
       more faithful to the data", G-MDL "is more likely to choose a degenerate model". He also states that L is a heuristic
       and that using the estimated eps degrades both ("many issues yet to be resolved").
     - Wikipedia, for comparison only: nested-model likelihood ratio -2 log(Lambda) ~ chi-squared with k degrees of freedom
       (Wilks; fails on a parameter-space boundary); BIC = k ln n - 2 ln L, differences 0-2 weak, 2-6 positive, 6-10 strong, >10 very strong.
  B. SOURCED - relations instead of constants (GlobFit). Candidate relations (parallel, coaxial, equal angle, equal radius
     r1 - r2 = 0, equal spacing) each get a confidence score = minus the deviation; they are sorted, added in decreasing
     confidence, redundant ones dropped (equality is transitive, so no cycles), and after each addition ALL primitives are
     re-optimised against the data with the constraints; if no feasible solution exists the lowest-score relation is taken out
     ("typically 1-2 dropped"). Candidate gates used: 5-10 degrees for angles, 2-5% of the bounding box for placement. "The
     threshold depends on the noise margin against the separation among the modes", and the stated limitation is the same
     thing: closely spaced values plus noise "submerge such differences". They also note the user can forbid a large increase
     of the data error and drop the relations that cause it.
  C. SOURCED, fragment - Langbein 2002: regularities are added "one at a time ... according to the priority", the system is
     re-solved by least squares, and a regularity that makes it unsolvable is rejected together with those depending on it.
  D. MY ARITHMETIC (script, not a verifier run; a null-hypothesis figure, not a probability that a rule is false). How often
     does an arbitrary number in [0.05, 1] land within +-h of SOME candidate, purely by luck?
       fractions with denominator <= n (Farey count, recomputed): 2, 3, 5, 7, 11, 13, 19, 23, 29, 33, 43, 47 for n = 1..12
       candidate set                                   h=0.0025   h=0.005   h=0.01   h=0.02
       1/2, 1/3, 2/3, 1/4, 3/4, 1                        0.03       0.06      0.12     0.23
       all p/q with q <= 5                               0.05       0.10      0.20     0.40
       all p/q with q <= 8                               0.11       0.23      0.45     0.75
       all p/q with q <= 10                              0.17       0.33      0.61     0.87
       tools/snap.py CONST (31 values, its 5% window)    0.16       0.31      0.53     0.73
     Adding snap.py's 10 relation forms to m other parameters (Monte Carlo, 20000 draws): hit rate of constants-or-relations
     at h = 0.005 is 0.41 (m=2), 0.50 (m=4), 0.62 (m=8); at h = 0.01 it is 0.64, 0.74, 0.83.
     For scale: METHOD F says 1 px = 0.025 R. Single-number deltas the coach has already judged with snap.py (METHOD E3-E5):
     0.33 -> 1/3 (0.003) tidy, 0.105 -> 1/10 (0.005) tidy, 0.985 -> 1 (0.015) borderline. That SUGGESTS h of about 0.005-0.015;
     h has not been measured on any mark.
     Consequence: IF h is in that range, the present candidate list would report about one arbitrary number in three
     (h=0.005) to one in two (h=0.01) as "tidy" by coincidence. A "tidy" verdict alone does not turn a decimal into a rule.
  E. MY ADAPTATION of A+D (not in any source). Evidence for a snap, in bits ~ log2(1/chance) = log2(range/2h) - log2(number
     of candidates tried): the first term is Kanatani's cost of a free number, the second is the cost of saying WHICH tidy
     value. At 40-80 px a free number carries only about 5-7 bits, so snap.py's 31 constants (5 bits) eat nearly all of it; a 6-value list leaves 3-4 bits.
     What survives: (1) a very short first tier; (2) one tidy value that removes SEVERAL numbers at once (outer = 3 x inner,
     "same compass opening"): the chances multiply; (3) the same value recurring in different marks; (4) a documented rule
     (block 1.C), which is one candidate, not a list; (5) a CONSTRUCTION that the scan supports once the honest leftover is
     named - p021-10 is the model case: plain "touching discs" failed, but the reviewer's "touching circles at 2/3 and 1/3,
     ink drawn 0.01 R inside" scored better than the fit (IoU 0.9641 / edge 0.200 vs 0.9551 / 0.267, reviews/p021-10.json;
     the hole radius changed in the same run). Two tidy numbers plus ONE measured gap replace two unexplained decimals.
     Relations are NOT free: "a = b, 2b, 3b, 1 - b ..." tried against every other number hit by luck 15-46% of the time in
     my Monte Carlo (h = 0.005, m = 2-8), so they must be counted like any other candidate.
- Applies here (tools/snap.py is the coach's; this needs a NEW file or a new mode, coach's call - I edit no code):
  1. Report the indifference interval, not only candidate verdicts. For each free number, scan it in steps of ~0.0025 with
     REFIT=1 (other numbers AND pose refitted - GlobFit/Langbein both re-solve after every constraint) and print [lo, hi]
     where dloss <= the tidy threshold. h = half its width is the number every later decision needs. METHOD F says REFIT has
     never been run; without it the other numbers cannot absorb the change, so today's verdicts are stricter than a fair test.
  2. Print the chance figure next to every "tidy": coverage of [0.05, 1] by +-h around ALL candidates tried for that number
     (constants + relations + "tested against both radii" from block 1 counts double). Table D gives the order of magnitude.
  3. Tiers, stop at the first tier that passes: T0 constructive (tangent to something drawn, passes through an existing
     point, same compass opening as an existing circle) -> T1 {1/2, 1/3, 2/3, 1/4, 3/4, 1} + rules read in block 1.C ->
     T2 the rest of CONST and the arithmetic relations (a = 2b, a = 1 - b ...). Count every form tried in a tier, T0
     included. A T2 hit is never promoted over "measured" on proximity alone.
  4. Two thresholds, two words (which criterion gates which word follows sec. 9 of Kanatani: the lenient one calls
     near-misses degenerate, so it must not gate the claim):
       strict test  = snap.py's "tidy" (dloss <= floor/2 AND verifier not worse); lenient test = its "borderline" (dloss <= floor).
       "rule"      = strict test passed AND (chance <= ~0.05 OR the value has a T0 / block 1.C origin). No origin skips the fit test.
       "drawn as X; the scan cannot tell X from 0.xxx" = lenient test passed only, or strict passed with chance > 0.05 and
                     no constructive origin - the honest METHOD A2b wording;
       "measured"  = everything else (METHOD A2c).
     This answers the reviewers' complaint directly: p021-06 k = 0.148 stays "measured from the scan" (the reviewer's own
     fallback) unless a T0 construction is found, instead of being dressed as a ratio; p021-10 becomes "rule" through its
     construction (Finding E, item 5) with one gap labelled measured - after the fixer re-runs the reviewer's test.
  5. Noise: fit.py's loss is a mean over 512x512 blurred, correlated pixels, not Kanatani's sum over N independent points,
     so eq. 20/41/45 cannot be applied literally - any "effective N" would be my guess and the threshold is very sensitive
     to it. Use the empirical route his sec. 4.3 describes instead: the spread of a fitted number across reasonable
     pipeline settings (INK 0.5/0.8, flatten window, SIG 3/4/5, crop moved 1 px, ASPECT +-0.01) and, for n >= 3, across
     the n units fitted separately. symmetrise.py's noise_floor stays the loss-side yardstick; METHOD F already says it is
     an underestimate for 2-fold marks, where the settings spread is the only option.
- Test (scratch copies / new variant files only; none of this has been run by me):
  1. PLACEBO - does "tidy" mean anything? Copy snap.py to scratch and replace CONST by decoys of the same density with no
     geometric meaning: about 20 different lists of 31 random numbers in [0.1, 1] (the marks have only a handful of free
     numbers - two each on p021-08 and -10 - so one decoy list is a single draw, not a rate). Run the real list and the
     decoy lists on all free numbers of p021-03 (line), p021-08 and p021-10 (fill). Number to compare: share of free
     numbers that get at least one "tidy", real vs mean over decoy lists. Stated beforehand: if the decoy share is within
     a factor 2 of the real share, the verdict alone carries no information and items 2-4 above are needed; my prediction
     from table D is a decoy share of 0.3 or more.
  2. p021-07 rh = 0.427 vs 3/7 = 0.4286 (delta 0.0016; next nearest sqrt2 - 1 = 0.4142, delta 0.013). The builder ends in
     save(): never import it - use the coach's E1 scratch harness. Fix rh at 0.400 ... 0.455 in steps of 0.005, refit the
     other 8 numbers + pose each time, print loss; interval = where dloss <= floor/2 (floor 0.00059 per METHOD E1).
     Decision rule fixed now: 3/7 is in the q <= 8 family, whose chance is 0.11 even at h = 0.0025, so proximity can NOT make
     it a "rule" at any h this scan allows; the outcome can only be "drawn as 3/7; scan cannot tell" (3/7 inside the
     interval) or "measured". Prediction: h ~ 0.005-0.01, both 0.42 and 0.435 inside -> the note should say "0.43 R, measured".
  3. p021-06 k = 0.148 (reviewer: "find the rule"; their fifths test scored IoU 0.9331 vs 0.9436, but it moved k, t and m
     together, so it only hints that h is small for k). Same interval scan as test 2 on k with REFIT. Nearest snap.py
     constant: 1/7 = 0.1429 (delta 0.005). Prediction: 1/7 is borderline or fails, and even if it passes its chance
     figure is ~0.2 -> "measured" stands; a rule, if any, must be T0 (the reviewer's ideas: offsets to the cut EDGE, a
     fraction of the diagonal, a module that includes the hairline width).
  4. Cross-mark recurrence (a route that can add evidence where one mark cannot): LOG lists ring radii 0.83 (p021-02, inner),
     0.835 (p021-04), 0.82 (p021-11), and 0.89 for p021-09 - I have not checked what each measures (inner edge?
     centreline?). If some of them measure the same thing, test the single shared value 5/6 = 0.8333 on each with snap.py.
     Honest odds: ring radii on this page sit in a narrow band (~0.8-0.9), not across [0.05, 1], so each further hit at
     h = 0.005 has chance ~ 0.01/0.1 = 0.1, i.e. ~0.01 for two further marks - useful, not overwhelming. And 5/6 was picked
     AFTER seeing these numbers, so the marks already built only suggest it; the real test is the NEXT ringed mon on p.21:
     name 5/6 before fitting it. Note 0.82 is 0.013 away - outside h = 0.005 - so p021-11 may well fail.
- Confidence: HIGH for A (formulas and experiment read in the paper itself) and for the direction of D (plain counting; the
  uniform null is crude - designers do prefer simple values - so D bounds how much a hit proves, it does not say tidy values
  are wrong). MEDIUM for B/C as guidance (read in part; 3D scanner data, relation types differ from ours). LOW-MEDIUM for
  the exact thresholds in "Applies here" 4 (0.05 is a convention; h has not been measured on any mark yet - test 1 and the
  interval scan decide whether this changes any current verdict). I ran no fit and no verifier on any mark.

## 3. The mark measures its own photo distortion: second moments of an n-fold shape give the affine, no hull ellipse needed  (2026-12-05 23:39) [coached: tested]
- Sources (depth of reading stated for each):
  - READ (text layer, plus page images of p.3785-3786 for the equations, which the text layer drops): J. Flusser, T. Suk,
    "Rotation Moment Invariants for Recognition of Symmetric Objects", IEEE Trans. Image Processing 15(12), 2006 -
    https://library.utia.cas.cz/separaty/historie/flusser-rotation%20moment%20invariants%20for%20recognition%20of%20symmetric%20objects.pdf
    Read: sec. I-III up to Lemma 1a. NOT read closely: Theorems 3/3a (invariant bases) and the experiments.
  - READ IN PART (scanned pages 712-714 as images, eq. 1-24; NOT the tensor/rotation section or the conclusions): S.-C. Pei,
    C.-N. Lin, "Image normalization for pattern recognition", Image and Vision Computing 13(10), 1995 -
    https://scholars.lib.ntu.edu.tw/bitstream/123456789/155215/1/25.pdf
  - Through a summariser, formulas only: https://en.wikipedia.org/wiki/Image_moment (covariance, eigenvalues, orientation).
  - Project files read: tools/measure_radial.py, prep.py, symmetrise.py, builders/p021_12_cherry_blossom.py, reviews/p021-12.json.
  - LOCATED, NOT READ - attribute nothing to it (archive host refused, Springer paywall): T. Suk, J. Flusser, "Affine
    Normalization of Symmetric Objects", ACIVS 2005, LNCS 3708 pp. 100-107. By its abstract it is the closest paper to
    this block (affine normalisation that stays defined for n-fold objects). Worth a manual download by the user.
- Finding:
  A. SOURCED (Flusser-Suk). Complex moments of an image f: c_pq = integral of (x + iy)^p (x - iy)^q f(x,y) dx dy (eq. 1).
     Turning the image by alpha multiplies c_pq by exp(-i(p-q)alpha) (eq. 6). Lemma 1: if f has N-fold rotation symmetry
     about the origin, every c_pq with (p - q)/N NOT an integer is zero (proof: a turn by 2pi/N must leave c_pq unchanged).
     Second order: c_20 = (m20 - m02) + 2i m11 (from eq. 2) has p - q = 2, so for every N >= 3 it vanishes:
         m20 = m02  and  m11 = 0     - the covariance matrix of a 3-, 4-, 5-, 6-, 16-fold mark is a multiple of the identity.
     N = 2 gives no such constraint (2/2 is an integer). c_10 = 0 for all N >= 2: the centroid is the symmetry centre.
     Third order (c_30, c_21: p - q = 3 and 1): all zero unless N = 3, where c_30 survives.
  B. SOURCED (Pei-Lin). With f normalised to unit mass, centre C = (mean x, mean y) and covariance M = [[u20, u11], [u11, u02]]
     of central moments (eq. 3, 4, 9). Under an affine map x -> A x + b:  M' = A M A^T (Theorem 1, eq. 6).
     Eigenvalues l1,2 = (u20 + u02 +- sqrt((u20 - u02)^2 + 4 u11^2)) / 2 (eq. 11). "Compaction": rotate onto the eigenvectors
     (E), then scale the axes by c/sqrt(l1), c/sqrt(l2) with c = (l1 l2)^(1/4) so that size is kept (eq. 22-23); the result has
     covariance c^2 I, and "only [the] rotational problem remains unsolved".
  C. MY BRIDGE of A and B (two lines, stated in neither paper as far as I read; Suk-Flusser 2005 probably has it):
     the DRAWN mark has M = s^2 I (A, N >= 3). The photo applies an unknown affine A (see E for why affine is enough),
     so the photographed mark has M' = s^2 A A^T. Take the polar form A = S Q (S symmetric stretch, Q a turn): M' = s^2 S^2.
     So the stretch is read straight off the ink, with no fit, no hull and no neighbour:
         aspect  rho = sqrt(l1 / l2)            (long over short diameter of the distortion)
         long axis  theta = 0.5 * atan2(2 u11, u20 - u02)      (image x right, y down, same sense as the pixel grid)
         correction  S^-1 = (l1 l2)^(1/4) * M'^(-1/2)           (symmetric root: adds no rotation of its own)
     What is left is a turn and a scale, which fit.py's pose already absorbs. A round outline is NOT needed - that is the
     point: the hull ellipse is only the special case N = infinity of the same statement.
     Why moments suit 40-80 px scans: they are area sums (every ink pixel votes, sub-pixel by averaging), and an isotropic
     blur of width sigma adds sigma^2 I to M' (variances of a convolution add) - it cannot turn the axis, it only
     dilutes rho slightly, by about (rho - 1) * sigma^2 / s^2 (sigma ~1 px against s ~20-25 px: under 1% of the correction).
  D. MY ARITHMETIC - what a wrong affine does to an n-fold mark, and how to tell it from perspective. A leftover pure
     stretch of aspect 1 + 2d moves a point at polar angle phi radially by   dr / r = d cos 2(phi - phi0).
     A centre error or a perspective tilt moves it by  ~ e cos(phi - phi1)  (one lobe, not two). For the sakura the five
     tip radii r_k at phi_k = phi_first + 72k carry exactly these two patterns and nothing else: their 5-point DFT has
     index 0 (mean size), index +-1 (centre / perspective), index +-2 (affine stretch). So
         d   = (2/5) |sum r_k exp(-2i phi_k)| / mean r        e = (2/5) |sum r_k exp(-i phi_k)| / mean r
     answers the reviewer's open question in reviews/p021-12.json ("normalisation wrong, or perspective - the numbers do
     not yet tell which"). A stretch along x makes side petals long, the top petal shortest and the lower pair in
     between (cos of 36, 180, 108 degrees) - the same picture the reviewer describes ("wider than tall", "lower petals
     longer") - so a plain aspect error is a sufficient explanation; that is a hypothesis until measured.
     How big can it be? LOG: neighbours on p.21 have aspect 1.03-1.045 at 115-150 degrees. Borrowing aspect a at an angle
     off by D leaves a stretch of about 1 + 2 (a - 1) sin D: for 1.04 and 35 degrees that is 1.046, tips differing by up
     to 0.046 R ~ 1.8 px (METHOD F: 1 px = 0.025 R). Borrowing the right angle with aspect off by 0.015 leaves 1.015.
  E. MY ESTIMATE, low confidence (no page measurement behind it): a homography is x -> (A x + b) / (1 + v.x); inside one
     mark of radius R its non-affine part is of relative size |v| R, where |v| is the photo's scale change per pixel.
     If the scale drifts ~10% across the 1024 px page (a guess), |v| R ~ 0.0035 for R = 35 px: about 0.1 px at the rim.
     Consequence: per mark the photo is affine to well under a pixel; the AFFINE changes from mark to mark (that is what
     page curl and perspective look like locally). A per-mark 4-point perspective fit has nothing to hold on to at this
     size, while a per-mark affine is both needed and measurable. Third-order moments give the check: for N = 4, 5, 6, ...
     all of u30, u21, u12, u03 stay zero under ANY affine (A), so a clearly non-zero skew flags something non-affine -
     but lighting gradients, uneven ink and a neighbour's caption in the crop trigger it too, so read it as "look", not "perspective".
- Applies here (no existing tool changes; the hook is already there):
  - Step B2 PREP for non-round silhouettes (LOG: marks 3, 6, 10, 12). measure_radial.py already takes ASPECT="ratio,angle".
    Today that pair is BORROWED from a round neighbour; replace it by the pair MEASURED on the mark itself (C). A new small
    tool for the coach, e.g. tools/moment_aspect.py crop-args -> prints ASPECT, centroid, skew. Recipe: same crop, 8x
    upsample and lighting flatten as measure_radial (lines 7-9); ink weight = darkness clipped to 0..1 or the INK threshold
    mask; keep only the mark's own ink - the largest connected component(s) of the mask, or a disc round the centroid
    of radius 1.1 x the 98th-percentile ink radius (NOT the max radius: stray ink would set it) - and iterate
    centroid -> mask -> moments 2-3 times; then rho, theta as in C.
  - ANGLE CONVENTION - verify before use, a 90-degree slip doubles the distortion instead of removing it. As I read
    measure_radial.py lines 16-19, ASPECT "ratio,angle" treats the direction angle + 90 as the LONG one (it divides that
    direction by ratio). So pass ASPECT = "rho, theta - 90". Check once with a synthetic disc stretched 1.10 along x.
  - Weighting: second moments weight ink by r^2, so stray ink at the rim (caption dots, the next mark - METHOD B2 already
    lost 0.15 chamfer to one) and grey paper matter more than for the hull. Binarise or clip, mask to the disc, and say
    which was used. Anything isotropic that is added (blur, uniform grey) only dilutes rho: the method under-corrects
    rather than over-corrects. Uneven ink darkness across the mark is the one thing that can bias the axis: use the
    binary mask when the flattening is doubtful.
  - Round and ringed marks: keep the hull ellipse, but print the moment aspect of the normalised .scan.png next to it
    (should be 1.00). Two independent estimates of the same affine; their disagreement is a per-mark error bar that the
    pipeline does not have today - useful for block 2's question of how much noise a ratio must survive.
  - symmetrise.py searches a centre by brute force; the centroid of the ink (c_10 = 0) is the closed-form start value and a
    cross-check (METHOD D: p021-03 centre (3.5, -28.0) px - the centroid of the masked ink should land there).
  - Limits: needs N >= 3 - nothing for the 2-fold tomoe (p021-07) or for marks without rotation symmetry. It assumes the
    designer's drawing really is N-fold; a deliberately lopsided mark would be "corrected" into symmetry, so only use it
    where measure_radial's order spectrum and the eye agree on N. It removes the stretch only: a real 0.1 px perspective
    term, lumpy ink and JPEG noise stay.
- Test (new scratch tool only; nothing here was run by me - no number below is a measurement):
  0. CALIBRATION, decides whether to trust it at all. On marks that ARE round and were hull-normalised - line marks
     p021-01, -05, -09 and solid marks p021-02, -08 (N = 16, 6, 6, 4, 4; check in each spec/LOG row that no ASPECT was
     borrowed) - compute rho on the existing .scan.png. Expected 1.000. The spread of rho - 1 over these five IS the
     estimator's noise at this scan size. Ringed marks (p021-02, -09) pass almost by construction - the ring carries most
     of the r^2 weight and the hull fit already made it round - so ALSO compute rho on the interior only (ink inside
     r < 0.75): that figure is independent of the hull and is the honest one. Pass: all within about 1.00 +- 0.01
     (0.005 R at the rim, a fifth of a pixel). Fail: line marks scatter by 0.02 or more -> use it on solid marks only,
     or with the binary mask, and say so in METHOD.
     p021-10 (seven discs: solid, 6-fold, non-round hull, ASPECT borrowed) is NOT calibration; it is the cleanest TEST:
     run 1(a)-(c) on it with n=6 as well.
  1. p021-12 sakura (the mark the user rejected; reviewer: "first settle the scan"). (a) Compute rho, theta on the current
     shapes/p021/p021-12.scan.png = the residual left by the borrowed ASPECT. This pair is DIAGNOSTIC ONLY - do not pass
     it to prep.py (two stretches at different angles do not combine into one ratio and angle). (b) Compute rho, theta
     afresh on the RAW flattened crop [738, 336, 842, 440] of pages/p010.jpeg and re-run prep with THAT pair as ASPECT,
     into a SCRATCH prefix. (c) Model-free numbers first, before any
     refit: symmetrise.py n=5 copy_rms / asym (asym 0.83 today per METHOD F) and the five tip radii with d and e from D.
     Prediction, written before running: (a) gives rho between 1.02 and 1.05; after (b) d falls below 0.01 and copy_rms
     falls; e stays small. (d) Then the builder's own fit and tools/verify.py with the fitted POSE: chamfer 1.546 % R and
     missed 0.41-0.42 (reviews/p021-12.json) should move toward the reviewer's target (chamfer < 1.0, missed < 0.15), and
     the unexplained petal tilt psi (-4.3 in the review, -8.7 in the builder's PARAMS) should shrink if it was absorbed
     skew. rho(a) between 1.01 and 1.02 is inside the estimator's
     likely noise (test 0): undecided, judge by d and copy_rms only. FAIL conditions: rho(a) < 1.01, or d does not fall, or e > d (one-lobe pattern: then it is centre / perspective
     / an uneven crop, and this block does not explain the sakura - the petals are then unequal in the drawing or the page).
  2. p021-03 three petals (N = 3, off-centre, non-round; chamfer 0.95 % R with a fitted pose): same (a)-(c). Number that
     should move: copy_rms at n=3; chamfer only slightly. Also compare centroid with the fitted shift (3.4, -28.1) px.
  3. Cross-check of E on one round solid mark (p021-08): skew = sqrt(u30^2 + 3 u21^2 + 3 u12^2 + u03^2) / s^3 on the
     normalised scan; expected ~0. If it is clearly non-zero on a clean round mark, E's "affine is enough" is wrong for this
     photo and a page-level homography (from the page edges, topic pool) becomes the next block.
- Confidence: HIGH for A and B (equations read on the page; Lemma 1 has a three-line proof) and for C as mathematics
  (it is B applied to A). MEDIUM that it is accurate enough at 40-80 px on thin-line marks - r^2 weighting and uneven ink
  are real risks, which is why test 0 comes first. MEDIUM-LOW that a wrong borrowed ASPECT is the main reason the sakura's
  petals disagree: the size estimate in D says it CAN be (up to ~1.8 px), the reviewer's description fits the two-lobe
  pattern, but nobody has measured it. LOW for the magnitude in E (the 10% page drift is a guess).

## 4. Weigh the hairline instead of measuring it: width from integrated darkness, in linear light  (2026-12-06 12:30) [coached: tested - weighing adopted (tools/hairline.py), linear-light part undecided]
- Sources (depth of reading stated for each):
  - READ (text layer of the whole paper; equations of p.143-144 read from page images; eq. 4-6 on p.142 NOT legible in the
    text layer and not quoted): C. Steger, "Subpixel-Precise Extraction of Lines and Edges", ISPRS Archives XXXIII part B3,
    2000, pp. 141-156 - https://www.isprs.org/proceedings/XXXIII/congress/part3/141_XXXIII-part3.pdf (it repeats the main
    results of his PAMI 1998 "An Unbiased Detector of Curvilinear Structures", which I could NOT fetch - attribute nothing to it).
  - READ (4 pages, text layer): M. Hagara, P. Kulla, "Precise Edge Detection in 1-D Images for Contactless Measurement of
    Object", MEASUREMENT 2013, Smolenice, pp. 311-314 (PDF fetched by an earlier researcher run, URL not recorded; the erf
    edge model, eq. 16-19, tables 1-2). Their fuller paper (Radioengineering 20(2), 2011) is cited there, NOT read.
  - Through a summariser, formula and one sentence only: https://en.wikipedia.org/wiki/Equivalent_width
  - Through a summariser: https://docs.imatest.com/docs/sfr_instructions2 (slanted-edge SFR: linearise first, LSF = derivative of the edge).
  - Project files read: tools/fit.py, measure_radial.py, prep.py, builders p021_06 and p021_08, reviews/p021-06, -08, -10, METHOD E/F.
  - NOT reachable (do not cite): Steger's TUM report FGBV-96-03, the scispace copy of PAMI 1998, PMC7700731 (sub-resolution vessels).
- Finding:
  A. SOURCED (Steger 2000). A line is two step edges 2w apart ("bar-shaped profile", eq. 2); seen through a Gaussian of width
     sigma its edges are found as the zero crossings of the second derivative, and the width read that way is ALWAYS biased:
     "the line width is always biased" (conclusions), "always too large for bar-shaped lines" (sec. 2.3). The bias depends only on
     w/sigma ("scale-invariant system"), so it can be inverted, but only by a tabulated numeric function (he also advises
     sigma > w/sqrt(3) so that lines are salient, and searches +-2.5 sigma for the edges). In short: for a line thinner than the blur, geometry (where the edges
     appear to be) does not give the width without knowing sigma.
  B. SOURCED (Hagara-Kulla eq. 16). A blurred straight edge is fa(x) = (k/2) [erf((x - l) / (sqrt2 sigma)) + 1] + h: four
     numbers - low level h, step k, place l, blur sigma - fitted by least squares on ~31 samples across the edge. Measured
     scatter of l on real photos: 0.03 px at sigma 0.84, 0.04 at 1.5, 0.06 at 2.2, 0.09 at 4.25 (table 2). So one clean
     straight edge gives the photo's sigma AND the two plateau levels k, h that Finding C needs.
  C. SOURCED idea, MY TRANSFER. Spectroscopy's equivalent width W = integral of (1 - F/Fc) = "the width of the rectangle
     which has the same area" as the dip; it measures what the line removes "regardless of the broadening" or of a poor
     detector (Wikipedia). Same statement for a hairline (my derivation, two lines): the photo is the drawing convolved with
     a blur whose kernel has unit area, and convolution keeps the integral. Cut across a hairline of true width W, far from
     other edges, with plateau levels L_ink and L_paper read nearby:
         W = integral over x of (L(x) - L_ink) dx / (L_paper - L_ink)          (white hairline in ink; swap roles for a dark line)
     exactly, for ANY blur shape or width, any sub-pixel position, any resampling (cubic upsampling and warpAffine keep area
     sums). The same profile gives the blur for free from its second moment:  var(x) = sigma^2 + W^2 / 12.
     What geometry sees instead (bar convolved with a Gaussian, standard result): depth at the middle =
     erf(W / (2 sqrt2 sigma)) = 0.20, 0.38, 0.55, 0.68 of full contrast for W/sigma = 0.5, 1, 1.5, 2 - a hairline as wide as
     the blur never gets beyond 38% - and the edge-based width tends to 2 sigma, not to W, as W -> 0 (my limit of the
     second-derivative zero crossings; consistent with Steger's "always too large"). Depth mixes W and sigma;
     the area does not.
  D. MY DERIVATION - what fit.py does with a hairline. fit.py blurs the sharp render by SIG (4 px at 512 = 0.018 R) and
     compares with the UNblurred scan, so SIG stands in for the photo's sigma. For a thin line the least-squares match of
     W_fit g_SIG to W_true g_sigma gives   W_fit = W_true * sqrt2 SIG / sqrt(SIG^2 + sigma^2):
     true sigma 3 / 4 / 5 / 6 px -> factor 1.13 / 1.00 / 0.88 / 0.78. A hairline's fitted width is therefore hostage to SIG
     (METHOD E8 found SIG harmless for ring radii - true for edge PLACES, not for sub-blur WIDTHS). And with the amplitude `a`
     solved per evaluation, a pure line mark has only the product a W to offer: that is the "stroke shrinks to half" lesson.
  E. SOURCED rule, MY ARITHMETIC - the gamma trap. Blur happens in light; a JPEG stores about light^(1/2.2). Imatest: "To
     obtain the correct MTF, Imatest must linearize the pixel levels - the camera's gamma encoding must be removed"
     (default assumption 1/2). Our scans, darkness() and the blurred loss all work on ENCODED values. Division by the
     background (flatten) commutes with a power law, so linear light is simply L = (flattened value)^2.2. Consequences,
     computed for ink reflectance 5-15% and paper 80% (assumed, not measured), gamma 2.0-2.2:
       - integrating ENCODED darkness over a white hairline in ink reads it 1.35-1.65x too wide at W = sigma (1.3-1.5x at
         1.5 sigma, up to 1.9x at 0.5 sigma); a dark line on paper reads 0.64-0.76x, i.e. a quarter to a third too thin;
       - every ink EDGE appears shifted into the ink. With encoded plateau levels p, i and m = (p + i)/2, the half-way
         crossing sits at  delta = -sigma * Phi^-1(f),  f = (m^g - i^g) / (p^g - i^g)  -> delta = 0.25-0.43 sigma, about
         0.005-0.009 R if sigma = 0.02 R. Solid ink shrinks by delta all round; two shapes that TOUCH in the drawing show a
         white gap of up to 2 delta = 0.010-0.017 R.
     WHICH SPACE the blur lives in is NOT known for these scans: the lens blurs light (linear), but the downscale to
     ~1024 px, the JPEG and our own 8x cubic upsample blur ENCODED values and may dominate. Until test 1 settles it,
     W at G=1 and W at G=2.2 are a bracket, not a value. The discriminator: a blurred straight edge is a symmetric erf
     (B) only in the space where the blur happened; in the other space it is lopsided.
     That is a HYPOTHESIS for three things already in the files: the "ink drawn 0.01 R inside" skeleton-plus-gap of p021-10
     (g = 0.025), the hairline between the lenses of p021-08 (g = 0.028), and LOG's "centreline ~0.975 of the hull". Part or
     all of each may be photo tone curve, not drawing. Nobody has measured it; a camera's real tone curve is not a pure
     power law, so 2.2 is itself approximate.
- Applies here (a NEW small tool for the coach, e.g. tools/hairline.py; no existing tool changes; I edit no code):
  - Input: the .scan.png, the fitted POSE, and for each hairline two end points in spec units (read from the spec's own
    cut polys). Convert the scan to linear light first: v = png * 1.05 / 255 (prep's scaling), L = v^G, env G default 2.2,
    G=1 = today's behaviour. Take perpendicular profiles +-0.08 R every scan pixel along the line, skip 0.06 R (3 sigma)
    at both ends and next to any other cut, average along the line (that IS the oversampled averaged edge of the slanted-edge
    method, with the line tilt giving the sub-pixel phases). L_ink / L_paper = medians of the profile's flat outer parts
    (+-0.05..0.08 R) give ONE level only - L_ink for a white hairline inside a solid, L_paper for a dark stroke on paper.
    The other level comes from elsewhere: L_paper from paper outside the mark at least 3 sigma from any ink; L_ink for a
    dark stroke from the nearest solid area wider than 6 sigma (a ring, a disc) - weaker, say so.
  - Print per line: W (formula C), sigma from the second moment, depth, and W at G=1 beside W at G=2.2.
  - Use: W replaces the "fit-only" hairline numbers of METHOD F (p021-06 w, p021-04 pen .015, p021-09 bars .02, p021-02
    channels .03). It is a MEASURED opening still (A2c) - but measured with an error bar from the copies, and no longer
    tangled with SIG. Then set SIG to the measured sigma for that mark instead of 4.
  - Honest wording: this is the width of the PRINTED, photographed gap (ink spread included), not the designer's pen.
  - Larger consequence if E holds: fit and verify on a linearised scan (one extra line where the scan is loaded, as a NEW
    variant fit_lin.py - coach's call). Expect gaps to shrink and solid outlines to grow by ~delta.
- Test (scratch only; nothing here was run by me - every number below is a prediction, not a measurement):
  0. SYNTHETIC, decides trust. Render p021-06's stored spec at 512 with w = 0.010, 0.022, 0.034. (a) Blur in light: treat
     the render as LINEAR reflectance (ink 0.08, paper 0.8), blur sigma 3, 4 and 6 px, then encode ^(1/2.2). The tool with
     G=2.2 must return each w within 0.002 R at every sigma and the sigma within 0.5 px; with G=1 it must read about 1.4x
     too wide (confirms E's arithmetic). (b) Blur after encoding: encode first, then blur. Now G=1 must return w and
     G=2.2 must read too NARROW. Fail = the tool, not the idea: fix window / plateau choice before touching a real scan.
  1. WHICH G - run before any width is believed. Average the profile across one long straight outer side of p021-06's
     square (and one side of a p021-02 square), fit eq. 16 (four numbers) to it after L = v^G for G = 1.0, 1.4, 1.8, 2.2,
     and keep the G with the smallest residual; check on the synthetic pair 0a / 0b that this picks 2.2 and 1.0. The
     fitted sigma at that G is the photo's blur. If the residuals do not separate the G values (differences inside the
     side-to-side scatter), say so: the width then stays a bracket [W(G_low), W(G_high)].
  2. p021-06 (primary: eight straight white hairlines in solid ink, 0.29 R apart = ~15 sigma, each ~0.55 R long; today
     w = 0.022 with strict interval [0.009, 0.034], h = 0.0125). Measure W on the 8 cuts separately at the G of test 1.
     Numbers that should move: (i) the uncertainty - standard deviation of W over the 8 cuts under 0.003 R, four times
     tighter than h; (ii) the value - if test 1 says G near 2.2, W lands LOWER than 0.022, near 0.014-0.018; if it says
     G near 1, W stays near 0.022 unless SIG was wrong (D); (iii) second-moment sigma within 20% of test 1's erf sigma,
     between 3 and 6 px. FAIL conditions, fixed now: scatter over the cuts >= 0.006 R (no better than the fit); or short
     and long cuts disagree systematically by more than 0.004 (ends/crossings leak in, or the cuts really differ); or the
     bracket W(G=1)..W(G=2.2) is all that can be said AND it is wider than today's interval.
  3. Gap-as-artefact, p021-10 and p021-08 - ONLY if test 1 picks G clearly above 1. fit.py / interval.py on a linearised
     COPY of each scan in scratch (never run a builder that ends in save(); p021-10 is NOSAVE=1 only, METHOD F). Refit g.
     Prediction: p021-10 g falls from 0.025 to 0.008-0.015. Decision rule: if the refitted strict interval of g contains
     0, the note becomes "touching; the scan cannot tell the gap from the photo's tone curve" - one measured number less;
     if it excludes 0, the gap is in the print and stays measured (at its new value). No h is on record for p021-10's g.
     p021-08's g already has the interval [0.008, 0.049] (h ~0.02): a move of 0.01-0.02 cannot be told apart there, so
     p021-08 is reported, not judged.
- Confidence: HIGH for C as mathematics (area is kept by any unit-area blur) and for A/B as read. HIGH that encoded
  values bias sub-blur widths in the direction stated (convexity: holds for any gamma > 1); MEDIUM-LOW for the SIZE in E -
  ink/paper reflectance, veiling glare and the camera's tone curve are assumed, so the 1.35-1.65x and 0.25-0.43 sigma
  ranges could be off by half, and E does not apply at all if the blur is mostly digital (after encoding): the right G is
  unknown until test 1 is run. Test 0 checks the arithmetic, tests 1-3 check the photo. MEDIUM that W's scatter beats the
  fit's interval at 8 x ~25 raw pixels of hairline: plateau level and flatten errors (a few % of W) should dominate, not
  pixel noise, but the JPEG's 8x8 blocks and sharpening may add structure I have not looked at. LOW that the whole 0.025 /
  0.028 gaps are artefact: the reviewer SAW a gap in the 12x zoom, and a gap smaller than 2 delta cannot be told from none.

## 5. Which symmetry, and what is the smallest part? Order by a nested test, mirror by a flip residual, unit by orbit counting  (2026-12-06 13:10)
- Sources (depth of reading stated for each):
  - READ (text layer of sec. III-VI; the equations of p.2201-2202 from page images; NOT sec. II, VII, nor eq. V.3 and the
    figures' numbers): Y. Keller, Y. Shkolnisky, "A Signal Processing Approach to Symmetry Detection", IEEE Trans. Image
    Processing 15(8), 2006 - https://yosikeller.github.io/publications/pdf/2d_symmetry_detection_final_2columns_V5.pdf
  - READ IN FULL (2 pages): K. Kanatani, "Comments on 'Symmetry as a Continuous Feature'", IEEE PAMI vol. 19, 1997, pp. 246-247 -
    https://iim.cs.tut.ac.jp/member/kanatani/papers/PAMIzabro.pdf . The paper it comments on (Zabrodsky, Peleg, Avnir, PAMI
    1995) was NOT found as a PDF - attribute nothing to it beyond what Kanatani quotes.
  - READ (text layer, sec. 1-4; the result plots are not legible in it): S. Derrode, F. Ghorbel, "Shape distance for rotation
    estimation and rotational symmetry detection in gray-level images", EUSIPCO 2002 -
    https://new.eurasip.org/Proceedings/Eusipco/2002/articles/paper015.pdf (their 2004 Signal Processing paper: NOT read).
  - Through a summariser, single sentences only: https://en.wikipedia.org/wiki/Point_groups_in_two_dimensions ,
    https://en.wikipedia.org/wiki/Fundamental_domain , https://en.wikipedia.org/wiki/Group_action
  - Project files read: tools/measure_radial.py, symmetrise.py, the `symmetry` field and every `repeat` block of the 13 specs.
- Finding:
  A. SOURCED (Keller-Shkolnisky). (1) "If an image has rotational symmetry of order N, then it either has reflectional
     symmetry of order N or has no reflectional symmetry at all"; with mirrors, the axes are alpha_0 + j*180/N, j = 0..N-1
     (sec. III.A, IV.A) - one axis every 180/N degrees. (2) Lemma IV.3: the flipped image is the original TURNED by 2*alpha_0,
     so the axis is found by registering the image to its own mirror image; this "reflectional correlation" has N periods,
     and "the image has to be flipped around an axis which is not a symmetry axis" or nothing can be read. (3) The order is
     the number of periods of an angular correlation (eq. IV.3), read from its spectrum - but the peak alone is not trusted:
     in their Fig. 9 (numbers from its caption) the spectrum says 3, and "by checking for N and 2N" (turning the image by
     both angles and comparing) the true order 6 is found; on a real photo the plain FFT of the correlation "results in a wrong estimate of the dominant
     frequency". Working on the Fourier magnitude (to be free of the centre) makes odd N look like 2N as well.
     (4) Centre (Algorithm 2): turn the image by 360/N, measure the leftover shift by phase correlation; the centre is the
     fixed point of "turn + shift".
  B. SOURCED (Derrode-Ghorbel). An image is P-fold when f(r, t) = f(r, t + 360 l/P) "and P is the largest integer" for which
     that holds (eq. 10); then its angular Fourier coefficients are zero for every k that is not a multiple of P; and the
     squared distance between the image and itself turned by b is  E(b)^2 = sum over k of 2 (1 - cos k b) * P(k)  (eq. 11),
     P(k) = the energy in angular harmonic k (summed over radius). Minima of E(b) mark the folds.
  C. SOURCED (Kanatani 1997). Symmetries are NESTED: "C8 symmetry implies C4 symmetry, which implies C2", so a figure is
     always at least as close to the weaker class: "a quadrangle is never judged to be a square". Choosing the symmetry
     with the smallest residual therefore always returns the weakest one. His cure (geometric AIC): with SD = the residual
     ("symmetry distance") and f = the number of free numbers of each class, a polygon of n vertices is given the STRONGER
     class A inside B when     SD_A / SD_B  <  1 + 2 (f_B - f_A) / (2n - f_B)        (eq. 1)
     (square vs rectangle: 5/3; C6 vs C2 for a hexagon: 3; C6 vs C3: 5/3 - his worked numbers).
  D. SOURCED, one sentence each (Wikipedia): the finite point groups of the plane are C_n (n turns) and D_n (n turns + n
     mirrors); for even n the mirror lines fall into 2 families (vertex-to-vertex and edge-to-edge), for odd n into 1;
     a fundamental domain holds exactly one point of every orbit, "there are many ways to choose" it, and for an n-fold
     rotation it "is a sector"; orbit-stabiliser: (number of copies of x) = |G| / |those elements of G that fix x|.
  E. MY BRIDGE to our tools (derivations, in no source above):
     1. symmetrise.py already measures B. Its noise_floor F(n) (mean squared difference of the n copies from their mean)
        is, by Parseval, the energy in the harmonics that are NOT multiples of n: F(n) ~ sum of P(k) over k with n not
        dividing k. Three consequences. (i) m divides n => F(m) <= F(n), and F(1) = 0 (LOG: "n=1 prints 0"): the smallest
        floor is no test - that is C. (ii) A mark with NO symmetry does not give a large constant: with a smooth spectrum
        F(n) ~ (1 - 1/n) E, E = all energy outside harmonic 0. So `asym` has no universal threshold (0.83 on the true n = 5
        of p021-12, as quoted in block 3), and since its denominator includes harmonic 0, any ring or disc makes every n look good.
        (iii) measure_radial.py's `order` is the single strongest harmonic of the darkness averaged between .35 and .75 R. The
        order is the common divisor of ALL harmonics that carry signal (B: "largest P"), not the strongest one; a mark whose
        fundamental is weak can be read as 2n or 3n. And once the radius is averaged away a chiral mark can give a
        mirror-symmetric angular profile: that profile can refute a mirror, never confirm one.
     2. ORDER, nested rule (C's eq. 1 carried over; with K harmonics a ring of pixels has 2K + 1 numbers, a C_n model
        1 + 2K/n of them, and K cancels). For m dividing n, at ONE fixed centre, call the mark n-fold rather than m-fold when
            F(n) / F(m)  <  1 + 2 (n - m) / (n (m - 1))          doubling m -> 2m:  < m / (m - 1)
        2 -> 4: 2.00   3 -> 6: 1.50   4 -> 8: 1.33   5 -> 10: 1.25   6 -> 12: 1.20   8 -> 16: 1.14   16 -> 32: 1.067
        (pure noise beyond m-fold would give (1 - 1/n)/(1 - 1/m): 1.033 for 16 -> 32; the rule allows twice that excess).
        In words: the harmonics that separate n from m may be at most twice as strong as those that belong to neither.
        m = 1 cannot be tested this way (F(1) = 0). "Any symmetry at all?" needs a placebo instead: q(n) = F(n) / F(n'),
        n' a nearby order sharing no factor with n (5 or 7 for 6; 3 or 5 for 4; 15 or 17 for 16). By (ii) q is ~1 when there
        is nothing n-fold and falls toward the noise share when there is. Order = the largest n that passes up its whole
        divisor chain from an n whose q is clearly below 1.
     3. MIRROR, with the tool as it is. symmetrise.py with a mirror angle phi averages 2n copies; that floor splits exactly:
            F(n, phi) = F(n) + A(phi),   A(phi) = mean square of the part of the n-fold average that is ODD across the axis phi.
        Scan phi over one period [0, 180/n) (A.1); the axis is the minimum. The same nested rule (a mirror halves the free
        numbers, as doubling n does):  D_n rather than C_n when   A(phi_min) / F(n) < 1 / (n - 1).   For a chiral mark A(phi)
        averages over phi to half the n-fold average's energy outside harmonic 0, so the decoy angles of the same scan give the null level for free.
        n = 1 (mirror only) again has no nested test: compare A(phi_min) with A at the decoy angles.
     4. UNIT. C_n: a sector of 360/n whose boundary is FREE - any curve from the centre outwards and its turned copy; run it
        through paper and the unit is a whole part (one comma of the tomoe, not a half-disc). D_n: the wedge of 180/n between
        two neighbouring mirror axes, boundary FORCED. Even n: the wedge runs from an axis of one family to one of the other
        (through a tip, through a gap); odd n: every axis is a tip at one end and a gap at the other. Take as `mirror` the
        axis ray with more ink on it, so half -> mirror -> one whole part -> repeat n. Copies of any part = |G| / |stabiliser|,
        |G| = n or 2n: a part on no axis of a D_n mark has 2n copies (n mirrored pairs); a part cut in two by an axis has n,
        each a half + its mirror; a part every turn maps to itself (ring, centre disc) has 1 - README's "whole by nature".
     5. Centre in closed form (A.4): t = shift between the scan and the scan turned by b = 360/n about the image centre o;
        centre c = o + (I - R_b)^-1 t. Error gain 1 / (2 sin(180/n)): 0.5 (n=2), 0.58 (3), 0.71 (4), 1.0 (6), 2.6 (16).
     LIMITS of 2-3, stated now: K cancels only if the noise is spread evenly over the harmonics. It is not: a centre error
     puts energy at jn +- 1, a leftover photo stretch at jn +- 2 - and a stretch keeps 2-fold symmetry exactly while it breaks
     4-, 6-, 16-fold, so every even-n mark is biased toward "2". Pixels are correlated (as in block 2, item 5). Treat the
     thresholds as provisional and the placebo levels as the scale that counts.
- Applies here (a new tool is the coach's call; tests 1-2 need no new code; I edit no code):
  - Possible NEW tool, e.g. tools/find_unit.py scan.png -> centre, table of floors per n, chain verdict, mirror profile,
    group, wedge, suggested `repeat`.
  - METHOD B4 "FIND THE UNIT": n is today taken from measure_radial's strongest harmonic and the mirror by eye. Replace the
    decision by E.2 (order) and E.3 (mirror + axis); keep measure_radial's order as the first candidate only. Always on the
    normalised .scan.png (own ASPECT where E11 adopted it), and with ONE centre for all n: symmetrise.py re-searches the
    centre for every n unless CENTRE is set, and then the floors are not nested.
  - "Part first": the group fixes the part. As the specs stand, only p021-04 (mirror 90) and p021-12 (n 5, mirror 90)
    declare a mirror; p021-01, -02, -03, -08, -09, -10, -11 declare n only, though by their names I expect all seven to be
    D_n (an expectation, not a measurement). Where E.3 confirms the mirror, the unit is HALF of today's: half a petal /
    half a square / half a lens, mirrored, then repeated - README's own rule ("mirror-symmetric units should be modelled as
    a half and mirrored"). Where it does not (p021-07; perhaps the interlaced p021-05 and -06) the part is a whole sector
    with its boundary in the paper.
  - E.4's count is a lint the coach could add to check_spec.py as a NEW check: a step with repeat {n, mirror} must list
    unit x 2n items (unit x n if the unit straddles the axis); a per-part step that lists n copies but no `unit` is the fault
    the README already names.
  - Fitting: a D_n mark can be averaged over 2n copies (`symmetrise.py scan n out phi_min`) before fitting the half-unit -
    twice the copies of today's n-fold average.
- Test (scratch outputs only; nothing here was run by me - every number below is a prediction):
  0. SYNTHETIC first. Render the stored specs of p021-08 (expected D_4), p021-07 (C_2: must REJECT every mirror) and
     p025-02 (no symmetry: must return n = 1) at 512, blur 4 px, add noise; then again with the centre moved 2 px and with a
     stretch of 1.02. Rules E.2 / E.3 must return the right group on the clean set; the stretched set shows how far
     F(4) / F(2) rises - that is the size of the bias named under LIMITS. Fail here = fix the recipe before any scan.
  1. ORDER on the 12 scans of p.21 + p025-02. Per mark: ONE centre that does not depend on n - the ink centroid of the
     .scan.png (block 3.A: it is the symmetry centre for every N >= 2; moment_aspect.py prints it), as a px offset from
     (256, 256). Do NOT take the centre symmetrise finds at the declared n: it minimises F at that n only and tilts every
     ratio toward the label under test. Then
     `CENTRE=dx,dy python tools/symmetrise.py <scan> n x.png` for n = 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 17, 32; keep
     noise_floor = F(n). Apply E.2. Truth = each spec's `symmetry` field: 16, 4, 3, (2), 6, 4, 2, 4, 6, 6, 4, 5. p021-04 is
     a control, not scored: its spec repeats by mirror only - look at the zoom and write down whether a half-turn maps the
     crossed feathers onto themselves BEFORE running. Baseline: the `order` measure_radial prints for the same 11 crops
     (not on record; recompute). Number that should move: marks with the right order out of 11. Predictions: E.2 gives
     11/11; the tight calls are p021-01 (F(32)/F(16) above 1.067 - the back row has no spokes) and p021-09 / -10
     (F(12)/F(6) above 1.20); p025-02 has q ~ 1 for every n. FAIL, fixed now: E.2 right on fewer marks than the baseline,
     or on fewer than 10 of 11, or wrong on any clean solid (p021-02, -08, -10), or p025-02 returned as n >= 2.
  2. MIRROR. Same centre; `symmetrise.py <scan> n x.png phi` for 8 values of phi across [0, 180/n) (finer round the
     minimum); A(phi) = floor - F(n). Report A_min / F(n) against 1/(n - 1), and A_min / median A (the placebo). Expected
     D_n: p021-01, -02, -03, -08, -09, -10, -11, -12. Expected NO mirror: p021-07. Undecided: p021-05, -06 (interlacing
     would make them chiral) - decide in the 12x zoom and write it down before running. p021-04: n = 1, expect one axis near
     90. Axis check on the two marks that declare one (p021-12, -04): phi_min within 2 degrees of 90 (4 for the irregular
     sakura; mind the angle convention - symmetrise measures phi clockwise from +x on screen). Predictions: A_min / median
     below 0.2 for the eight D_n marks, above 0.5 for the tomoe. FAIL: the tomoe's ratio lies inside the range of the D_n
     marks - then the flip residual cannot tell a mirror at this size and the mirror stays a by-eye decision, said so in METHOD.
  3. PAYOFF, one mark, only if 1-2 pass: p021-08 (four lenses, one hairline). NOSAVE=1 variant of the builder with the unit
     = half a lens + `mirror`; fit on the 2n-copy average, verify on the original. Numbers: verify_fill IoU / edge unchanged
     within 0.002 / 0.02 (the model is the same shape), items in the unit step halved, and the noise_floor of the 8-copy
     average printed beside the 4-copy one. If the score DROPS, the print is not mirror-symmetric to within the scan: keep n only.
- Confidence: HIGH for A-D as read (short statements, two of them with worked numbers) and for E.1 (i)-(ii) and the split
  F(n, phi) = F(n) + A(phi) as mathematics (Parseval; bilinear resampling in symmetrise.py makes them hold only approximately).
  MEDIUM that the nested thresholds of E.2 / E.3 separate the cases on 40-80 px scans: Kanatani's rule is for independent
  vertex noise, mine assumes noise spread evenly over harmonics, and misregistration noise sits next to the signal harmonics -
  thin-line marks (p021-01, -05, -09) are where it will fail first. MEDIUM-LOW for the predicted ratios in tests 1-2 (no
  spectrum of any scan was computed). LOW that this changes the ORDER of any page-21 mark - I expect the declared orders
  to stand (p021-04's "2" is the one I doubt); the expected gains are the mirror decision for seven specs, a rule that does not need the eye on later pages, and
  a "no symmetry" answer for marks like p025-02.

## 6. Rectify the page once: on p013 the builders' numbers are consistent with a TILTED FLAT page - one vanishing point + one scale, three numbers for the whole page  (2026-12-06 13:28)
- Sources (depth of reading stated for each):
  - READ (text layer of sec. 1-5; the matrices and circle formulas of sec. 2 from a page image; NOT sec. 6 results): D. Liebowitz,
    A. Zisserman, "Metric Rectification for Perspective Images of Planes", CVPR 1998 -
    https://www.robots.ox.ac.uk/~vgg/publications/1998/Liebowitz98/liebowitz98.pdf
  - Through a summariser (model, objective, timings, the author's stated limitation): M. Zucker, "Page dewarping", 2016 -
    https://mzucker.github.io/2016/08/15/page-dewarping.html
  - Through a summariser, first 100 000 characters only, formulas garbled and re-assembled by it (use as "what the method needs",
    not for exact equations): US patent 9305211, text-line dewarping on a polynomial cylinder (inventors not checked by me) - https://patents.google.com/patent/US9305211
  - Through a summariser, formula only: https://en.wikipedia.org/wiki/Coons_patch
  - Project files read: logs/builderA.md, builderB.md, builderD.md, METHOD.md, pages/p013.jpeg (LOOKED at, at 1024 px; nothing measured by me).
  - LOCATED, NOT READ - attribute nothing to them (paywall, 403 or host down): Cao, Ding, Liu, "A Cylindrical Surface Model to
    Rectify the Bound Document Image", ICCV 2003 (and their ICDAR 2003 paper); Fu et al., "A Model-based Book Dewarping Method Using
    Text Line Detection", CBDAR 2007; Stamatopoulos et al., "Goal-oriented rectification of camera-based document images", IEEE
    TIP 20(4), 2011; Meng et al., "Active Flattening of Curved Document Images via Two Structured Beams", CVPR 2014; Kim, Koo, Cho,
    Pattern Recognition 48(11), 2015. Known to me by title / abstract only (the first two are the cylinder-model papers by
    their titles); the cylinder formulas in D.4 are therefore MINE.
- Finding:
  A. SOURCED (Liebowitz-Zisserman). A photo of a flat page is a homography x' = H x; it "is determined uniquely if the Euclidean
     world coordinates of four or more image points are known" - but four known points are not needed. H = S A P (their sec. 2):
         P = [[1,0,0],[0,1,0],[l1,l2,l3]],  (l1,l2,l3) = the page's vanishing line     (removes the perspective; 2 numbers)
         A = [[1/b, -a/b, 0],[0,1,0],[0,0,1]]                                          (removes stretch and shear; 2 numbers a, b)
         S = turn + scale + shift (pose).
     Parallel lines of the page meet at a vanishing point, v = l_1 x l_2 (cross product of two imaged lines; with more lines they
     fit v by least squares on the line END POINTS, which "substantially improves the accuracy"); two vanishing points span
     the vanishing line. After P the image is right up to an affine map; a, b then need TWO pieces of metric knowledge, each a
     circle in the (a, b) plane: a known angle (centre ((p+q)/2, (p-q)/2 cot t), radius |(p-q)/(2 sin t)|, p and q the two line
     directions; for a right angle the centre lies on the a-axis), two equal angles, or a known length ratio.
  B. SOURCED through summaries - the curled-page family, and what it costs. Zucker: the page's horizontal cross-section is "a
     cubic spline whose endpoints are fixed at zero", set by its two end slopes; pose = rotation + translation; keypoints every ~20 px
     along detected TEXT LINES; minimise their reprojection error with Powell's method: 104-600 parameters, 4-25 s a page. Its
     author states it does not repair horizontal compression where the page is steep (the spline is not parameterised by arc
     length). Patent 9305211: cross-section z = g(x) = sum a_m x^m, three camera angles, focal length f read from EXIF, cost =
     squared departure of each rectified text line from one height l_k (then evenness of line spacing). Both need (i) many long
     text lines ON THE PAGE BEING FIXED and (ii) f. Coons patch (Wikipedia): a surface from four boundary curves,
     C(s,t) = (1-t) c0(s) + t c1(s) + (1-s) d0(t) + s d1(t) - [bilinear blend of the four corners].
  C. WHAT p013 OFFERS (looked at, not measured). The mark page (left) has NO text block: 15 marks, three 4-line captions at the
     foot, a thin printed vertical rule at x ~ 185 running nearly the page height, the top and bottom paper edges (~380 px each),
     the fold. Its left edge is under the page stack and a thumb, so "four page corners" do not exist here. The right page's
     text block lies on a different surface and cannot rectify the left page. So text-line dewarping (B) has nothing to hold
     on to; lines (edges, rule, caption baselines) and round marks are what there is.
  D. MY DERIVATIONS (in no source above).
     1. The special case the builders describe - "verticals stay upright, horizontals slope" - is A with the vertical vanishing
        point at infinity: ONE finite vanishing point V = (xv, yv) for the horizontals. With u = x - x0 (any origin), v = y - yv
        (height above/below the level line through V), d = xv - x0 and w(u) = 1 / (1 - u/d):
            u' = u w,   v' = v w            (this IS P; lines through V become level, verticals stay vertical)
            X = c u',   Y = v'              (this is A with one number c; a second, a small shear, only if a round mark asks for it)
        Local 2x2 at a mark:  J = [[c w^2, 0], [v w^2 / d, w]].  Read off it:
            slope of a printed horizontal at (x, y)  = atan( (y - yv) / (x - xv) )
            photographed aspect of a true circle (tall / wide) = c w(u), i.e.  aspect(x) x page height h(x) = constant,
            because h(x) is proportional to (x - xv) and w to its inverse. A ring is narrower where the page looks shorter.
     2. WHERE THE HORIZONTAL SCALE c COMES FROM. Edges, the rule and baselines give V, hence every slope and the RATIO of the
        stretch between columns - never its size: with verticals parallel in the photo, f cannot be had from the two
        vanishing points (the orthogonality condition degenerates), and A needs metric input. Three honest sources: (i) two
        printed lengths, one across and one down, measured with a ruler on the real book (I do not supply the book's format
        from memory); (ii) EXIF f plus the tilt: c w = Z / (D cos t), tan t = f h'/h (t = page tilt, h' = dh/dx); (iii) a mark
        known to be round - my bridge of A's "known length ratio" to block 3: in the P-rectified crop the ring's second moments
        give c (and the shear) as S^-1 = M'^(-1/2). (iii) uses up that ring: its own roundness afterwards proves nothing.
     3. CHECK AGAINST THE BUILDERS' NUMBERS (arithmetic on their logs + sizes read by eye off the picture, +-10 px; a
        consistency check, not a measurement). Edges slope -3.5 / +3.6 deg, page ~650 px tall at x ~ 320:
        xv ~ 320 - 650 / (tan 3.5 + tan 3.6) ~ -4900;  yv ~ 385 (builderA: slope 0 at mid-page).
        - Rings: aspect(270) / aspect(476) predicted (476 + 4900) / (270 + 4900) = 1.040; logged 1.069 / 1.034 = 1.034. The plane
          explains the difference between the two columns to ~0.5 %.
        - Middle column (x ~ 370): 1.069 x 5170/5270 = 1.049 from the left ring, 1.034 x 5376/5270 = 1.055 from the right one.
          builderA's interpolated 1.052 is right; builderB's page-wide 1.0334 leaves 1.5-2 % in p026-08, -09, -10 (p026-09's
          log says "2.6 % taller than wide"). That is the inconsistency between the two builders, with a size.
        - Slopes, predicted by atan((y - 385)/(x + 4900)) against builderA's measured: 02 -1.7 / -1.4; 03 -0.6 / 0; 04 +0.6 / 0;
          05 +1.6 / +1.7; 07 -2.1 / -3.0 (his estimate); but 01 -3.0 / -1.3 and 06 -3.1 / -4.7. Five of seven within 0.6 deg (07
          is an estimate); 01 and 06 are off by +1.7 and -1.6 deg, opposite ways at the same height in neighbouring columns.
          Either the top of the page bows (flat at the left, steeper toward the fold) or it is the reading error of a slope on a
          55 px mark (1.6 deg = 1.5 px). Test 0 decides.
        - A curl that steepens toward the fold would make rings NARROWER toward the fold (D.4); the logged rings do the opposite.
     4. IF THE PAGE DOES BOW (generalised cylinder, rulings upright in the photo). Fit top(x) and bot(x) with quadratics,
        h = bot - top:   Y = H (y - top(x)) / h(x)   (the Coons patch with straight sides);   depth Z(x) = f H / h(x),
        X3(x) = (x - cx) Z / f;   X = arc length = integral of sqrt(X3'^2 + Z'^2) dx;
        aspect of a circle = sqrt( (1 - (x - cx) h'/h)^2 + (f h'/h)^2 ).   Needs f (EXIF) and cx (image centre): two things
        the plane version does not need. Zucker's own remark (B) is the warning: fitting baselines alone leaves x compressed.
     5. Inside one mark the map is NOT affine by a visible amount: across 70 px w changes by 70/5200 = 1.3 % and the slope of
        horizontals by 0.8 deg top to bottom (1.6 deg over p026-15's 148 px). A per-mark ASPECT + SHEAR, however well chosen,
        leaves ~0.25 px at the rim; one projective resample leaves none of it. (Block 3.E guessed 10 % drift per page: here ~8 %.)
- Applies here (a NEW tool is the coach's call, e.g. tools/page_rectify.py; no existing tool changes; I edit no code):
  - Once per page side: fit lines (end points, least squares) to the top edge, bottom edge, the printed rule, caption baselines
    -> V = (xv, yv); c from D.2 (i) if the user gives two ruler lengths, else (iii) from the roundest ring; write
    pages/pNNN.rect.json {side, xv, yv, c, source of c}. Every builder of that page then reads the SAME three numbers.
  - Output per crop, not a rectified JPEG (prep would resample a resample): either the local numbers for today's prep -
    ASPECT = "c w(x), 0" and SHEAR = atan((y - yv)/(x - xv)) at the crop centre - or, better, one composed warp (P, A, then
    prep's 8x upsample) from the original pixels. This replaces the borrowed ASPECT of METHOD B2 for every mark on a
    rectified page (round or not, symmetric or not: block 3 could not serve the 2-fold and traced marks) and
    builderA_lib.deshear with its run-twice hazard. moment_aspect.py stays as the CHECK (should now print ~1.00).
  - Pages that DO carry a justified text block: its baselines and its two margins are simply more lines for the same V fit
    (and a second, vertical vanishing point if the margins converge). They still give no c (D.2).
  - Spreads where a column sits on the bend (builderD: p016 column 5, IoU 0.80-0.84, "right bar reads half as thick") are
    outside the plane model: D.4 or leave that column per-mark, and say so in the page json.
- Test (scratch only; nothing here was run by me - every number below is a prediction, fixed before any run):
  0. PLANE OR CURL, model-free, before any warp. Trace the left page's top and bottom paper edges of pages/p013.jpeg
     (x ~ 130..510) to sub-pixel, fit a straight line and a quadratic, report the bow (largest gap between them) and the
     same for the printed rule. If builderA's -1.3 / -4.7 deg were real curvature the top edge would bow ~10 px; a plane gives
     0. Prediction: bow <= 2 px (the edge looks straight at 1024 px). Under 1.5 px: plane, go on. Over 3 px: D.4. Between:
     undecided, go on and let test 1c decide. Report the bow of the last ~40 px before the fold separately: the right-column
     crops reach x ~ 518 and a curl would start there.
  1. ONE PAGE CORRECTION. V from the fitted lines; c from the ring p026-04 (D.2 iii) - so p026-04 is NOT a test. Then, on
     crops rectified with those three numbers:
     a. p026-14 ring, prep ellipse or moment_aspect: residual stretch predicted 1.000 +- 0.01 (today 1.034 uncorrected; by
        the logs' own numbers 1.006). FAIL: over 1.02 (METHOD F: under 1.01 solid / 1.02 line is noise).
        If c comes from a ruler instead, or is split over both rings, BOTH rings are tests: predicted residual stretch
        ~0.997 (p026-04, today 1.069) and ~1.003 (p026-14, today 1.034), each +- 0.01. FAIL: either beyond 1.02 (or under 0.98).
     b. p026-09 (11 x 11 module lattice): height / width predicted 1.00 +- 0.015 (logged 1.026). p026-13's cross: arms
        equal within the same band. p026-11 is a real oval (57 x 64 raw against 1.034 for its column): excluded.
     c. Residual slope of horizontals, measured on the straight edges of 01, 02, 05, 06, 09, 13 and the caption baselines:
        predicted |slope| <= 0.6 deg everywhere (today up to 4.7). FAIL: over 1.0 deg on two or more marks, or residuals whose
        sign follows the column (then the page bows: D.4, f from EXIF).
     d. Cross-check of D.2 (ii), cheap: the logs imply tilt ~13 deg and f ~ 1260 px (a 35 mm-equivalent of ~44 mm if the frame is
        uncropped). Read the EXIF. If it says ~26 mm and the photo is uncropped, tilt alone cannot make a 3-7 % stretch and
        something else contributes (curl, a cropped frame): trust the rings and a ruler, not f.
     If a or b fails while test 0 said "plane": the single scale c is wrong for the page and per-mark estimates stay.
  2. PAYOFF, one mark, only if 1 passes: re-prep p026-06 (the worst slope, -4.7) and p026-09 from the page numbers; the
     traced verticals / horizontals of 06 should need no SHEAR, and builderB's 2.6 % note on 09 should go. Number that should
     move: the distortion numbers in use on the page, from 3 borrowed ASPECTs (two of them in conflict for the middle
     column) + 7 per-mark SHEARs (one estimated) to 3 page numbers.
- Confidence: HIGH for A as read (matrices seen on the page) and for D.1 as mathematics (it is A's P written out for one
  vanishing point). MEDIUM that p013's left page is flat enough for it. The independent evidence is thin: ONE ratio (rings
  1.034 against the 1.040 predicted from the edge slopes) and, in part, p026-09's logged 2.6 % against a predicted 1.5-2 %.
  builderA's 1.052 was itself interpolated between the two rings, and most of the agreeing slopes follow from the edge
  slopes and the mid-page zero that set xv and yv, so neither counts. xv rests on sizes I read by eye (+-15 % on xv moves
  the ring ratio only between 1.034 and 1.046), and two slopes disagree by 1.6 deg - test 0 is there for that. LOW for D.4 (my own derivation, no cylinder paper read, never tried) and for the
  f / tilt figures in 1d. This says nothing yet about spreads photographed with a strong curl at the fold (p016 column 5).

## 7. How designers construct curved marks: division systems, circle kits, tangent arcs (biarcs), stripe progressions - and which famous "constructions" are real  (2026-12-06 13:55)
- Sources (depth of reading stated for each - and it is shallow this time):
  - NOTHING WAS READ DIRECTLY. Every page fetch from this machine failed (no DNS: ryanjuckett.com, arxiv.org, wikipedia.org,
    fastcompany.com, designobserver.com, blog.x.com all "host not found"). Everything sourced below came through the SEARCH
    tool's own summaries of result pages (a summariser, short quotes only). Treat each as "reported", not "read".
  - Through search summaries (the pages the quoted facts were attributed to):
    AT&T / Bell: https://www.behance.net/gallery/5653461/AT-T-brand-identity-1983 (Jerry Kuyper's portfolio) ;
    https://www.underconsideration.com/speakup/archives/002478.html ; https://www.logodesignlove.com/bell-system-logo-redesign-saul-bass ;
    https://logos.fandom.com/wiki/AT%26T ; https://1000logos.net/att-logo/ ; https://www.designyourway.net/blog/att-logo/ (weak, logo-history sites).
    Golden-ratio disputes: https://www.fastcompany.com/1672682/debunking-the-myth-of-apple-s-golden-ratio ;
    https://gizmodo.com/does-the-apple-logo-really-adhere-to-the-golden-ratio-511410550 ; https://www.fastcompany.com/3044877/the-golden-ratio-designs-biggest-myth
    Twitter bird: AFP report of Bowman's words (phys.org 2012-06) ; https://designshack.net/articles/graphics/twitters-new-logo-the-geometry-and-evolution-of-our-favorite-bird/ ;
    https://digiday.com/media/twitters-original-logo-designer-explains-why-the-bluebird-worked-so-well-and-how-x-changes-everything ; https://www.fastcompany.com/90310504/4-things-you-didnt-know-about-twitters-logo
    Biarcs / arc splines: https://www.ryanjuckett.com/biarc-interpolation/ ; https://github.com/gradientspace/geometry3Sharp/blob/master/approximation/BiArcFit2.cs ;
    https://iris.unitn.it/retrieve/e3835195-fd0d-72ef-e053-3705fe0ad821/CAD_16%285%29_2019_822-835.pdf ; Drysdale, Rote, Sturm 2008 (abstract page at page.mi.fu-berlin.de/rote) ; Maier, "Optimal arc spline approximation", 2014.
    Proportion: https://en.wikipedia.org/wiki/Dynamic_rectangle ; contents list of Hambidge, "The Elements of Dynamic Symmetry" (Dover) ; https://en.wikipedia.org/wiki/Rule_of_thirds
    Optical: https://en.wikipedia.org/wiki/Overshoot_(typography) ; https://logogeek.uk/?p=2617 ; Microsoft character design standards (lowercase).
    Practice: https://www.wallpaper.com/design-interiors/corporate-design-branding/ibm-logo-design-paul-rand ; https://eyemagazine.com/blog/post/this-sporting-myth (Aicher grid) ;
    https://www.cooperhewitt.org/2017/12/29/faster-higher-stronger/ ; https://www.logohistories.com/p/logo-construction-in-1970s ; Gerstner summaries (medium.com/svilenk, Wikipedia).
  - LOCATED, NOT READ - attribute nothing to them: Gerstner "Designing Programmes" (PDF at openlab.citytech.cuny.edu); Hambidge PDF at
    nku.edu; arXiv 1711.00935 "A Note on Robust Biarc Computation"; Meek & Walton arc-spline papers; Held's biarc page (cosy.sbg.ac.at);
    Mueller-Brockmann "Grid Systems"; Bass & Kirkham monograph; the Bell System Corporate Identification Program manual; any AT&T or
    Interbrand standards manual; Stankowski / Deutsche Bank and Lufthansa / NASA construction sheets (searched, nothing returned).
  - Project files read: agents/DESIGN-RULES.md (v1), agents/README.md, agents/researcher.md, METHOD.md A, RESEARCH 2 and 6, tools/ listing.
- Finding:
  A. REPORTED (search summaries) - what is and is not documented about famous constructions.
     1. AT&T globe 1983 (Saul Bass / Herb Yager & Associates; Kuyper's page credits himself with Bass and Dean Smith): "the initial
        logo had 21 lines, and Jerry methodically reduced the design to ten and twelve line versions"; twelve lines of varying
        thickness were used; a team member's comment puts the highlight "in the upper left" and another describes it as suggested
        "in the undulating lines". The team made ~1,500 sketches. NO source found states the stripe pitch, the width progression or
        how the highlight was drawn. Later: an 8-line version (one source says 1996, another says Interbrand 1999 - a conflict I
        could not resolve); Interbrand 2005: a 3-D rendered sphere, reported as six stripes (two weak sources); 2015: flat again.
     2. Bell 1969 (Bass): simplified bell in a circle, adopted 1969-10-12; no construction geometry found.
     3. Twitter bird 2012: Bowman - "crafted purely from three sets of overlapping circles". "15 circles", "two circle sizes" and
        "golden ratio" are other people's reconstructions; the co-designer says the mark "has a bunch of optical corrections".
     4. Apple: David Cole's measured check (reported by Fast Company / Gizmodo) - most large curves are NOT circular arcs, the fit
        holds only if the ratio is read loosely; the designer (Janoff) worked largely freehand. The golden-circle diagram is a fan drawing.
     5. Aicher, Munich 1972: orthogonal + 45 deg square grid; Mark Holt (Eye) found the finished figures do not sit strictly on it.
     6. IBM (Rand 1972): 8-bar default, 13-bar refined; bars described as a halftone-like lightening; black bars reported drawn
        thicker than white. No ratio found. Gerstner: the mark as a parameter table ("morphological box"), not a single drawing.
     7. Rule of thirds: first written by J. T. Smith, 1797, as a rule of thumb. Root rectangles: root-2 = swing the square's diagonal
        (Wikipedia); Hambidge's book covers whirling-square 1.618 and root-5 2.236 (contents list only).
     8. Overshoot: "1% to 3% of the cap or x-height is typical for O"; Karow: 3 % for O, 5 % for A; a logo article measured 1.4-2.9 %
        per side over 11 fonts. No figure found for horizontal thinning or the visual centre: DESIGN-RULES marks them unsourced.
     9. Arc splines: Drysdale-Rote-Sturm give the MINIMUM number of arcs (and of tangent biarcs, O(n^2 log n)) for a polygon within a
        tolerance band; Maier does the same for G1 arc splines. Biarc: one free parameter; all joints lie on one circle through the
        two end points; common choices are equal tangent lengths (Juckett, "d1 = d2") or joint tangent parallel to the chord.
  B. MINE (derived and checked by a scratch script, not a verifier run; no source gave the formulas in readable form).
     Biarc, equal-tangent-length choice. Ends p1, p2, unit directions t1, t2 along the curve, v = p2 - p1:
         d  = [ -v.(t1+t2) + sqrt( (v.(t1+t2))^2 + 2 (1 - t1.t2)(v.v) ) ] / ( 2 (1 - t1.t2) ) ;   t1 = t2:  d = v.v / (4 v.t1)
         pm = ( p1 + p2 + d (t1 - t2) ) / 2                      (joint; control points p1 + d t1 and p2 - d t2, pm their midpoint)
         centre_i = p_i + n_i (w.w)/(2 n_i.w),  r_i = |w.w / (2 n_i.w)|,  w = pm - p_i,  n_i = t_i turned +90 deg
     2000 random cases: joint on both circles, centres collinear with the joint, end directions exact, worst residual 5e-11.
     Mirror-symmetric ends give r1 = r2 = c / (2 sin a) (2.0858 both ways for c = 2, a = 0.5 rad); parallel ends give an S with
     r = c / (4 sin a). Tangency rules (collinear centres, r1 +- r2 apart; fillet centre r / sin(half angle) from the corner;
     circle tangent to two circles by two compass arcs of radius r1 +- r, r2 +- r) are textbook geometry, written from memory.
     Ruler-and-compass divisions in DESIGN-RULES 2 (thirds by diagonal x corner-to-midpoint line: y = x meets y = 1 - 2x at 1/3;
     golden section by the half-side perpendicular; golden rectangle by the half-base diagonal root5/2) are textbook, from memory,
     arithmetic checked: phi = 1.6180, cos 36 = phi/2 = 0.8090.
  C. MINE - chance of a lucky match, same method as block 2.D, for the rows of DESIGN-RULES 2 exactly as printed there. Share
     of [0.05, 1] lying within +-h of some candidate:           h = 0.00625   0.0125 (1 px, S = 80)   0.025
       row 1: 1/2, 1/4, 3/4, 1                                     0.05          0.09                  0.18
       + row 2: 1/3, 2/3, 1/6, 5/6                                 0.10          0.20                  0.39
       + row 4: 0.7071, 0.4142, 0.2929                             0.14          0.28                  0.52
       + row 5: 0.5774, 0.8660, 0.2887, 0.1340                     0.18          0.36                  0.64
       + row 6: 0.6180, 0.3820, 0.2361, 0.1459, 0.4472             0.25          0.46                  0.76
       row 3 alone, ONE module n (k/n):  n = 4: 0.09   5: 0.12   6: 0.14   8: 0.20   10: 0.25   12: 0.30   (at h = 0.0125; about 2nh)
     Searching over n = 4..12 instead of fixing one n is the same as block 2.D's "all p/q, q <= 10" row (0.61 at h = 0.01):
     hence the rule in DESIGN-RULES that n is chosen before positions are looked at, and only once.
     And the separations that matter: 0.618 vs 5/8 = 0.007, vs 3/5 = 0.018, vs 2/3 = 0.049 of the frame; at S = 80 that is 0.6,
     1.4 and 3.9 px. Golden cannot be told from 5/8 on any scan in this book; from 3/5 only on the largest marks.
     Radii: with +-0.5 px each, the ratio of a 10 px and a 16 px radius is known to +-0.13, so 1.5, 1.6, 1.618, 1.667 all pass.
  D. MINE - a sphere striped by equal steps of latitude, seen straight on: edges y_k = R sin(k step). Twelve 15-degree bands have
     widths 0.034, 0.100, 0.159, 0.207, 0.241, 0.259 R (pole to equator). This is ONE candidate model for a striped globe, not a
     claim about the AT&T mark - whose stripes, as far as the reports go, vary in ink width to make a highlight, which is the
     "equal pitch, varied ink" model instead. Only a measurement can say.
- Applies here:
  - agents/DESIGN-RULES.md is rewritten from this block (the only other file I changed): ordered candidate table with a luck
    column, the "three features or one construction" bar for calling a system found, compass steps for every division, tangency
    rules, the biarc formulas, stripe models, optical corrections with "visible at this size?" answers, confidence-labelled list
    of famous constructions.
  - tools/arcfit.py is named in DESIGN-RULES but is NOT in tools/ today. If the coach writes it: greedy grow-while-within-1px spans,
    then re-fit each span as a single arc or the biarc of B so joints are tangent, then merge radii that differ by less than their
    error. The minimum-arc methods of A.9 exist but were not read; greedy should be within an arc or two (my expectation, untested).
  - METHOD A2 wording: at these sizes a golden value is "drawn as" unless it comes from a construction; the note should name the
    simpler neighbour it cannot be told from.
- Test (nothing below was run by me; predictions fixed now):
  1. BIARC PAYOFF. Take one traced pictorial mark already in shapes/ whose outline is a `poly` or many-segment `path`. Fit per B
     with 1 px tolerance. Predicted: 8-20 arcs replace 60-200 polygon points, IoU against the scan within 0.01 of the trace, every
     joint tangent. FAIL: more than ~30 arcs or IoU more than 0.02 lower - then the outline is not arc-built (freehand) and stays
     a free arc fit, worded so.
  2. KIT OR NO KIT. On the same mark, list the fitted radii. Predicted: 2-4 distinct radii after merging; if 3+ sit on one
     family of DESIGN-RULES 3 AND a simpler family does not also fit, call it found. My honest expectation: on most marks "module
     multiples" or "halvings" will fit as well as golden, so golden will be "drawn as" nearly every time.
  3. LUCK CONTROL. For the chosen mark, shift every fitted centre by a random +-3 px, rerun the system search 20 times. If a
     "system" is found in more than ~1 run in 3 on scrambled data, the three-feature bar is too low for that mark's size.
  4. STRIPES, when a striped globe or ball comes up in the book: measure the stripe edges on the centre line and at 0.5 R left and
     right; compare equal / arithmetic / geometric / sphere-latitude / varied-ink. Number that should decide: worst edge error
     <= 1 px with the fewest numbers. If widths change ALONG a stripe, it is the varied-ink model and the highlight needs its own
     construction (e.g. a second, offset circle whose arcs bound the white).
- Confidence: HIGH for B (derived, numerically checked) and for the arithmetic of C and D. MEDIUM for A.1 (Kuyper's own page,
  but seen only through a summary), A.3, A.4, A.8. LOW for the AT&T revision dates and the 2005 stripe count (weak sites, in
  conflict), and for every "(unsourced)" figure in DESIGN-RULES 7 - on stroke weight the one summary I got said verticals look
  heavier than equal horizontals, the opposite of the usual type-design teaching as I know it; unresolved. UNKNOWN - not found, not guessed: the AT&T globe's stripe
  progression and highlight construction, the Bell 1969 geometry, Stankowski, Mueller-Brockmann's and Gerstner's own pages (located,
  unread). A second pass with a working fetch should read Kuyper's Behance page, Juckett's article and Hambidge before anyone
  quotes them. Nothing here shows that any designer in this book used any of these systems; the kit is a way to draw, not a history.
