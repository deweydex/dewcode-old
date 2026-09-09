---
title: "Values, Decisions, and Loops Inside Classes"
slug: the-moves-you-already-know
module: fundamentals-of-oop
module_title: "Fundamentals of Object Oriented Programming"
year: "2026-2027"
series: programming-with-objects
version: 2026.09.05.1
covers:
  the-handful-of-moves:
    covers: [FOOP-LO2]
  the-same-moves-inside-a-class:
    covers: [FOOP-LO2]
  one-method-several-moves:
    covers: [FOOP-LO2]
---

# Values, Decisions, and Loops Inside Classes

Where do familiar programming ideas appear inside a class? Let's follow a small program and look for values, sequences of steps, decisions, and repetition.

We will connect those ideas with methods and objects. If classes are new to you, this is a chance to inspect their shape before building one; the linked explanations are available whenever a Python feature needs another example.

## The Handful of Moves

Let’s follow a running total and look for four programming ideas we can
use again inside a class.

```python exec
id: the-handful-of-moves-1
amounts = [40, -5, 25, 10]
total = 0

for amount in amounts:
    if amount >= 0:
        total = total + amount

print(total)
```

All four moves are here, each doing its usual job. `total = 0` stores
a value.
`for amount in amounts:` repeats a step once for each amount, an
*iteration*. `if amount >= 0:` chooses between two paths, a
*selection*. The lines themselves run in the order they are written, a
*sequence*. We can use these four ideas to describe the steps in this
program, then look for the same ideas inside a class.

## The Same Moves, Inside a Class

A class does not remove any of those four moves. It gives them a new
place to live: inside `__init__` and inside a method, both reached
through `self`.

```python exec
id: the-same-moves-inside-a-class-1
class Basket:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        if price >= 0:
            self.items.append((name, price))

basket = Basket()
basket.add("bread", 2.50)
basket.add("milk", 1.80)
basket.add("mistake", -5)

print(basket.items)
```

```hint
after: 3 identical errors
Which of the four moves is the line the error points at doing: storing a
value, choosing a path, or repeating a step? If Python says it cannot find
a name, is `self.` in front of that name where the class stores it, and is
it missing where the error is?
```

`self.items = []` stores a value, just like `total = 0` did above. This
time, though, the value lives on the object instead of in a plain
variable.
`if price >= 0:` inside `add()` is the same selection as before, only
now it decides whether *this object's* list should grow. The item
priced `-5` never made it in.

## One Method, Several Moves

A single method can use more than one of these moves at once, the same
way a plain function could.

```python exec
id: one-method-several-moves-1
class Basket:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        if price >= 0:
            self.items.append((name, price))

    def total(self):
        running_total = 0
        for name, price in self.items:
            running_total = running_total + price
        return running_total

basket = Basket()
basket.add("bread", 2.50)
basket.add("milk", 1.80)

print(basket.total())
```

`total()` stores a value (`running_total = 0`), then repeats a step once
per item in the basket (iteration), adding each price in turn. It
repeats the pattern from this tutorial's very first cell: storing, then
iterating, now written as a method instead of a standalone block.

Object orientation adds one place to put these four moves: inside a
class, reached through `self`. Each object then keeps its own copy of
whatever it stores. It does not add a fifth move to learn. Every method
you write from here on, however it is built, is still storing,
sequencing, choosing, and repeating.

## Choosing what comes next

Let’s return to our opening question: Where do familiar programming ideas appear inside a class? Which example would you use to explain your answer to someone else?

The [practice page](tutorial:the-moves-you-already-know-practice) offers more examples, with answers you can open when they help. If you want to continue this route, [Objects and Classes](tutorial:objects-and-classes) explores the next set of questions. You can also choose another lesson from the series panel.
