# Following a JavaScript cell from Run to result

[compose/js-cell-engine.js](../compose/js-cell-engine.js) runs the workspace's
JavaScript cells. All of those cells use one hidden iframe: a small document
inside the workspace page. It is created when we first run JavaScript and
replaced when the session restarts.

## What happens when we press Run?

`runCell()` waits for `ensureSession()` to prepare the frame, clears the cell's
old output, and sends a message containing the code and cell ID. The program
inside `RUNTIME_SRC` receives that message and evaluates the code.

A call to `console.log()` sends printed text back to the workspace. An exception
sends an error message. `handleMessage()` checks that the message came from our
frame, then passes output to `applyOutputEvent()` in
[pyodide-engine.js](../assets/pyodide-engine.js). Python and JavaScript share
that output renderer so text and tables follow the same display rules.

A `done` message settles the pending run. Here, “done” means that synchronous
evaluation has finished. It does not wait for every timer or asynchronous task
that the cell might have started.

## Which values can another cell use?

The evaluator uses `(0, eval)(code)`, called *indirect eval*. For ordinary
non-strict cell code, a top-level `var` or function declaration can remain
available to another cell. A top-level `let` or `const` belongs to that run's
scope and is not available to a later cell. Strict-mode eval has additional
scope restrictions, so explicit `"use strict"` code should not rely on `var`
for sharing values.

This arrangement lets us rerun a cell containing `let` without a declaration
from its previous run blocking it. It also means that JavaScript cells do not
share names in exactly the same way as Python cells. Top-level `await` is not
supported by this evaluator.

## What does the sandbox protect?

The frame has `sandbox="allow-scripts"` without `allow-same-origin`. Its code
cannot directly read the parent page's document or local storage. JavaScript
cells inside this frame do share their session with one another.

The iframe still uses the page's main thread. It does **not** provide a worker
thread, and an endless loop can freeze the page. That is why `canStop()` returns
false and `requestInterrupt()` has no action to perform. Separating access to
data and separating execution onto another thread are different mechanisms.

## What happens after a restart?

`restart()` removes the frame and its message listener, clears the saved session
references, and resolves a pending run as unsuccessful. The next JavaScript
cell creates a fresh frame. Values from the earlier frame are then gone.

One remaining limitation concerns late output: the frame labels output with
`currentCellId`. If an old timer fires after another cell starts, its output can
appear under that later cell. This is a limitation to account for when using
asynchronous examples; the completion message does not guarantee that all
future output belongs to the completed cell.
