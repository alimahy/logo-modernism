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

## How it is made

The drawings are made with [Claude Code](https://claude.com/claude-code). One main chat talks to the person running
the project and hands the work to a small crew of agents, each with a written brief in `agents/`. The agents never
talk to each other directly: they read and write files, and the files are the message bus.

```mermaid
flowchart TD
    U["You<br/>confirm every mark, give notes"] --> M["Claude, main chat<br/>edits index.html, shows each mark"]
    M --> O["Operator<br/>reads crew state, starts whichever agent is needed"]
    O --> B["Builder<br/>one mark per run"]
    O --> R["Reviewer<br/>grid, final, scan vs final"]
    O --> F["Fixer<br/>applies review and user notes"]
    O --> S["Researcher<br/>one topic per run"]
    O --> C["Coach<br/>turns findings into rules"]
    B --> B1["tools/builders/&lt;id&gt;.py"]
    B --> B2["shapes/&lt;page&gt;/&lt;id&gt;.json"]
    B --> B3["LOG.md row"]
    R --> R1["reviews/&lt;id&gt;.json<br/>verdict: pass or fix"]
    F --> F1["same builder and spec, rebuilt"]
    F --> F2["review set to fixed-awaiting-review"]
    S --> S1["RESEARCH.md"]
    C --> C1["METHOD.md, the playbook"]
    C --> C2["new files in tools/"]
```

One mark moves through this loop, one at a time and in book order:

```mermaid
flowchart LR
    A["Measure the mark<br/>in the book photo"] --> B["Build<br/>grid, then shape"] --> V["Verify<br/>overlay score"] --> R{"Review"}
    R -- fix --> F["Fix"] --> V
    R -- pass --> U{"You confirm?"}
    U -- yes --> D["confirmed"]
    U -- notes --> F
```

The rules that keep it honest:

- Only the person running the project sets a mark to *confirmed*. Agents leave it *pending*.
- Only the main chat edits `index.html`.
- An agent never changes a tool another agent may be running. It adds a new file and describes it in `METHOD.md`.
- No number is claimed unless it came from a verifier run, and anything approximate is said to be approximate.
- The grid must be a real construction a designer could follow with compass and ruler, with every point's origin shown.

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
