"""Book p.35 (pages/p017.jpeg, right page), caption 16: "Three-dimensional logos, used chiefly or almost exclusively in color applications."
Six contemporary, shaded full-colour logos. They are NOT flat marks. Each spec here is a FLAT, SINGLE-COLOUR STUDY of the symbol's
main silhouette only (no wordmark, no gradients, no highlights), and every caption and note says so.
One generator for all six. Per logo: tools/builderD_silhouette.py makes <id>.mask.png (silhouette by colour distance from the paper)
and <id>.scan.png (the photo, grey); tools/trace.py turns the mask into closed outline polygons at build time.
Nothing traced is presented as a construction. Real geometry is used only where it is real: the disc of p035-04 and the guide
circle of p035-06 are least-squares circles through the OUTERMOST points of the silhouette's hull (51 % and 64 % of the hull; the rest lies inside
and is left out, so the fit's own residual says nothing about roundness - for 04 the check is disc against silhouette, stored in fit).
Prep commands (crop, mode, threshold, options) are in CFG below; the photo's page distortion (no round reference on this page) stays in."""
import math, sys, os, json, subprocess
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, ".."))
from geom import *
root = os.path.join(here, "..", "..")
PAGE_CAP = "Three-dimensional logos, used chiefly or almost exclusively in color applications"
FLAT = "Flat single-colour study of the symbol's silhouette; the logo itself is shaded and full-colour, and the wordmark is left out."
CFG = {
 1: dict(name="Unitymedia flower (flat study)", crop=[578, 88, 648, 151], prep="any 9 fill", what="the lotus-like flower of Unitymedia",
         extra="Holes are closed: only the outer silhouette of the flower is kept, the petals inside are shading and are not drawn. The crop ends just above the cast shadow, so the foot of the silhouette is where the shadow begins, not a drawn edge."),
 2: dict(name="DC Comics peel (flat study)", crop=[718, 86, 792, 162], prep="any 8", what="the DC Comics symbol (a D peeling back from a C)",
         extra="The D and the C are one ink shape here, with the white gap between the peeled sheet and the C kept; the lighter underside of the peel is shading and is not separated."),
 3: dict(name="Rio 2016 emblem (flat study)", crop=[568, 218, 666, 294], prep="chroma 9", what="the Rio 2016 emblem (three figures joined in a ring), without the lettering and the Olympic rings",
         extra="The three colours are one ink shape; the openings between the figures are kept as paper."),
 4: dict(name="Sony Ericsson sphere (flat study)", crop=[728, 243, 798, 309], prep="any 7 fitcircle fill", what="the Sony Ericsson sphere", circle=True,
         extra="The sphere is drawn as a real disc. The pale band that winds through it is traced from the light pixels inside the disc and knocked out; its edges are soft shading in the original, so its outline is a reading, not a drawn contour."),
 5: dict(name="Thomas Cook heart (flat study)", crop=[580, 400, 656, 466], prep="chroma 14 fill", what="the Thomas Cook 'sunny heart'",
         extra="The highlight inside the heart is shading and is closed."),
 6: dict(name="AT&T globe (flat study)", crop=[724, 386, 806, 468], prep="chroma 18 fitcircle", what="the AT&T globe", guide=True,
         extra="Only the blue bands are ink. The sphere's own outline exists in the original only as shading between the bands, so it is NOT drawn; the fitted circle stays a guide."),
}
def trace(png, eps=1.5, amin=150):
    return json.loads(subprocess.run([sys.executable, os.path.join(here, "..", "trace.py"), png, str(eps), str(amin)], capture_output=True, text=True).stdout)
