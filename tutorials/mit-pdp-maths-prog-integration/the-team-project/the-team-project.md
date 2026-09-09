---
title: "The Team Project"
slug: the-team-project
module: mit-pdp-maths-prog-integration
module_title: "Programming and Maths, Integrated"
year: "2026-2027"
series: reflections-and-review
version: 2026.08.23.1
covers:
  what-you-are-being-asked-to-do:
    covers: [PDP-LO12]
  three-releases-not-one-deadline:
    covers: [PDP-LO12]
  working-on-one-thing-at-once:
    covers: [PDP-LO12]
  reviewing-each-others-work:
    covers: [PDP-LO12]
---

# The Team Project

What could we learn by building a small program together? This project invites a group of three to five people to choose a problem, develop software over several weeks, and review it as it changes.

We will plan a first useful version, divide and reconnect our work, and explain our decisions. You can return to this brief throughout the project, including when the original plan needs to change. If you are exploring independently, try the release stages with a project of your own and invite someone to review one version.

[Reviewing Code and Reflecting on Our Choices](tutorial:critique-and-reflection) offers questions we can use when reviewing code.

## What You Are Being Asked to Do

Choose a small project and develop it through three releases. If you are using this brief for a class, agree dates and submission arrangements with your teacher.

What is the smallest useful thing your program could do? Begin there, then keep other ideas on a list. A small first version gives us a chance to connect our work and learn what needs changing before adding more features.

Some starting points:

- **A tool for a task you do by hand.** A timetable checker, a calculator, or a file-renaming tool.
- **A small game.** A quiz, a guessing game, or noughts and crosses.
- **An investigation with data.** Choose a dataset and use calculations or plots to explore a few questions about it.

Accounts, logins, and unfamiliar libraries bring extra work. If your idea needs one, investigate that part early. Could the first release use a local file or a smaller example while we learn how the larger version would work?

## Three Releases, Not One Deadline

Each release should give someone outside the team something they can try. It can do very little at first, provided that small part works from beginning to end.

| Release | What we aim to share | A question to ask |
|---|---|---|
| **1** | One small working example | Do our pieces connect? |
| **2** | The main feature we agreed to build | Does it help with the problem we chose? |
| **3** | A reviewed version with instructions | Can someone else use and understand it? |

For a quiz, release 1 might ask one fixed question and respond to an answer. What would that let us check about input, scoring, and output? We can add a question bank after those pieces work together.

Give each release a version number and date, and keep a copy. A reviewer can then refer to the version they tried, and we can compare it with later changes.

## Working on One Thing at Once

How might we divide the work so everyone can contribute and learn? One person could work on input, another on calculations, and another on output. Pairing or swapping roles can help us understand more than our own part.

Before connecting two functions, agree what each is called, what values it receives, and what it returns. Write down one example call and its expected result. This gives both people a concrete way to check their work.

Let each other know which files you are editing, and combine changes regularly. Version control or dated copies can help preserve earlier work. If two changes conflict, compare what each was intended to do before choosing how to combine them.

## Reviewing Each Other's Work

Before each release, let's read one another's code and try it. A review can begin with these questions:

**Can I explain what this part does?** Point to a name, comment, or example that helped. If something is unclear, describe where you lost the thread and ask the author to walk through it.

**What happens with an unexpected input?** Depending on the function, we might try an empty list, zero, a negative value, or text where a number was expected. [Understanding Errors and Debugging Python](tutorial:when-it-goes-wrong) offers examples to investigate.

**Have we solved a similar problem elsewhere?** Compare the two versions. Would sharing a function make them easier to maintain, or do they need to behave differently?

Keep a short note of what you agreed. “We are keeping the two scoring functions separate because they use different rules” explains a decision that might otherwise be puzzling later.

### After the last release

Choose specific moments to reflect on:

- What went differently from what you expected?
- Which task took more or less time than you planned?
- What would you try differently with the same brief?
- What did someone else do that you would like to learn?

A conversation, an early sketch, or a test result may be as useful to discuss as a piece of code. Explain how it affected what you did next.

## What Gets Handed In

For each release, keep the working code, a short note on what changed, and a record of who contributed what.

At the end, bring together the three releases and a reflection of about a page per person. Use the questions above to describe your own experience. If something went smoothly, explain what helped; if something remained unresolved, explain what you would investigate next.

## A Last Thing

Make asking for help part of the team's routine. “I expected this function to return a number, but I got this message” gives someone a starting point for helping. A regular check-in gives everyone room to raise questions without waiting until a deadline.

## Choosing what comes next

What did working together let you discover that you might have missed alone? You could revise one feature, try a different role on another project, or choose a lesson from the series panel that addresses a question your project raised.

## Where to Read More

Fowler, M. (2006). *Continuous Integration.*
<https://martinfowler.com/articles/continuousIntegration.html>. The
professional version of "release early, release small" — merging and
testing everyone's work together constantly, rather than once at the end.
