/* Build Python instructions for working with a chosen folder.
 * Each function returns Python source text. The caller runs that text in
 * whichever interpreter is active: the worker or the main-thread fallback.
 * Keeping these instructions together helps both follow the same rules. */

/* Let Python import modules from the workspace folder.
 * A readable file is not automatically importable: Python searches the
 * folders in sys.path. Add our folder at the front so its shapes.py, for
 * example, is found before another module with that name. Check first so
 * mounting the folder again does not add another copy of the same path. */
export function importPathSource(path) {
  return `
import sys as _dewlab_sys
_dewlab_path = ${JSON.stringify(path)}
if _dewlab_path not in _dewlab_sys.path:
    _dewlab_sys.path.insert(0, _dewlab_path)
del _dewlab_path, _dewlab_sys
`;
}

/* Make relative filenames start from the workspace folder.
 * With this working directory, open("notes.txt", "w") writes where the
 * Files panel can find it. If the folder cannot be entered, leave the
 * current directory unchanged. */
export function workingDirectorySource(path) {
  return `
import os as _dewlab_os
try:
    _dewlab_os.chdir(${JSON.stringify(path)})
except OSError:
    pass
del _dewlab_os
`;
}

/* List imported workspace modules and their files' last change times.
 * The caller compares this list with an earlier one to spot edits.
 * A missing file gets a null time so it remains visible as a change.
 * 
 * The small Python function keeps its temporary names local. Looking for
 * changed files should not add os or json to the learner's variables. */
export function importedModuleTimesSource(path) {
  return `
def _dewlab_module_times():
    import json, os, sys
    root = ${JSON.stringify(path)}
    prefix = root if root.endswith("/") else root + "/"
    out = []
    for name, module in list(sys.modules.items()):
        f = getattr(module, "__file__", None)
        if not f or not f.startswith(prefix):
            continue
        try:
            mtime = os.path.getmtime(f)
        except OSError:
            mtime = None
        out.append({"name": name, "file": f, "mtime": mtime})
    return json.dumps(out)

_dewlab_module_times()
`;
}

/* Re-reads the named modules from disk, returning JSON
 * `{reloaded: [...], failed: [{name, error}]}`.
 *
 * A failure is reported rather than raised. Editing a file into a syntax
 * error is an ordinary thing for a student to do, and the reload is
 * dewmini asking on their behalf — so the error belongs on screen as an
 * answer to "reload this", not as an exception from a cell that did
 * nothing wrong.
 *
 * Reloading rebinds the module object's own contents. A name imported
 * with `from shapes import area` still points at the old function: that
 * binding lives in the student's namespace, not in the module. Whatever
 * calls this has to say so. */
export function reloadModulesSource(names) {
  return `
def _dewlab_reload(names):
    import importlib, json, sys
    reloaded, failed = [], []
    for name in names:
        module = sys.modules.get(name)
        if module is None:
            continue
        try:
            importlib.reload(module)
            reloaded.append(name)
        except Exception as err:
            failed.append({"name": name, "error": f"{type(err).__name__}: {err}"})
    return json.dumps({"reloaded": reloaded, "failed": failed})

_dewlab_reload(${JSON.stringify(names)})
`;
}
