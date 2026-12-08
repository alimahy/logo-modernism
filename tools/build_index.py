"""Bundle every shapes/pNNN/*.json into shapes/shapes.js (so index.html works by double-click, no server).
Optional: python tools/build_index.py <id> key=value ...  -> set fields (e.g. status=confirmed, fit.scale=0.975) first."""
import json, glob, os, sys
root = os.path.join(os.path.dirname(__file__), "..")
files = sorted(glob.glob(os.path.join(root, "shapes", "p*", "*.json")))
if len(sys.argv) > 2:
    for f in files:
        s = json.load(open(f, encoding="utf-8"))
        if s["id"] != sys.argv[1]: continue
        for kv in sys.argv[2:]:
            k, v = kv.split("=", 1)
            try: v = json.loads(v)
            except Exception: pass
            o = s; ks = k.split(".")
            for x in ks[:-1]: o = o.setdefault(x, {})
            o[ks[-1]] = v
        json.dump(s, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
specs = [json.load(open(f, encoding="utf-8")) for f in files]
for s, f in zip(specs, files):
    scan = f[:-5] + ".scan.png"
    if os.path.exists(scan): s["scan"] = os.path.relpath(scan, root).replace("\\", "/")
specs.sort(key=lambda s: (s["page"], s["index"]))
open(os.path.join(root, "shapes", "shapes.js"), "w", encoding="utf-8").write("window.SHAPES = " + json.dumps(specs, ensure_ascii=False) + ";\n")
print("bundled", len(specs), "shapes:", [s["id"] + ":" + s["status"] for s in specs])
