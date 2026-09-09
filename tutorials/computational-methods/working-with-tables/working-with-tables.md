---
title: "Exploring Tables with pandas and SQL"
slug: working-with-tables
module: computational-methods
module_title: "Computational Methods"
year: "2026-2027"
series: python-fundamentals
packages: [sqlite3]
version: 2026.08.23.1
---

# Exploring Tables with pandas and SQL

Which place was warmest in the evening, and where did the temperature rise most? Let's explore those questions with four invented readings, small enough that we can compare a program's answer with our own calculation.

We will use pandas, a Python library for tables, to select rows and summarise columns. Its table structure is called a *DataFrame*. By the end, we can turn a question about the readings into a calculation and explain what the returned table means.


If you would like to revisit the ideas leading into this lesson, [Getting Started with Computational Experiments](tutorial:first-steps) offers a starting point. You can return here whenever you are ready.

## The shared table

Let’s load the four invented readings. Which columns contain measurements,
and which column tells us where each reading belongs?

```python exec
id: setup
{{include: setup/load_readings.py}}
readings
```

A DataFrame renders as a table rather than as text, which makes it much easier
to see what you have.

## Asking a question of the table

Which sites have an evening reading above fourteen degrees? Before running
the next cell, let’s choose those rows by looking at the table. Then we can
compare our selection with Python’s result.

The comparison gives a True or False value for every row. Putting that result
inside the outer brackets keeps the rows where the comparison is True.

```python exec
id: filter-evening
hint: Try printing readings["evening"] > 14 on its own first, to see the shape of the answer.
readings[readings["evening"] > 14]
```

## Asking the same question with SQL

How might we ask for those rows in a database? *SQL* is a language for working
with tables. Let's copy our readings into a small SQLite database so we can
compare two ways of asking the same question.

```python exec
id: prepare-sql-readings
import sqlite3

# A fresh connection lets us repeat this setup without accumulating old rows.
db = sqlite3.connect(":memory:")
readings.to_sql("readings", db, index=False, if_exists="replace")
```

The query below chooses two columns from rows where the evening reading is
above fourteen. Which names do you expect to see? We can change `14` to another
threshold and compare this result with the pandas filter above.

```python exec
id: query-sql-readings
run_query(db, "SELECT site, evening FROM readings WHERE evening > 14")
```

`SELECT` names the columns we want, `FROM` names the table, and `WHERE` gives
the condition. We are running the SQL through a Python helper here; dewmini
also offers a dedicated SQL cell when we want to write queries on their own.
The database is a copy of the table at the moment we ran the setup. If we
change `readings`, how could we bring that copy up to date?

## Checking your own answer

How could we compare a calculation with a value we worked out ourselves?
`check` compares the two and reports whether they agree within a tolerance.
A difference gives us something specific to investigate.

```python exec
id: check-mean
hint: The mean of a column is readings["morning"].mean().
check(readings["morning"].mean(), 10.85)
```

If you would rather go back to where this series started, the
[first tutorial](tutorial:first-steps) is still there.

## Choosing what comes next

Let’s return to our opening question: Which place was warmest in the evening, and where did the temperature rise most? Which example would you use to explain your answer to someone else?

The [practice page](tutorial:working-with-tables-practice) offers more examples, with answers you can open when they help. You can also choose another lesson from the series panel.

## Where to Read More

Corey Schafer (2020). *Python Pandas Tutorial (Part 4): Filtering — Using
Conditionals to Filter Rows and Columns.*
<https://www.youtube.com/watch?v=Lw2rlcxScZY>. The exact operation this page
teaches — selecting rows with a comparison — worked through on a different
dataset.

pandas development team. *10 minutes to pandas.*
<https://pandas.pydata.org/docs/user_guide/10min.html>. The official quick
tour of the DataFrame, for the parts this page did not have room to cover.
