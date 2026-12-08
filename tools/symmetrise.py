"""Average the n rotated (and optionally mirrored) copies of a normalised scan: one clean unit at ~sqrt(n) less noise,
and a measured NOISE FLOOR for the fit loss.  Writes only the output file you name.
usage: python tools/symmetrise.py scan.png n out.png [mirror_axis_deg]        env CENTRE="dx,dy" to skip the centre search
Prints JSON: centre (px offset from 256,256 that makes the copies agree best - a non-round silhouette is often off-centre),
  copy_rms   : RMS darkness difference between single copies and their mean (0..1) = photo noise + distortion + wrong n
  noise_floor: copy_rms squared = the part of a fit.py loss that NO n-fold model can remove (fit.py compares with the unblurred
               scan, so this is the matching yardstick: loss on one copy ~ loss on the mean + noise_floor). A loss difference
               smaller than this between two models is weak evidence -> look at the 12x zoom, prefer the tidier one
  blur_spread: the same spread after a SIG blur (default 4) - what is left of the disagreement at the fit's own scale
  asym       : copy_rms / RMS darkness of the mean; above ~0.5 the mark is probably not n-fold (or the centre is wrong)."""
import cv2, numpy as np, sys, json, os
def darkness(norm):
    nf = norm.astype(np.float32); lo = np.percentile(nf, 3); hi = np.median(nf[nf > (lo + nf.max()) / 2]); return np.clip((hi - nf) / max(1, hi - lo), 0, 1)
def copies(dark, n, c, mirror=None):
    N = dark.shape[0]; out = []
    for k in range(n):
        M = cv2.getRotationMatrix2D((c[0], c[1]), -360.0 * k / n, 1.0); M[:, 2] += (N / 2 - c[0], N / 2 - c[1])
        out.append(cv2.warpAffine(dark, M, (N, N), flags=cv2.INTER_LINEAR, borderValue=0))
    if mirror is not None:
        t = np.radians(mirror); R = np.array([[np.cos(2 * t), np.sin(2 * t)], [np.sin(2 * t), -np.cos(2 * t)]]); o = np.array([N / 2, N / 2])
        out += [cv2.warpAffine(x, np.hstack([R, (o - R @ o)[:, None]]), (N, N), flags=cv2.INTER_LINEAR, borderValue=0) for x in list(out)]
    return np.array(out)
def spread(dark, n, c, mirror=None, sig=4.0):
    C = np.array([cv2.GaussianBlur(x, (0, 0), sig) for x in copies(dark, n, c, mirror)]); return float(((C - C.mean(0)) ** 2).mean())
if __name__ == "__main__":
    scan, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; mirror = float(sys.argv[4]) if len(sys.argv) > 4 else None
    norm = cv2.imread(scan, 0); dark = darkness(norm); N = dark.shape[0]; SIG = float(os.environ.get("SIG", 4))
    if os.environ.get("CENTRE"): dx, dy = map(float, os.environ["CENTRE"].split(","))
    else:
        dx = dy = 0.0
        for stepv in (16, 8, 4, 2, 1, 0.5):          # coarse-to-fine search for the centre the copies agree on
            _, dx, dy = min((spread(dark, n, (N / 2 + dx + i * stepv, N / 2 + dy + j * stepv), mirror, SIG), dx + i * stepv, dy + j * stepv) for i in (-1, 0, 1) for j in (-1, 0, 1))
    C = copies(dark, n, (N / 2 + dx, N / 2 + dy), mirror); mean = C.mean(0)
    cv2.imwrite(out, np.clip((1 - mean) * 243, 0, 255).astype(np.uint8))      # same convention as .scan.png (paper ~243, ink ~0)
    print(json.dumps(dict(n=n, mirror=mirror, centre=[round(dx, 1), round(dy, 1)], copy_rms=round(float(np.sqrt(((C - mean) ** 2).mean())), 4),
                          noise_floor=round(float(((C - mean) ** 2).mean()), 6), blur_spread=round(spread(dark, n, (N / 2 + dx, N / 2 + dy), mirror, SIG), 6), asym=round(float(np.sqrt(((C - mean) ** 2).mean()) / max(1e-6, np.sqrt((mean ** 2).mean()))), 3))))
