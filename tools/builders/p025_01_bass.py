"""Book p.25, mark 1 (caption 10): Bass - a red equilateral triangle over the brush-script word "Bass" (William Bass brewery, c. 1875).
pages/p012.jpeg crop 556,66,738,272. Both parts are RED in the book. The scan is not the grey photo (the red comes out mid-grey with a lighting
artefact) but its redness, (R - (G+B)/2) / R, inverted so that red = dark; made in scratch and fed to prep.py (window 301, INK=0.5, ASPECT 1.0,0:
no stretch - the Bauhaus ring on the same page is round to 0.2 %). R = radius of the circle round the whole mark; the triangle is ~117 px wide.
Kind: hybrid. Triangle = geometry: its three sides, traced, run at RAW (see note) against 0 / 60 / 120 degrees after the page tilt is taken out,
so it is drawn equilateral on its measured base. Script = traced outline (builderB_common.snap_trace with snapping switched off), no construction.
No fit pass; the verifier score of the script is circular (it is the scan's own outline)."""
import sys, os, math, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from builderB_common import *
CAP = "Logo of the English William Bass brewery, introduced c. 1875"
SCAN = scan_path("p025-01")
T = snap_trace(SCAN, dirs=(0, 60, 120), centre=(0, 0), tol=6, eps=1.2, amin=20, nosnap=tuple(range(1, 40)))
tri = T["polys"][0]; script = T["polys"][1:]
cs, _ = contours(SCAN); v = cv2.approxPolyDP(cs[0][0].astype(np.float32).reshape(-1, 1, 2), 6, True).reshape(-1, 2)        # raw corner-to-corner slopes of the traced triangle
RAW = sorted(round((math.degrees(math.atan2(*(v[(k + 1) % len(v)] - v[k])[::-1])) - T["tilt"]) % 180, 1) for k in range(len(v))) if len(v) == 3 else []
pts = sorted(tri["pts"], key=lambda p: p[1]); A = pts[0]; B1, B2 = sorted(pts[1:]); s = math.hypot(B2[0] - B1[0], B2[1] - B1[1])
sides = [math.hypot(A[0] - B1[0], A[1] - B1[1]), math.hypot(A[0] - B2[0], A[1] - B2[1])]
fr, box = frame(T)
steps = [
 step("grid", "Frame and axes", f"The box that holds triangle and word ({box[2] - box[0]:.2f} x {box[3] - box[1]:.2f} R, measured from the scan), its centre and axes.", fr),
 step("grid", "Base", f"A horizontal base, length measured from the scan: {s:.3f} R, its ends marked.", [line([B1[0] - 0.08, B1[1]], [B2[0] + 0.08, B2[1]]), dot(B1), dot(B2)]),
 step("grid", "Apex", f"The base length taken in the compass and struck from both ends: the arcs cross at the apex - an equilateral triangle. "
      f"Drawn as equilateral: the traced sides run at {', '.join(f'{a:g}' for a in RAW)} degrees corner to corner (0, 60, 120 would be exact), which a 117 px photo cannot tell from equilateral.",
      [arc(B1, s, -72, -48), arc(B2, s, -132, -108), dot(A), line(B1, A), line(B2, A)]),
 step("shape", "Triangle", "The solid triangle; red in the book.", [ink(poly([B1, A, B2]))]),
 step("shape", "Script word", f"Outline, traced from the scan - brush script 'Bass', not a construction ({sum(len(p['pts']) for p in script)} traced corners; red in the book). "
      "It rises to the right and its last stroke ends level with the triangle's right corner.", script),
]
spec = meta("p025-01", 25, "pages/p012.jpeg", [556, 66, 738, 272], 1, "Bass triangle and script", CAP, "triangle + script", 1,
            dict(base=round(s, 4), raw_side_slopes=RAW, pose=T["pose"], colour="red (both parts)", traced_corners=sum(len(p["pts"]) for p in script)), steps)
finish(spec, __file__, "shapes/p025/p025-01.json")
