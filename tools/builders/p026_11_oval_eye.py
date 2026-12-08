"""Book p.26, mark 11 (right column top, Wilhelm Deffke, 1920s): a solid oval with an oval white opening and a round pupil that touches its rim.
pages/p013.jpeg crop 436,48,516,124 (prep window 301, INK=0.5, ASPECT 1.0334,171.04 from the ring of p026-14). ~64 px mark: 1 px = 0.031 R.
Kind: geometric, all numbers MEASURED on the scan's contours (cv2.fitEllipse / least-squares circle), no fit pass, pose 1,0,0,0.
The outer shape is a real oval, not a tilted circle: 57 x 64 px in the raw photo, while the ring of p026-14 on the same page is 64 x 66.
The spec has no ellipse primitive: each ellipse is a 72-sided poly. R = the oval's long half-axis."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builderB_common import *
PARAMS = dict(oc=(-0.0004, -0.0402), oa=1.0007, ob=0.8767, oang=17.1,         # outer oval: centre, long and short half-axis, slope of the long axis
              hc=(0.0261, -0.0476), ha=0.5661, hb=0.455, hang=11.4,           # white opening
              pc=(-0.0866, -0.1611), pr=0.3265)                               # pupil
FREE = []
def ell(c, a, b, ang, n=72):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return poly([(c[0] + a * math.cos(t) * ca - b * math.sin(t) * sa, c[1] + a * math.cos(t) * sa + b * math.sin(t) * ca) for t in [2 * math.pi * k / n for k in range(n)]])
def axes(c, a, b, ang):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); f = math.sqrt(a * a - b * b); r = lambda x, y: [round(c[0] + x * ca - y * sa, 5), round(c[1] + x * sa + y * ca, 5)]
    return [line(r(-a, 0), r(a, 0)), line(r(0, -b), r(0, b)), dot(r(0, 0)), dot(r(-f, 0)), dot(r(f, 0))], f
def build(p):
    ax1, f1 = axes(p["oc"], p["oa"], p["ob"], p["oang"]); ax2, f2 = axes(p["hc"], p["ha"], p["hb"], p["hang"])
    steps = [
     step("grid", "Axes of the oval", f"A long axis on a slope of {p['oang']:.0f} degrees and the short axis square to it through the centre. Half-axes measured from the scan: {p['oa']:.3f} and {p['ob']:.3f} R. "
          f"The two focal points lie {f1:.3f} R from the centre on the long axis (short half-axis swung from the end of the short axis onto the long one).", ax1),
     step("grid", "Outer oval", "The ellipse on those axes (pins in the focal points and a loop of string, or a trammel). Drawn here as a 72-sided polygon.", [ell(p["oc"], p["oa"], p["ob"], p["oang"])]),
     step("grid", "Opening", f"A second, smaller ellipse: half-axes measured from the scan: {p['ha']:.3f} and {p['hb']:.3f} R, its centre {math.hypot(p['hc'][0] - p['oc'][0], p['hc'][1] - p['oc'][1]):.3f} R from the first one "
          f"(at this size that is under one pixel: drawn as measured, probably meant concentric), its long axis on a slope of {p['hang']:.0f} degrees.", ax2 + [ell(p["hc"], p["ha"], p["hb"], p["hang"])]),
     step("grid", "Pupil", f"A circle, radius measured from the scan: {p['pr']:.3f} R, centre up and to the left of the opening's centre so that it overlaps the opening's rim there.", [dot(list(p["pc"])), circle(p["pc"], p["pr"])]),
     step("shape", "Oval", "Solid outer oval.", [ink(ell(p["oc"], p["oa"], p["ob"], p["oang"]))]),
     step("shape", "Opening", "The inner oval knocked out white.", [paper(ell(p["hc"], p["ha"], p["hb"], p["hang"]))]),
     step("shape", "Pupil", "The disc, solid: it leaves a white crescent on the lower right and joins the black on the upper left.", [ink(circle(p["pc"], p["pr"]))]),
    ]
    return meta("p026-11", 26, "pages/p013.jpeg", [436, 48, 516, 124], 11, "Oval eye (Deffke)", CAP26, "ovals + disc", 1, {k: (list(v) if isinstance(v, tuple) else v) for k, v in p.items()}, steps)
finish(build(PARAMS), __file__, "shapes/p026/p026-11.json")
