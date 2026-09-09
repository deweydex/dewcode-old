# Finding the right maintenance script

The site build starts in [build.py](../build.py). The scripts in `dev/` help
prepare source files, inspect links, or review the curriculum. We can choose
the tool that answers our question; running every report is not a measure of
whether a lesson teaches well.

## Building and checking a lesson

- [check_doc_links.py](../dev/check_doc_links.py) follows explicit local links
  in the current contributor and student documentation. Code examples are
  ignored because a sample filename is not necessarily a real destination.
- [check_site.py](../dev/check_site.py) examines generated HTML for broken
  local files and heading links, including paths that fail under a GitHub
  Pages project directory. It does not open a browser or judge the prose.
- [from_notebook.py](../dev/from_notebook.py) converts notebook cells into
  Markdown and runnable fences. Review the resulting explanation and supply
  the lesson's metadata; conversion cannot decide what we want to teach.
- [fetch_pyodide.py](../dev/fetch_pyodide.py) downloads Python and requested
  packages for local hosting or an offline workspace. It follows package
  dependencies so a requested library has the other libraries it needs.
- [generate_doc_snippets.py](../dev/generate_doc_snippets.py) captures Python
  help text for the authoring editor, which has no running Python session of
  its own. This optional generator uses a browser; ordinary prose changes do
  not require it.

## Reviewing the curriculum

These are optional planning tools. Their reports support a human decision;
report freshness is no longer a publishing requirement.

- [curriculum_map.py](../dev/curriculum_map.py) compares authored `covers:`
  metadata with learning outcomes. It distinguishes teaching an idea from
  using it along the way. The metadata still needs a reader's judgement.
- [build_topic_editor.py](../dev/build_topic_editor.py) prepares the topic
  editing page; [apply_topic_edits.py](../dev/apply_topic_edits.py) applies
  exported edits to the topic data.
- [build_topic_game.py](../dev/build_topic_game.py) refreshes the topic cards
  used to compare possible prerequisite relationships.
- [pair_results.py](../dev/pair_results.py) summarizes those comparisons.
  [draw_topic_graph.py](../dev/draw_topic_graph.py) draws the relationships
  suggested by the recorded blind reviews. Agreement between reviewers is
  evidence to examine, not proof that every learner needs the same route.

## Handling reports

[label_report.py](../dev/label_report.py) reads an incoming GitHub issue form
and applies labels for its page and kind of problem. The separate automatic
pattern-counting script and scheduled workflow have been removed. An issue's
usefulness depends on what it tells us, not how many similar issues exist.

## Where execution begins

Most scripts end with this pattern:

```python
if __name__ == "__main__":
    raise SystemExit(main())
```

When we run the file directly, Python calls `main()`. When another file imports
its functions, that call is skipped. This lets us reuse a conversion or link
check without also starting the script's command-line work.
