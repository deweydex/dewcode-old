# Documentation and learning experience

This is the current plan, begun on 9 September 2026. The repository is a local
copy being prepared for GitHub and GitHub Pages; older notes describing a live
site or completed test suite do not establish the state of this checkout.

We want learners to know what they can investigate, why it matters, and where
they can go when they want another explanation. The writing samples supplied
with this repository and the owner's current instructions guide this work.
The former pedagogical style guide has been removed at the owner's request.

## Implementation

1. Restore build dependencies, shared setup code, and documentation to the
   locations the code actually uses. Identify missing components by building.
2. Introduce the platform on the homepage. Offer a starting lesson and short
   route descriptions, with lesson lists available when the learner asks for them.
3. Rewrite current lesson openings with a concrete question and destination.
   Revise prompts, transitions, and comments to invite investigation. Keep
   links, cell IDs, mathematical notation, and runnable examples dependable.
4. Explain how to author, preview, check, and eventually publish Markdown.
   Distinguish current capabilities from plans, especially for SQL cells.
5. Remove obsolete workflow requirements and restore meaningful regression
   checks. Check source behaviour and generated links. Prioritize close reading of
   explanations and comments over repeated UI inspection.

## How we judge the result

Can someone arriving at the homepage choose a useful route without scrolling
through every lesson? Can someone arriving directly at a lesson tell what we
will investigate and find a route back to an earlier idea? Does a comment help
explain a choice or suggest an experiment? Do the checks catch failures that a
learner would otherwise encounter?

We do not score the prose by sentence length, counts of questions, pronouns,
or completion statistics. A thoughtful explanation still needs human review.

## Completed in this revision

- Restored the root documentation, dependencies, and shared table setup.
  Replaced current contributor and student instructions with descriptions of
  the working Markdown build and browser runtime.
- Added a welcome page with module routes and expandable series and lesson
  lists. The catalogue accepts further series without listing every lesson
  on arrival.
- Reworked all 59 current lesson openings around the investigation ahead,
  added routes to supporting ideas and practice, and revised prompts and
  example comments. Frozen lesson versions retain their historical text.
- Read and rewrote explanations inside the builder, Python helpers, search,
  topic map, file storage, and execution engines. Comments explain concrete
  choices and limits; they do not assign scores to learning or require a
  separate pedagogical style guide.
- Removed completion badges, pattern-count reporting, and workflow checks
  for missing or obsolete reports. Preserved saved work and useful feedback.
- Fixed package additions replacing core Python dependencies, SQL splitting
  inside quoted values and triggers, and a broken link in workspace downloads.
  Tutorial SQL examples use Python's run_query; native SQL fences belong to
  the workspace and are rejected clearly in authored tutorials.

The source checks compare executable code before and after the comment-only
pass. Regression tests cover useful failures such as broken links, missing
setup data, changed package requirements, and SQL output. Local verification passed: 31 regression tests, the full static build,
and current documentation and generated-site link checks. Executable Python
and JavaScript remained unchanged during the comment-only pass. These checks do not grade
the quality of prose or certify every mathematical example.

## Before public release

Confirm the repository URL and reuse terms with the owner, and rehearse the
site on GitHub Pages. Review mathematical answers and browser execution across
the curriculum; a successful Markdown build alone cannot establish either.
The additional series have not yet been named or supplied, so the catalogue
must accept them without inventing their content.
