---
title: "Using an Editor and Inspecting Python"
slug: the-tools-around-your-code
module: fundamentals-of-oop
module_title: "Fundamentals of Object Oriented Programming"
year: "2026-2027"
series: programming-with-objects
version: 2026.09.05.1
covers:
  an-environment-you-are-already-in:
    covers: [FOOP-LO5]
  errors-worth-reading:
    covers: [FOOP-LO5]
  what-the-editor-already-knows:
    covers: [FOOP-LO5]
  where-a-bigger-project-lives:
    covers: [FOOP-LO5]
---

# Using an Editor and Inspecting Python

What helps us investigate a program while we are writing it? Let's explore what an editor, a running Python session, and error messages can each tell us.

We will use the page and dewmini to inspect code and its results. The aim is to choose a useful tool when we want to test an idea, examine a value, or find where an unexpected result began.


If you would like to revisit the ideas leading into this lesson, [Objects and Classes](tutorial:objects-and-classes) offers a starting point. You can return here whenever you are ready.

## An Environment You Are Already In

This page gives us an editor, a way to run code, and a place to inspect the
result. Those tools form a small *development environment*. Let's explore how
we can use each one when a program produces something we did not expect.

The separate dewmini workspace also offers files and several kinds of cell.
We can use it when we want to develop an experiment beyond a tutorial example.

## Errors Worth Reading

```python exec
id: errors-worth-reading-1
class Basket:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        self.items.appendd((name, price))


basket = Basket()
basket.add("bread", 2.50)
print(basket.items)
```

Try running that cell. It fails — and that is the point here, not a
problem. The message on screen is worth reading slowly rather than
skimming past. It names the line and the mistake: `Basket` objects have
no method called `appendd`, and it usually names something close to
what you meant. A development environment's whole job, in this moment,
is to get you to that sentence as fast as possible. What is on screen is
trimmed down to your own code, not buried in everything Python did to
get there.

Now try changing `appendd` back to `append` and running the cell again.
The empty list was never the problem. One misspelled word was the
problem, and now you can see exactly why.

## What the Editor Already Knows

Click at the end of the comment in the cell below, press Enter, and
start typing `bas`. A short list of names appears before you finish the
word, `basket` among them — press Tab, or click it, to finish typing it
for you. Pause instead over a name already on the page, `Basket` in the cell
above included. Its docstring or its shape shows up, with no need to
scroll back to find it.

```python exec
id: what-the-editor-already-knows-1
# type here
```

Neither of those needed a lookup. The editor already knew, because it
was reading the same code you were. That is what an integrated
environment adds over a plain text file: it is not neutral about what
you are writing. It is helping.

## Where a Bigger Project Lives

A page like this one holds one script and no memory between visits. A
real project grows past that: several files, a class in one place used
from another, work you want to find again next week. That is exactly
what dewmini is for.

Three things there do a real project's actual work. **Files** is a real
filesystem. Write `shapes.py` in it, and a cell elsewhere can
`import shapes`, the way any real Python program is spread across
several files. **Variables**, in the Workbench, lists every name in your
current session: its type, and a short summary of its value. It
updates every time you run a cell, answering "did that work?" without
printing everything twice. A runaway cell is one stuck in a loop that
will not end. Press the **Stop** button next to it, and it stops right
away, rather than waiting to finish on its own.

None of this is a new set of instructions to learn. It is what an
environment does around the code you already know how to write. It
runs your code, shows you what broke, and keeps track of what you
named things. Your own thinking then stays on the problem, not on the
tool.

## Choosing what comes next

Let’s return to our opening question: What helps us investigate a program while we are writing it? Which example would you use to explain your answer to someone else?

The [practice page](tutorial:the-tools-around-your-code-practice) offers more examples, with answers you can open when they help. If you want to continue this route, [One Class, Many Methods](tutorial:one-class-many-methods) explores the next set of questions. You can also choose another lesson from the series panel.
