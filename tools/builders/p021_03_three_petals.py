"""Book p.21, mark 3 - three notched petals around a circle. Petal = circle touching the guide R=1, notched by a circle
centred outside. Neighbouring petal circles cross exactly ON the centre circle (that fixes its radius).
Fixer 2026-12-06. Numbers: dp (petal centre) MEASURED; the notch centre is the SAME opening stepped once more along the direction (dn = 2 dp, tied in
build(), worded "drawn as": the scan only pins dn - rn, coach E5); rn (notch radius) "drawn as 3/10". Everything else is computed.
interval.py on the new scan (NOISE 0.012261): dp 0.529, strict [0.524, 0.532], measured. dn free beside rn: open over [1.01, 1.11] (they stand in for each other), 2 dp inside,
verifier equal. With dn = 2 dp tied: rn 0.293, strict [0.245, 0.343]; the tool's word: 'drawn as 3/10' (1/3, 1/4: verifier worse). fit.py: (dn = 2dp, rn free) loss 0.01746;
(rn = 1/3, dn free 1.099) 0.01758; all three free 0.01753 (dn 1.098, rn 0.329); both tidy halves at once (1/3, 2dp) chamfer 1.01 - fails, as the coach found.
Scan: ASPECT="1.048,125" python tools/prep.py pages/p010.jpeg 732 72 824 155 shapes/p021/p021-03 <grid.png>
  (crop tightened from 730 68 826 162: the old crop caught the top corner of mark 6 below - the review's "caption dot" - which pulled the mark 28 px off
  centre. ASPECT is the one measured on mark 6 directly below with tools/moment_aspect.py; this 3-fold line mark's own estimate is noise, METHOD B2.)
Score with tools/verify2.py (verify.py under-draws its mask)."""
import math, sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from geom import *
PARAMS = dict(dp=0.529, rn=0.3, rc_k=1.0, sw=0.018, dn_fit=1.06, rn_fit=0.293)   # optional "dn": a free notch-centre distance (testing only); dn_fit only quoted in a note
FREE = ["dp", "rn"]; STEP = dict(dp=0.01, rn=0.02, dn=0.02)
if os.environ.get("PARAMS"): PARAMS.update(json.loads(os.environ["PARAMS"]))
if os.environ.get("FREE"): FREE = os.environ["FREE"].split(",")
VIEW = 1.19   # guides are drawn only inside this radius (the viewer shows +-1.22)
def build(p):
    dp = p["dp"]; rp = 1 - dp; rn = p["rn"]; dn = p.get("dn", 2 * dp)
    rc = (dp / 2 + math.sqrt(max(0, rp * rp - 0.75 * dp * dp))) * p["rc_k"]      # rc_k = 1 -> petals cross on the centre circle
    th = [-90, 30, 150]; rot = [0, 120, 240]
    Pc, Nc = [0, -dp], [0, -dn]
    Tl = cc_near(Pc, rp, Nc, rn, (-0.3, -1)); Tr = (-Tl[0], Tl[1])
    Jl = cc_near(Pc, rp, rotp(Pc, -120), rp, P(1, -150)); Jr = (-Jl[0], Jl[1])
    petal = {"t": "path", "segs": [seg(Pc, rp, Jl, Tl), seg(Nc, rn, Tl, Tr, True), seg(Pc, rp, Tr, Jr)]}
    R3 = lambda items: [(dot(rotp(list(it["c"]), a)) if it["t"] == "dot" else rot_item(it, a)) for a in rot for it in items]   # unit first, each copy turned +120 deg
    phi = math.degrees(math.acos(max(-1, min(1, (dn * dn + rn * rn - VIEW * VIEW) / (2 * dn * rn)))))                       # the part of a notch circle inside the view
    reach = min(dn, VIEW)
    steps = [
     step("grid", "Guide circle and axis", "R = 1, its centre marked, with a vertical through the centre.", [circle([0, 0], 1), line([0, -1], [0, 1]), dot([0, 0])]),
     step("grid", "Three directions", "Step the radius round the guide circle from the top (six steps) and keep every second mark: three directions 120° apart.",
          [arc(P(1, -90 + 60 * k), 1, -90 + 60 * k + 120 - 7, -90 + 60 * k + 120 + 7) for k in range(6)] + [line([0, 0], P(1, t)) for t in th]),
     step("grid", "Petal centres", f"Measured from the scan: {dp:.3f} R from the middle (1/2 R tested, worse). Mark it on the axis; a circle through the mark cuts the other two directions.", [circle([0, 0], dp)] + [dot(rotp(Pc, a)) for a in rot]),
     step("grid", "Petal circles", f"Open the compass from a petal centre to the guide circle along its direction, 1 − {dp:.3f} = {rp:.3f} R, so each petal circle touches the guide.", R3([circle(Pc, rp)])),
     step("grid", "Centre circle", f"Neighbouring petal circles cross twice; the outer crossings lie {math.hypot(*Jl):.3f} R from the middle and the centre circle runs through them.", [dot(rotp(list(Jl), a)) for a in rot] + [circle([0, 0], rc)]),
     step("grid", "Notch centres", f"Step the petal-centre opening once more along each direction: the notch centre is drawn as 2 × {dp:.3f} = {dn:.3f} R out, just beyond the guide (the scan cannot tell {dn:.3f} from {p['dn_fit']:.2f}; it fixes only the gap between this centre and the notch radius).",
          R3([line([0, -1], [0, -reach]), dot([0, -dn])])),
     step("grid", "Notch circles", f"Radius drawn as {Fraction(rn).limit_denominator(12)} R (the scan cannot tell {Fraction(rn).limit_denominator(12)} from {p['rn_fit']:.3f}; 1/3 and 1/4 tested with this centre, worse). Where each notch circle crosses its petal circle are the two horn tips.",
          R3([arc(Nc, rn, 90 - phi, 90 + phi), dot(list(Tl)), dot(list(Tr))])),
     step("shape", "Centre circle", "The circle through the three crossings.", [circle([0, 0], rc)]),
     step("shape", "Three petals", "Side, notch, side: one line per petal, starting and ending on the centre circle. One petal, turned three times.", [rot_item(petal, a) for a in rot]),
    ]
    for i, u in ((3, 1), (5, 2), (6, 3), (8, 1)): steps[i]["unit"] = u; steps[i]["repeat"] = {"n": 3}
    return {"id": "p021-03", "page": 21, "pdf_image": "pages/p010.jpeg", "crop": [732, 72, 824, 155], "index": 3,
            "name": "Three notched petals (katabami-style)", "caption": "Example of Japanese mon — family crests dating back to the 12th century",
            "family": "circles", "symmetry": 3, "style": {"stroke": round(p["sw"], 4), "fill": False}, "status": "confirmed",
            "params": dict(p, petal_radius=round(rp, 4), centre_radius=round(rc, 4), notch_centre=round(dn, 4)), "steps": steps}
finish(build(PARAMS), __file__, "shapes/p021/p021-03.json")
