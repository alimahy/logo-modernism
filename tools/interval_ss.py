"""tools/interval.py, unchanged, but with the unbiased renderer of tools/fit_ss.py (builder, 2026-12-06, new file).
usage and env exactly as tools/interval.py."""
import sys, os, runpy
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import fit, fit_ss
fit.render = fit_ss.render          # interval.py and snap.py call F.render
runpy.run_path(os.path.join(here, "interval.py"), run_name="__main__")
