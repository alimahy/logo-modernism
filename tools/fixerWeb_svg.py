"""fixerWeb helper (2026-12-06): a small SVG reader for the clean web originals in sources/ (no cairo on this machine).
Reads <path> elements only (commands M m L l H h V v C c S s Q q Z z; no elliptical A), applies nested group / path
`transform` (matrix, translate, scale), and returns every path as Bezier segments or flattened polylines in SVG user units.

Import
  from fixerWeb_svg import load, flatten, render
  paths = load("sources/p035/x.svg")        # list of dict(id, fill, style, clip, in_defs, subs=[ [seg, ...], ... ])
                                            # seg = ("L", p0, p1) or ("C", p0, p1, p2, p3), points already transformed
  polys = flatten(paths[i], n=24)           # list of Nx2 arrays (one per sub-path), n points per Bezier
  img = render([paths[i], ...], T, size)    # 8-bit mask, 255 = inside (even-odd per path, paths OR-ed); T(pts Nx2) -> px
CLI
  python tools/fixerWeb_svg.py file.svg     # one line per path: index, id, fill, bbox, number of sub-paths / segments
"""
import re, sys, math, numpy as np
import xml.etree.ElementTree as ET

def _mat(s):
    M = np.eye(3)
    for name, args in re.findall(r"(matrix|translate|scale|rotate)\s*\(([^)]*)\)", s or ""):
        a = [float(x) for x in re.split(r"[\s,]+", args.strip()) if x]
        if name == "matrix": m = np.array([[a[0], a[2], a[4]], [a[1], a[3], a[5]], [0, 0, 1]])
        elif name == "translate": m = np.array([[1, 0, a[0]], [0, 1, a[1] if len(a) > 1 else 0], [0, 0, 1]])
        elif name == "scale": m = np.diag([a[0], a[1] if len(a) > 1 else a[0], 1])
        else:
            c, s_ = math.cos(math.radians(a[0])), math.sin(math.radians(a[0])); m = np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]])
            if len(a) == 3:
                t = np.array([[1, 0, a[1]], [0, 1, a[2]], [0, 0, 1]]); ti = np.array([[1, 0, -a[1]], [0, 1, -a[2]], [0, 0, 1]]); m = t @ m @ ti
        M = M @ m
    return M

def parse_d(d):
    """-> list of sub-paths; each a list of ('L', p0, p1) / ('C', p0, p1, p2, p3) with complex-free float tuples"""
    tok = re.findall(r"[MmLlHhVvCcSsQqZzAa]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?", d)
    i = 0; cur = np.zeros(2); start = np.zeros(2); subs = []; sub = None; cmd = None; last_c = None
    def num():
        nonlocal i
        v = float(tok[i]); i += 1; return v
    while i < len(tok):
        if re.match(r"[A-Za-z]", tok[i]): cmd = tok[i]; i += 1
        rel = cmd.islower(); c = cmd.upper()
        if c == "Z":
            if sub is not None and np.hypot(*(cur - start)) > 1e-9: sub.append(("L", cur.copy(), start.copy()))
            cur = start.copy(); last_c = None; continue
        if c == "M":
            p = np.array([num(), num()]); cur = cur + p if rel else p; start = cur.copy(); sub = []; subs.append(sub); cmd = "l" if rel else "L"; last_c = None; continue
        if c == "L": p = np.array([num(), num()]); p = cur + p if rel else p; sub.append(("L", cur.copy(), p)); cur = p; last_c = None
        elif c == "H": x = num(); p = np.array([cur[0] + x if rel else x, cur[1]]); sub.append(("L", cur.copy(), p)); cur = p; last_c = None
        elif c == "V": y = num(); p = np.array([cur[0], cur[1] + y if rel else y]); sub.append(("L", cur.copy(), p)); cur = p; last_c = None
        elif c == "C":
            q = [np.array([num(), num()]) for _ in range(3)]; q = [cur + x for x in q] if rel else q
            sub.append(("C", cur.copy(), q[0], q[1], q[2])); last_c = q[1]; cur = q[2]
        elif c == "S":
            q = [np.array([num(), num()]) for _ in range(2)]; q = [cur + x for x in q] if rel else q
            p1 = 2 * cur - last_c if last_c is not None else cur.copy(); sub.append(("C", cur.copy(), p1, q[0], q[1])); last_c = q[0]; cur = q[1]
        elif c == "Q":
            q = [np.array([num(), num()]) for _ in range(2)]; q = [cur + x for x in q] if rel else q
            sub.append(("C", cur.copy(), cur + 2 / 3 * (q[0] - cur), q[1] + 2 / 3 * (q[0] - q[1]), q[1])); cur = q[1]; last_c = None
        else: raise ValueError("unsupported path command " + cmd)
    return [s for s in subs if s]

