# Preparing for GitHub Pages

The repository builds a static site. GitHub Pages serves the files from
`site/`; Python and SQLite run in the learner's browser.

## Rehearse locally

From the repository root, with the development dependencies installed:

```sh
python -m pytest
python build.py --clean
python dev/check_doc_links.py
python dev/check_site.py
python -m http.server --directory site 8000
```

Open the homepage, choose a route, and run the first example. Try a lesson with
a chart, a table, and a SQL query. Also open a downloadable tutorial and check
its first run while online. Browser caches can hide missing dependencies, so
repeat the first-run check in a fresh browser profile before release.

## Repository settings to settle

Confirm the destination repository before using the existing GitHub links.
The current code contains the earlier `deweydex/dewlab` address in the footer,
About page, and authoring editor. Review those together if the destination changes.
Confirm reuse terms separately; this checkout did not include a licence file.
The writing samples may contain personal classroom references and third-party
illustrations, so decide which belong in a public source repository before
uploading that repository. They are not copied into the generated site.

## Publish when ready

Push the reviewed source to the intended GitHub repository. In its Pages
settings choose GitHub Actions as the source. The publishing workflow runs on
pushes to `main` and can also be run manually. It installs the build dependencies,
checks the source, builds the downloadable pages, checks local links, and uploads
`site/` as the Pages artifact.

The first successful deployment makes those generated pages public. This
revision prepares the files locally; it does not publish the repository.

## What remains a manual check?

Automated checks catch broken local links, invalid source, and tested runtime
regressions. They do not establish the correctness of every explanation,
external reference, or calculation. Browser execution, accessibility in use,
and mathematical working still need review before teaching from a release.
