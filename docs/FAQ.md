# Questions about using dewlab

## Do I need to install Python?

For the hosted lessons and workspace, no. Python runs in the browser. The first run needs an internet connection to
load the runtime and packages. Later availability depends on what the browser
has cached; a downloaded page is not a guarantee that every package is offline.

The downloadable workspace's `serve.py` launcher does require a local Python
installation. Building the site from source also requires Python.

## Must I finish one lesson before opening another?

You can choose another lesson whenever it helps. The suggested order and links
to supporting ideas explain what may be useful first. Each page has a fresh
Python session, so run its setup cells even if you ran similar code elsewhere.

## Why has an old result stayed below code I changed?

Editing code does not run it. The result belongs to the previous run. Run the
cell again to compare the new result with your prediction.

## Will my work follow me to another device?

Saved edits stay in this browser on this device. Export work to move it or keep
a separate copy. Saved output does not recreate Python's variables.

## Can we use SQL?

Yes. In dewmini we can choose a SQL cell. In a tutorial we currently use Python
cells with SQLite and `run_query`. The [authoring walkthrough](WRITING_TUTORIALS.md#working-with-sql)
contains an example.

## Where should I report a problem?

See [reporting a problem](REPORTING_A_PROBLEM.md). During preparation for
publication, report links may be disabled. You can share the lesson name, cell
ID, what you expected, and what appeared with the person providing the tutorial.
