# Working on dewlab

A useful change helps someone understand an idea, try it, or recover when a
result surprises them. Let's begin with the learner's situation: what are they
trying to do, and what currently gets in their way?

## Set up and check a change

Follow the [local build](README.md#build-the-site-locally), then install the development
dependencies:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest
python build.py --clean
python dev/check_doc_links.py
python dev/check_site.py
```

The tests exercise source validation and runtime behaviour. The site check
follows local links, including tutorial anchors and downloads. Neither proves
that a mathematical explanation is correct: run changed examples and check
the working in their answers too.

The workspace glossary test also uses Node (22 in CI) to feed the builder's
catalogue into the real JavaScript reader. Without Node, pytest reports that
test as skipped. It checks loading, search, filters, and lesson names without
opening a browser; it does not check visual layout.

For a content edit, open the rebuilt lesson and try the invitation as a learner
would. For runtime changes, also try editing, running, resetting, moving to
another page, and returning to saved work. Check a narrow screen and keyboard
navigation when changing the interface.

## Writing explanations and comments

The [authoring walkthrough](docs/WRITING_TUTORIALS.md) shows how we can introduce
a question, investigate an example, and explain the result. The supplied
writing samples are useful for hearing the owner's voice. They are not a
mathematical authority or a checklist of phrases to reproduce.

In a tutorial, we can ask, “What happens when we double this value?” A comment
beside the value might explain why we chose it or suggest a useful comparison.
There is no need to put a question on every line. A definition or explanation
can be direct once the reader has a reason to need it.

In implementation code, explain the behaviour a learner depends on and the
reason for a non-obvious choice. For example, “Keep this cell ID stable so the
browser can find the learner's saved edits.” Avoid retelling old development
phases in the middle of a function; historical records belong in planning.

## Keep a learner's work reachable

Cell IDs, tutorial slugs, and versions identify saved work and links. Keep them
stable during wording changes. Frozen `v…md` files are historical releases;
edit the current `<slug>.md` file. For a substantive published release, consult
[versioning notes](planning/VERSIONS.md) before changing those identifiers.

A new lesson also needs a place in its series order file. A new series can have
its own description in `tutorials/catalogue.yaml`; the homepage discovers its
lessons from the same source as the navigation.

## Browser assets

The committed bundles let authors build without Node. After changing the
runtime or a vendor entry point, rebuild them with Node 22:

```sh
cd vendor-src
npm ci --no-audit --no-fund
npm run build
```

Commit the updated source and bundles together. [Architecture](ARCHITECTURE.md)
explains which files are source and which are generated.

## Scope and review

Include the problem, resulting behaviour, and relevant verification with a
change. Keep tests that catch broken behaviour. Remove an obsolete check when
its purpose has gone, and explain why; missing tests are a reason to inspect
coverage, not a reason to delete working features.

The exam authoring project in [dewmark](dewmark/README.md) has its own tests and
dependencies. Its assessment language serves a different purpose from the
exploratory tutorials.