def build(i):
    c = CFG[i]; id_ = f"p035-{i:02d}"; base = os.path.join(root, "shapes", "p035", id_)
    polys = trace(base + ".mask.png"); pts = [p for it in polys if it["fill"] == "ink" for p in it["pts"]]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    V = lambda x, a, b: line([round(x, 4), round(a, 4)], [round(x, 4), round(b, 4)]); Hl = lambda y, a, b: line([round(a, 4), round(y, 4)], [round(b, 4), round(y, 4)])
    e = 0.06; n_ink = sum(it["fill"] == "ink" for it in polys); n_pap = len(polys) - n_ink; n_pts = sum(len(it["pts"]) for it in polys)
    circ = ("The circle is a least-squares circle through the outermost points of the silhouette's hull (the parts of the hull that fall inside are left out): here it stands for the sphere itself, as well as this small photo shows it." if c.get("circle") or c.get("guide")
            else "The circle is the smallest circle that encloses the silhouette. It only sets the scale (R = 1); nothing in the logo is claimed to be drawn on it.")
    steps = [
     step("grid", "Enclosing circle and axes", f"{circ} Its centre is marked and both axes are ruled through it.", [circle([0, 0], 1), line([0, -1], [0, 1]), line([-1, 0], [1, 0]), dot([0, 0])]),
     step("grid", "Frame", f"The box that just holds the silhouette, measured from the scan: {x1 - x0:.2f} R wide and {y1 - y0:.2f} R high (width : height = {(x1 - x0) / (y1 - y0):.2f}), with its own centre lines. "
          f"This is a frame for the tracing, not a construction: the form is a free, shaded drawing.",
          [V(x0, y0 - e, y1 + e), V(x1, y0 - e, y1 + e), Hl(y0, x0 - e, x1 + e), Hl(y1, x0 - e, x1 + e), V((x0 + x1) / 2, y0 - e, y1 + e), Hl((y0 + y1) / 2, x0 - e, x1 + e)]),
    ]
    P = dict(kind="flat study of a shaded colour logo", prep=f"tools/builderD_silhouette.py pages/p017.jpeg {' '.join(map(str, c['crop']))} shapes/p035/{id_} {c['prep']}",
             trace="tools/trace.py <id>.mask.png 1.5 150", box_w=round(x1 - x0, 4), box_h=round(y1 - y0, 4), outline_points=n_pts, ink_outlines=n_ink, paper_outlines=n_pap)
    if c.get("circle"):
        light = [it for it in trace(base + ".light.png", 1.5, 400) if it["fill"] == "ink"][:1]
        for it in light: it["fill"] = "paper"
        steps += [step("shape", "Disc", f"{FLAT} The sphere becomes a solid disc on the fitted circle - the one real circle in this study.", [ink(circle([0, 0], 1))]),
                  step("shape", "Pale band, traced from the scan", f"The light band inside the sphere, traced from the scan ({len(light[0]['pts'])} points) and knocked out. {c['extra']}", light)]
        P.update(disc_r=1.0, band_points=len(light[0]["pts"]), measured="circle fit only")
    else:
        steps += [step("shape", "Outline, traced from the scan", f"{FLAT} The outline of {c['what']} is traced from the scan as {n_ink} ink outline{'s' if n_ink > 1 else ''}"
                       + (f" and {n_pap} opening{'s' if n_pap > 1 else ''}" if n_pap else "") + f" ({n_pts} points, corners every 1.5 px of the 512 px scan or more). {c['extra']}", polys)]
    return {"id": id_, "page": 35, "pdf_image": "pages/p017.jpeg", "crop": c["crop"], "index": i, "name": c["name"], "caption": f"{PAGE_CAP}. {FLAT}",
            "family": "flat study of a shaded colour logo (traced)", "symmetry": 1, "style": {"stroke": 0.008, "fill": True}, "status": "pending", "params": P, "steps": steps}
only = os.environ.get("ONLY")
for i in CFG:
    if (only and int(only) != i) or os.environ.get("NOSAVE"): continue
    if i in (3, 6): continue      # own builders since 2026-12-06 (do not overwrite): p035-06 tools/builders/p035_06_att_globe.py, p035-03 tools/builders/p035_03_rio2016.py
    save(build(i), os.path.join(root, "shapes", "p035", f"p035-{i:02d}.json"))
