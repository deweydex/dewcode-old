# Let's build a tutorial

Start with something we can investigate. “What happens when we change the
starting temperature?” gives a learner a reason to run a converter and a way
to interpret the result. We can then develop the formula and the Python that
expresses it.

A useful opening says what we are asking, what we will try, and why the result
might help. The owner's writing samples show this in several ways: *Scientific
Notation 1* moves from small calculations to a general rule; *Don't Gobblefunk
With Words* explicitly invites returning to an example; *Summary Guidelines*
asks learners to describe the particular point where their understanding changed.
These are examples to learn from, rather than a fixed structure for every page.

## A first file

Each module has a folder under `tutorials/`. A lesson has its own folder, with
a Markdown file of the same name. Here is a complete small lesson we could save
as `tutorials/experiments/temperature/temperature.md`:

````markdown
---
title: "A Temperature We Can Change"
slug: temperature
module: experiments
module_title: "Small Experiments"
year: "2026-2027"
series: starting-out
version: 2026.09.09.1
---

# A Temperature We Can Change

How might we translate a Celsius reading into Fahrenheit? Let's try a few
values and see what the conversion does. We will use the results to connect
a formula with a short Python program.

## Try a reading

Before running this cell, what Fahrenheit value would you expect for 0°C?

```python exec
id: convert-temperature
hint: What happens if we try 0, then 100, while leaving the formula unchanged?
# We can change this reading to investigate the same rule with another input.
celsius = 0
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)
```

The output is 32. The formula scales the Celsius reading by 9/5, then adds
32. What do you notice if we increase the Celsius reading by 10? Can we
explain the change before running it?

## Take the idea further

Let's see how we might reverse the calculation if we knew the Fahrenheit
reading instead. You could write the steps in words before trying Python.
````

To make that lesson reachable, add `tutorials/experiments/starting-out.order.yaml`:

```yaml
series: Starting out
order:
  - temperature
```

Then run the [local build](../README.md#build-the-site-locally). A new module appears on
the homepage automatically. Add its slug to `tutorials/modules.yaml` if it needs
a particular position. Add a short description to `tutorials/catalogue.yaml`
to explain what we can investigate in its series. A module's optional
`series.yaml` specifies a suggested order across series.

The paths in this example describe files to create; they are not shipped lessons.

## From trying to explaining

A question should give us something to do or notice. Compare these two prompts:

- “Observe the result.”
- “When we double `celsius`, does `fahrenheit` double too? What part of the formula could explain the difference?”

The second gives us a comparison and a place to investigate. Once we have seen
a result, a direct explanation helps us make sense of it. We do not need to
turn definitions or every sentence into questions.

Use “we” for the shared investigation and “you” for the learner's own choices
and observations. “Let's see how we might…” should lead to a genuine purpose.
Avoid assuming that everyone took the previous lesson, found a step easy, or
felt the same surprise. Link to an earlier idea when it matters and explain why
someone might want to revisit it.

A useful ending returns to the opening question, then offers a way forward:
a related experiment, a practice page, or another lesson. We can describe what
that route offers without making completion a condition of entry.

## Cells and comments

A `python exec` fence has an `id:` followed by Python. Optional `hint:` and
`name:` lines give a hint and a short cell label. A plain `python` fence is an
illustration with no Run button. Keep cell IDs unique on a page and stable when
editing; saved work uses them to find the right example.

Let a comment explain a choice, a potential misunderstanding, or a useful
experiment. `# Add 32` repeats code the reader can see. `# Both scales measure
freezing water differently: 0°C corresponds to 32°F` explains why the offset
exists. If the prose already does that job, the code may need no comment.

Tutorial cells share one Python namespace in the order the learner runs them.
Each page must supply its own setup. A link to a previous lesson does not carry
variables across. A fresh browser session should be enough to test this: run
the new page's cells in order without first visiting another lesson.

Shared snippets can be included using `{{include: setup/load_readings.py}}`.
The existing readings are invented examples. If a dataset comes from elsewhere,
keep its source and attribution with the dataset rather than presenting it as
something we measured.

## Working with SQL

Tutorials currently execute Python. We can still investigate SQL inside a
runnable cell. Add this frontmatter entry so Pyodide loads SQLite:

```yaml
packages: [sqlite3]
```

Extra packages extend the usual NumPy, pandas, and matplotlib tools. Then
create a small database in a setup cell:

````markdown
```python exec
id: prepare-temperature-table
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE readings (site TEXT, evening REAL)")
db.executemany("INSERT INTO readings VALUES (?, ?)", [
    ("Cork", 14.4),
    ("Sligo", 12.0),
])
db.commit()
```

Which rows would we expect if we asked for evening temperatures above 14?
Let's run the query, then change the threshold and compare.

```python exec
id: query-temperatures
run_query(db, "SELECT site, evening FROM readings WHERE evening > 14")
```
````

`run_query` displays the returned rows. It accepts one SQL statement; parameter
values can be supplied separately as its third argument. The query lives in a
Python string here, so the editor is a Python editor. A dedicated SQL editor is
available in dewmini. A `sql exec` fence is not supported in tutorials; the
builder reports that limitation instead of shipping a cell that fails as Python.

The [Working With a Table lesson](../tutorials/computational-methods/working-with-tables/working-with-tables.md)
contains a runnable comparison between pandas filtering and SQL.

## Hints, practice, and links

Use a `hint:` for a short suggestion. A worked answer can sit beside a question
in a fold the learner chooses to open:

```html
<details class="dl-answer"><summary>A possible approach</summary>

Explain the steps and why they answer the question.

</details>
```

A hint uses `class="dl-hint"`. Put a blank line around Markdown inside a fold.
The runtime also supports staged hints described in the historical
[cell hints design](../planning/CELL_HINTS.md); use an ordinary hint unless a
particular exercise benefits from delayed feedback. Opening help is a learner's
choice, not evidence of a lack of understanding.

A practice page uses `practice_for: temperature` in its frontmatter, alongside
its own slug, title, and the same module and series. Mixed practice uses
`practice_across:` with a list of lesson slugs. The builder connects these pages.

Link to another lesson with `[label](tutorial:slug)` and optionally a section
anchor. The builder resolves the target and checks it. Use meaningful labels
so the reader can decide whether the destination will help.

## Check what the learner will receive

Build and open the lesson, try the changed examples, and follow its links.
Check numerical working separately from the page build. Deliberately failing
examples should say what we are investigating before the error appears.

Keep existing frozen version files intact. Before releasing a new published
version, consult the [versioning notes](../planning/VERSIONS.md) so saved work
remains reachable. See [publishing](PUBLISHING.md) for the complete release check.
