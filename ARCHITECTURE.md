# How dewlab fits together

An author writes Markdown. The builder makes static HTML pages. A learner's
browser adds editors and runs Python. GitHub Pages only serves the generated
files; it does not execute the learner's code.

## From a lesson to a page

`build.py` reads the frontmatter and body of each Markdown file in `tutorials/`.
It expands shared snippets from `setup/`, separates runnable cells from prose,
protects mathematical notation, and resolves `tutorial:` links. It validates
series membership and renders pages with `assets/shell.html`.

The build also writes the homepage, search data, topic pages, reference data,
and, on a full build, downloadable copies and archives. `site/` is disposable
output. Source datasets live in `data/` with attribution where required.

The module order comes from `tutorials/modules.yaml`. Each `.order.yaml` file
names a series and orders its lessons. A module's optional `series.yaml` orders
series for accumulated references and homepage browsing.
`tutorials/catalogue.yaml` supplies short descriptions for choosing a route.
Missing descriptions fall back to a route's first lesson; a new series does
not require a new homepage template.

## A learner runs a cell

`assets/tutorial-runtime.js` mounts editors and manages settings, saved work,
navigation, and the run queue. `assets/pyodide-engine.js` and
`assets/pyodide-worker.js` provide execution infrastructure. The worker keeps
long-running Python away from the page's own interface.

`assets/tutorial_tools.py` runs Python against a page namespace and renders
text, tables, figures, and errors. It also supplies helpers such as `check`,
`show_table`, and `run_query`. A local CPython environment can exercise much
of this code with its recording output objects; real browser execution still
needs its own rehearsal.

Cells share variables on one page. Saved text and output are stored separately
from the live Python session. A reload can recover code while requiring setup
cells to run again. Stable cell IDs let the browser associate those edits with
the correct example.

## Python and SQL

An executable tutorial fence contains Python. SQLite is available when a page
requests the `sqlite3` package and creates a connection in Python. The
`run_query` helper executes SQL and displays returned rows.

The separate workspace, `compose/dewmini.html`, also offers dedicated SQL
cells and a shared database. Its code is in `compose/dewmini.js` and
`compose/dewmini-fs.js`. Do not assume that a capability in dewmini is already
supported by the tutorial fence format.

## Navigation and freedom to move

The homepage introduces the platform and offers routes that expand to show
lessons. Search and topic browsing remain available without opening each route.
A series orders its lessons, but this is a suggested reading order. A lesson
must carry its own setup and explain where to revisit supporting ideas.

The curriculum YAML under `planning/curriculum/` supports topic navigation.
Earlier pair-review reports and design experiments are historical material,
not evidence of learner understanding or release requirements.

## Bundles and deployment

`vendor-src/build-vendor.mjs` builds the committed files in `assets/vendor/`,
including the standalone runtime. Rebuild after runtime edits to keep hosted
and downloadable pages consistent. Most content-only edits need only Python.

`.github/workflows/tests.yml` checks source behaviour and generated pages.
The publishing workflow builds `site/` and uploads it to GitHub Pages. See
[publishing](docs/PUBLISHING.md) for the current release steps and limitations.

## Earlier implementation notes

The `*-explained.md` files under `docs/` and older planning documents record
detailed earlier designs. They can help locate a function, but their status
claims and test references need checking against this checkout. This document
and the [current plan](planning/IMPLEMENTATION.md) are the starting points.
