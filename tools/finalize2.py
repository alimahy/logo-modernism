"""finalize.py, but line marks are scored with verify2.py (verify.py loses most of the drawn mask - see verify2.py).
Build spec, verify with the fitted pose, store fit in the spec, bundle, screenshot the viewer.
usage: python tools/finalize2.py <id> tools/builders/<file>.py line|fill "s,tilt,dx,dy" shots_dir"""
import subprocess, sys, os, json
id_, builder, kind, pose, shots = sys.argv[1:6]; here = os.path.dirname(__file__); root = os.path.join(here, "..")
base = os.path.join(root, "shapes", id_[:4], id_); py = sys.executable
env = dict(os.environ); env.pop("NOSAVE", None)
print(subprocess.run([py, builder], capture_output=True, text=True, env=env).stdout.strip()[-60:])
env["POSE"] = pose
r = subprocess.run([py, os.path.join(here, "verify2.py" if kind == "line" else "verify_fill.py"), base + ".json", base + ".scan.png", base + ".verify.png"], capture_output=True, text=True, env=env)
print(r.stdout.strip() or r.stderr[-400:]); m = json.loads(r.stdout.strip().splitlines()[-1])
args = [f"fit.scale={m['scale']}", f"fit.tilt={m['tilt']}", f"fit.shift={json.dumps(m['shift'])}"] + [f"fit.{k}={m[k]}" for k in ("iou", "edge_pct", "chamfer", "extra", "missed") if k in m]
print(subprocess.run([py, os.path.join(here, "build_index.py"), id_] + args, capture_output=True, text=True).stdout.strip()[:40])
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"; url = "file:///" + os.path.abspath(os.path.join(root, "index.html")).replace("\\", "/").replace(" ", "%20")
import cv2, numpy as np
ims = []
for q in ("t=0.6", "t=1", "t=1&scan"):
    out = os.path.join(shots, "shot.png"); subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1440,900", f"--screenshot={out}", f"{url}?id={id_}&{q}"], capture_output=True)
    ims.append(cv2.imread(out)[40:800, 300:1110])
cv2.imwrite(os.path.join(shots, id_ + "_view.png"), np.hstack(ims))
