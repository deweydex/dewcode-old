# How a tutorial becomes an editable page

[assets/tutorial-runtime.js](../assets/tutorial-runtime.js) connects the HTML
from the builder to editors, saved work, and Python. A useful way to read it is
to follow one example through loading, editing, running, and returning later.

## Loading the lesson

`readManifest()` reads the JSON instructions embedded by the builder. These
include the cells' starter code, their IDs, and the packages the page needs.
Extra packages are added to the usual NumPy, pandas, and matplotlib set.

The runtime also connects navigation, reference, and settings controls.
Reference and navigation share an edge of the page, so opening one closes the
other. The settings panel has its own space. The initialization calls near the
bottom show how these parts are connected.

## Editing and saving an example

Each authored cell has an editor and a lasting ID. Saved edits use that ID to
find their example again, even when a new cell changes the visible numbering.
`saveNow()` records the learner's code, output, and notes in browser storage;
`restoreSaved()` restores the saved page state.

Storage can be unavailable or full. Output, especially figures, can take much
more room than code. The saving logic attempts to preserve edits and reports
when work cannot be kept. Exporting gives the learner a separate copy.

Saved output is a record of an earlier run. Restoring it does not recreate
Python variables. The “edited since last run” notice also matters: it explains
why visible output may no longer correspond to the code currently in the box.

## Running the code

`runCell()` coordinates the controls and chooses the worker or main-thread
execution path. A worker runs Python separately so the page can keep responding.
The fallback runs Python on the page's main thread, where interruption is not
available in the same way. The controls reflect the active path's capabilities.

The Python helpers in [tutorial_tools.py](../assets/tutorial_tools.py) collect
printed text, figures, tables, and errors. Cells in this page share a dictionary
of Python names, so one cell can use a value from another. Running a cell above
its dependencies may therefore produce an undefined-name error.

`runCellBatch()` handles a sequence. Starting from the top resets Python's page
state before running the selected cells. Running below keeps the values already
created above. These choices help us distinguish a repeatable example from one
that happens to depend on a value left by an earlier experiment.

## Adding an experiment of our own

`initCustomCellsSection()` adds insertion points beside authored examples and
at the end of the lesson. Custom cells have separate saved records from the
versioned authored cells, while their Python uses the same running session.

A custom cell remembers the authored cell it followed. If a lesson update
removes that anchor, the custom cell is restored at the end instead of being
discarded. That preserves the learner's experiment even when its original
position is no longer available.

## Returning to work

Version controls help readers return to a released lesson. Notes and saved-work
controls live in a function still named `initProgressSection()`. That name is
historical: the page no longer calculates completion totals or homepage badges.
Running a cell records an action, not how well someone understands its result.

For storage and execution changes, inspect those two paths separately. A saved
piece of text can be correct while the live Python session is empty, and a
successful calculation can still fail to save if browser storage is full.
