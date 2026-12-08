"""Read-only structural lint of a spec: does the drawing close, land, and have a grid behind every curve?
usage: python tools/check_spec.py [spec.json ...]      (no args = every shapes/p*/*.json)   Writes nothing.
Per spec one JSON line:
  max_joint_gap : worst distance (in R) between the end of one segment of a `path` and the start of the next (closed paths wrap)
  open_fills    : filled items that are not circle / poly / closed path
  loose_ends    : ends of unfilled shape lines/arcs/open paths that touch no other shape curve (> LOOSE, default 0.02 R)
  unguided      : shape circles/arcs with no grid circle/arc of the same centre and radius (> TOL, default 0.006 R)
  no_dot        : shape circle/arc centres with no grid `dot` (the centre 0,0 needs its dot too - reviewers flagged it on 3 marks)
  out_of_view   : grid circles/arcs reaching beyond the viewer's +-1.22 box (they show clipped; tell the main chat)
  empty_notes   : steps whose note is empty
  open_paths    : unfilled `path` items that are not closed (fine for clipped back rows; an outline petal should be closed)
  steps, grid_steps, repeat_bad (unit/repeat steps whose item count is not unit x n [x2 with mirror])
  ok            : max_joint_gap <= GAP (0.004 = half the thinnest stroke) and no open_fills / loose_ends / repeat_bad
unguided / no_dot are reported, not failed: thin `poly` bars and clipped copies legitimately share one guide."""
import json, sys, math, glob, os
GAP = float(os.environ.get("GAP", 0.004)); TOL = float(os.environ.get("TOL", 0.006)); LOOSE = float(os.environ.get("LOOSE", 0.02))
pt = lambda g, a: (g["c"][0] + g["r"] * math.cos(math.radians(a)), g["c"][1] + g["r"] * math.sin(math.radians(a)))
ends = lambda g: (tuple(g["a"]), tuple(g["b"])) if g["t"] == "line" else (pt(g, g["a0"]), pt(g, g["a1"]))
d = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
def flat(items):
    for it in items:
        if it["t"] == "path": yield from flat(it["segs"])
        else: yield it
def sample(g, h=0.004):
    if g["t"] == "line": n = max(2, int(d(g["a"], g["b"]) / h)); return [(g["a"][0] + (g["b"][0] - g["a"][0]) * i / n, g["a"][1] + (g["b"][1] - g["a"][1]) * i / n) for i in range(n + 1)]
    if g["t"] == "circle": n = max(8, int(2 * math.pi * g["r"] / h)); return [pt(g, 360 * i / n) for i in range(n)]
    if g["t"] == "arc": n = max(2, int(abs(math.radians(g["a1"] - g["a0"])) * g["r"] / h)); return [pt(g, g["a0"] + (g["a1"] - g["a0"]) * i / n) for i in range(n + 1)]
    if g["t"] == "poly": P = g["pts"]; return [q for i in range(len(P)) for q in sample({"t": "line", "a": P[i], "b": P[(i + 1) % len(P)]}, h)]
    return []
def check(spec):
    grid = [it for s in spec["steps"] if s["role"] == "grid" for it in flat(s["items"])]
    shape_top = [(si, it) for si, s in enumerate(spec["steps"]) if s["role"] == "shape" for it in s["items"]]
    gap = 0.0; open_fills = []; loose = []; unguided = []; nodot = []; rep = []
    curves = []                                                   # (owner index, sampled points)
    for k, (si, it) in enumerate(shape_top):
        if it["t"] == "path":
            segs = [g for g in flat([it])]; n = len(segs)
            for i in range(n if it.get("closed") or it.get("fill") else n - 1): gap = max(gap, d(ends(segs[i])[1], ends(segs[(i + 1) % n])[0]))
        if it.get("fill") and not (it["t"] in ("circle", "poly") or (it["t"] == "path")): open_fills.append(f"step{si}:{it['t']}")
        curves.append((k, [q for g in flat([it]) for q in sample(g)]))
    for k, (si, it) in enumerate(shape_top):
        if it.get("fill") or it["t"] in ("circle", "poly", "dot") or (it["t"] == "path" and it.get("closed")): continue
        segs = list(flat([it])); E = [ends(segs[0])[0], ends(segs[-1])[1]]
        others = [q for j, pts in curves if j != k for q in pts]
        for e in E:
            if others and min(d(e, q) for q in others) > LOOSE: loose.append(f"step{si}:({e[0]:.3f},{e[1]:.3f})")
    dots = [g["c"] for g in grid if g["t"] == "dot"]; gc = [g for g in grid if g["t"] in ("circle", "arc")]
    origin_ok = any(d(g["c"], (0, 0)) < TOL for g in gc); seen = set()
    for si, it in shape_top:
        for g in flat([it]):
            if g["t"] not in ("circle", "arc"): continue
            key = (round(g["c"][0], 2), round(g["c"][1], 2), round(g["r"], 2))
            if key in seen: continue
            seen.add(key)
            if not any(d(g["c"], q["c"]) < TOL and abs(g["r"] - q["r"]) < TOL for q in gc): unguided.append(f"step{si}:c=({g['c'][0]:.3f},{g['c'][1]:.3f}) r={g['r']:.3f}")
            if not any(d(g["c"], q) < TOL for q in dots): nodot.append(f"step{si}:({g['c'][0]:.3f},{g['c'][1]:.3f})")
    for si, s in enumerate(spec["steps"]):
        if "unit" in s or "repeat" in s:
            r = s.get("repeat", {}); want = s.get("unit", 0) * r.get("n", 1) * (2 if "mirror" in r else 1)
            if not s.get("unit") or len(s["items"]) != want: rep.append(f"step{si}:{len(s['items'])}!={want}")
    res = dict(id=spec.get("id"), status=spec.get("status"), max_joint_gap=round(gap, 5), open_fills=open_fills, loose_ends=loose, unguided=len(unguided), no_dot=len(nodot),
               open_paths=sum(1 for _, it in shape_top if it["t"] == "path" and not it.get("closed") and not it.get("fill")), out_of_view=sum(1 for g in gc if (g["t"] == "circle" and max(abs(g["c"][0]), abs(g["c"][1])) + g["r"] > 1.22) or (g["t"] == "arc" and any(max(abs(x), abs(y)) > 1.22 for x, y in sample(g, 0.02)))),
               empty_notes=sum(1 for s in spec["steps"] if not str(s.get("note", "")).strip()), steps=len(spec["steps"]), grid_steps=sum(s["role"] == "grid" for s in spec["steps"]), repeat_bad=rep)
    res["ok"] = gap <= GAP and not open_fills and not loose and not rep
    if os.environ.get("DETAIL"): res["unguided_list"] = unguided; res["no_dot_list"] = nodot
    return res
if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shapes", "p*", "*.json")))
    for f in files:
        try: print(json.dumps(check(json.load(open(f, encoding="utf-8")))))
        except Exception as e: print(json.dumps(dict(file=os.path.basename(f), error=repr(e)[:120])))
