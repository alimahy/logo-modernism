"""Crop + normalise a mark and write a coordinate-grid view for reading points.
usage: python tools/prep.py pages/pNNN.jpeg x0 y0 x1 y1 shapes/pFFF/id gridview.png [window]   (env INK, ASPECT pass through)"""
import subprocess, sys, cv2, os
f, x0, y0, x1, y1, out, gv = sys.argv[1:8]; win = sys.argv[8:9]
here = os.path.dirname(__file__); os.makedirs(os.path.dirname(out), exist_ok=True)
r = subprocess.run([sys.executable, os.path.join(here, "measure_radial.py"), f, x0, y0, x1, y1, out] + win, capture_output=True, text=True)
print(r.stdout.splitlines()[0] if r.stdout else r.stderr)
os.replace(out + "_norm.png", out + ".scan.png")
n = cv2.imread(out + ".scan.png", 0); g = cv2.resize(cv2.cvtColor(n, cv2.COLOR_GRAY2BGR), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
for k in range(-10, 11, 2):
    p = int(512 + k * 44); c = (0, 0, 255) if k == 0 else (0, 200, 255)
    cv2.line(g, (p, 0), (p, 1023), c, 1); cv2.line(g, (0, p), (1023, p), c, 1)
    cv2.putText(g, f"{k/10:.1f}", (p + 2, 12), 0, 0.4, (255, 0, 0), 1); cv2.putText(g, f"{k/10:.1f}", (2, p - 2), 0, 0.4, (255, 0, 0), 1)
cv2.circle(g, (512, 512), 440, (0, 255, 0), 1); cv2.imwrite(gv, g)