def _style(el):
    st = dict(x.split(":", 1) for x in (el.get("style") or "").split(";") if ":" in x)
    for k in ("fill", "opacity", "fill-opacity", "stroke"):
        if el.get(k) is not None: st.setdefault(k, el.get(k))
    return {k.strip(): v.strip() for k, v in st.items()}

def load(svg):
    root = ET.parse(svg).getroot(); out = []
    def walk(el, M, in_defs, clip, inh):
        tag = el.tag.split("}")[-1]
        if tag in ("metadata", "namedview"): return
        M2 = M @ _mat(el.get("transform")); st = dict(inh); st.update(_style(el))
        in_defs = in_defs or tag in ("defs", "clipPath", "mask", "pattern"); clip = el.get("clip-path") or clip
        if tag == "path" and el.get("d"):
            subs = []
            for sub in parse_d(el.get("d")):
                subs.append([(s[0],) + tuple((M2 @ np.array([p[0], p[1], 1.0]))[:2] for p in s[1:]) for s in sub])
            out.append(dict(id=el.get("id"), fill=st.get("fill"), style=st, clip=clip, in_defs=in_defs, subs=subs))
        for ch in el: walk(ch, M2, in_defs, clip, st)
    walk(root, np.eye(3), False, None, {})
    return out

def flatten(path, n=24):
    t = np.linspace(0, 1, n + 1)[1:, None]; polys = []
    for sub in path["subs"]:
        pts = [sub[0][1][None, :]]
        for s in sub:
            if s[0] == "L": pts.append(s[2][None, :])
            else: pts.append((1 - t) ** 3 * s[1] + 3 * (1 - t) ** 2 * t * s[2] + 3 * (1 - t) * t ** 2 * s[3] + t ** 3 * s[4])
        polys.append(np.vstack(pts))
    return polys

def render(paths, T, size, n=48, sub=16):
    """OR of the paths, each filled even-odd; T maps Nx2 user units -> px; anti-aliased by `sub`-fold fixed point (returns 0..255)"""
    import cv2
    out = np.zeros((size, size), np.uint8)
    for p in paths:
        im = np.zeros((size, size), np.uint8)
        cv2.fillPoly(im, [np.round(T(q) * 16).astype(np.int32) for q in flatten(p, n)], 255, cv2.LINE_AA, 4)
        out = np.maximum(out, im)
    return out

def bbox(path):
    P = np.vstack(flatten(path, 8)); return P.min(0), P.max(0)

if __name__ == "__main__":
    for i, p in enumerate(load(sys.argv[1])):
        lo, hi = bbox(p)
        print(f"{i:3d} {str(p['id']):14s} fill={str(p['fill']):10s} op={p['style'].get('opacity', '')}{p['style'].get('fill-opacity', '')} defs={int(p['in_defs'])} clip={str(p['clip'])[:16]:16s} "
              f"bbox=({lo[0]:.1f},{lo[1]:.1f})-({hi[0]:.1f},{hi[1]:.1f}) subs={len(p['subs'])} segs={sum(len(s) for s in p['subs'])}")
