# Logo Modernism, Constructed

**Live index: https://alimahy.github.io/logo-modernism/**

A tribute to *Logo Modernism* by Jens Müller (edited by Julius Wiedemann, TASCHEN, 2015). Marks from the book are
redrawn from scratch as compass-and-ruler constructions: first the grid, then the shape, animated step by step so
you can see where every point comes from.

69 marks so far, from book pages 21 to 35. Marks listed as *pending* are still being checked against the book and
may change.

[![A two-comma swirl built from circles, with the list of construction steps](screenshots/tomoe.png)](https://alimahy.github.io/logo-modernism/)

| Grid being stepped out with a compass | Finished mark over its grid | Presentation mode |
|---|---|---|
| ![Seven interlaced circles, halfway through the grid](screenshots/seven-circles.png) | ![Sixteen-petal chrysanthemum crest](screenshots/chrysanthemum.png) | ![Four-point star being repeated around the centre](screenshots/present.png) |

## Use it

Open the live index, pick a mark, and watch it build.

| Key | Does |
|-----|------|
| Space | play / pause |
| ← / → | previous / next construction step |
| ↑ / ↓ | previous / next mark |
| G | show or hide the grid |
| P | presentation mode |

`?id=p021-07&t=0.5` opens one mark paused halfway. The [research notebook](https://alimahy.github.io/logo-modernism/research.html)
holds the background reading on grids and logo construction.

## Download it

Click **Code → Download ZIP** above, or:

```
git clone https://github.com/alimahy/logo-modernism.git
```

Then open `index.html` in a browser. No build step, no server, no dependencies.

Each mark is one JSON file in `shapes/p<page>/`: a list of grid steps and shape steps (lines, arcs, circles, paths)
in unit-circle coordinates. `shapes/shapes.js` is the same data bundled for the viewer.

## Make it better

Fixes and new marks are welcome. Open an issue or a pull request.

- `METHOD.md` is the playbook: how a mark is measured, modelled and checked.
- `LOG.md` is the working log, with a status table for every mark and the lessons learned.
- `agents/` holds the briefs for the builder, reviewer, fixer, researcher and coach roles.
- `tools/` holds the Python: `tools/builders/<id>.py` writes one mark's spec, `tools/verify.py` scores it,
  `tools/build_index.py` rebuilds `shapes/shapes.js`.
- `ANALYSIS.md` and `RESEARCH.md` are the study notes behind the method.

To change a mark, edit its builder (or its JSON), run `python tools/build_index.py`, and reload `index.html`.

### What is not in this repository

The book, the photos of its pages and the crops of each mark are not published here, because they are
copyrighted. The measuring and verifying tools read those files (`pages/`, `shapes/**/*.scan.png`), so to run them
you need your own copy of the book. The viewer's Scan button appears only when the crops are present locally.
Rebuilding `shapes/shapes.js` without the crops drops the `scan` paths from it; that is expected and harmless.
Working logs, review notes, backups and the reference logo files (`logs/`, `reviews/`, `backup/`, `sources/`) are
also kept out, so some briefs in `agents/` mention files you will not find here.

## Credits and licence

The code and the construction specs are under the [MIT licence](LICENSE).

Every mark belongs to its owner and its original designer. They are redrawn here from geometry, for study, and the
licence does not grant any right to the trademarks themselves. If you own a mark and want it removed, open an issue.
