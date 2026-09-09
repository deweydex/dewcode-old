# dewlab

What happens when we change one number in a program? Can a picture help us
explain why an equation works? dewlab lets us explore questions like these
with an explanation and editable code on the same page.

Learners open a tutorial in their browser, try an example, and follow the
questions that interest them. A series suggests a route through related ideas.
We can return to an earlier explanation, open a hint, or take an experiment
into the separate **dewmini** workspace.

This checkout is being prepared for GitHub and GitHub Pages. It contains the
Markdown tutorials, the static site builder, and the browser runtime. It does
not yet establish a public deployment or a licence for reuse.

## Where would you like to start?

- [Using the tutorials](docs/FOR_STUDENTS.md): running cells, keeping work, and choosing another route.
- [Writing a tutorial](docs/WRITING_TUTORIALS.md): a small example we can build, with Python and SQL options.
- [Working on the code](CONTRIBUTING.md): local setup, checks, and comments.
- [How the pieces fit](ARCHITECTURE.md): source files, generated pages, and execution.
- [The current implementation plan](planning/IMPLEMENTATION.md): this revision and the remaining release work.
- [Planning records](planning/README.md): where earlier decisions and curriculum data belong.

## Try the published lessons

Learners do not need Python installed. The published pages download Pyodide
and run Python in the browser. The first run needs an internet connection
unless the site or downloaded workspace includes a local copy of Pyodide.

## Build the site locally

Python 3.12 or later is needed for the authoring tools that turn Markdown into
the static site. It is a maintainer requirement, not a requirement for someone
reading or running a published tutorial. From the repository root:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-build.txt
python build.py --clean --no-standalone
python -m http.server --directory site 8000
```

Open <http://localhost:8000>. The first Python cell downloads its browser
runtime and packages, so it needs an internet connection. A quick content
build skips downloadable copies; `python build.py --clean` includes them.

The build writes to `site/`. Edit the Markdown in `tutorials/`, or the templates
and scripts in `assets/`, then rebuild. Generated pages are not source files.

## What runs where?

Python runs in the browser through Pyodide. Cells on a tutorial share Python
variables during that session. A different tutorial starts with a fresh
namespace, even if we visited another lesson first. Saved code and output stay
in the browser on that device; they do not restore Python's variables.

Tutorials currently use editable Python cells. We can run SQLite queries from
those cells with `run_query`, and dewmini also has dedicated SQL cells. The
[authoring example](docs/WRITING_TUTORIALS.md#working-with-sql) explains the
difference so a SQL fence is never mistaken for working Python.

## Before publishing

The [release notes](docs/PUBLISHING.md) explain the GitHub Pages workflow and
the checks to run first. The repository URL, feedback links, and reuse terms
need the owner's review before the first public release. Writing samples and
historical planning are references for maintainers; the builder does not copy
them into the tutorial site.
