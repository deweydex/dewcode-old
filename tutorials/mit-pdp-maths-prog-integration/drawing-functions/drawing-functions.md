---
title: "Drawing Functions"
slug: drawing-functions
module: mit-pdp-maths-prog-integration
module_title: "Programming and Maths, Integrated"
year: "2026-2027"
series: algebra-and-functions
version: 2026.08.23.1
covers:
  a-function-is-a-machine:
    covers: [MIT-3.1]
  a-machine-has-a-picture:
    covers: [MIT-3.2]
  straight-lines:
    covers: [MIT-3.2]
  curves-that-bend:
    covers: [MIT-3.2]
  reading-an-answer-off-the-picture:
    covers: [MIT-3.2]
  undoing-a-function:
    covers: [MIT-3.1]
---

# Drawing Functions

What does a rule such as $f(x)=x^2$ look like when we draw its inputs and outputs? Let's choose some inputs, calculate the corresponding values, and put those pairs on a graph.

We will explore how the range and spacing of our inputs affect the picture, then compare functions and their intersections. Graphs will give us another way to ask questions about equations and changing quantities.


For a closer look at how a program can evaluate a polynomial, you can revisit [Writing Algebraic Expressions in Python](tutorial:expressions-come-alive) before continuing.

## A Function Is a Machine

The word "function" has been doing two jobs and nobody has separated them.

In Python, a function is a piece of code with a name. In mathematics, a function is a rule that takes an input and gives back exactly one output. **They are the same idea**, and the mathematical definition is the stricter of the two.

"Exactly one output" is the part that matters. Given the same input, a function must give the same answer every time — otherwise it is not a function, it is just a thing that happens.

```python exec
id: a-function-is-a-machine-1
def double(x):
    return x * 2


def square(x):
    return x ** 2


for value in [-2, 0, 3, 3, 3]:
    print(f"double({value}) = {double(value):>4}    square({value}) = {square(value)}")
```

What do you notice about the three results for the same input? They are all 3. Let’s compare that with a Python function that makes a random choice:

```python exec
id: a-function-is-a-machine-2
import random

def roll(x):
    return random.randint(1, 6)


for _ in range(4):
    print("roll(1) =", roll(1))
```

`roll` can return different results for the same argument; repeated results are possible too. A mathematical function assigns exactly one output to each input. If we want to model this random process mathematically, we need to include more information than the argument `1`, or describe a distribution of possible results.

The mathematical word for the set of inputs a function will accept is its **domain**, and for the set of outputs it can produce, its **range**.

```python exec
id: a-function-is-a-machine-3
import math

def reciprocal(x):
    return 1 / x


def square_root(x):
    return math.sqrt(x)


print(reciprocal(4))
print(square_root(9))

# Both of these are outside the domain of their function.
# Uncomment one at a time to see what that looks like.
# print(reciprocal(0))
# print(square_root(-1))
```

A domain is not a technicality. It is the answer to "what am I allowed to put in?", and the error you get from putting in something else is the function telling you so.

## A Machine Has a Picture

Now the connection this tutorial exists for.

A function turns one number into another. Do that for a lot of numbers, keep the pairs, and plot them — and the machine has a shape.

```python exec
id: a-machine-has-a-picture-1
import matplotlib.pyplot as plt

def draw(f, low=-5, high=5, steps=200, label=None, ax=None):
    """Plot any single-argument function over a range.

    This one helper is used for the rest of this tutorial and several after it.
    """
    xs = [low + (high - low) * i / steps for i in range(steps + 1)]
    ys = [f(x) for x in xs]
    if ax is None:
        fig, ax = plt.subplots()
        ax.axhline(0, color="black", linewidth=0.8)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.grid(alpha=0.3)
    ax.plot(xs, ys, label=label)
    if label:
        ax.legend()
    return ax


def square(x):
    return x ** 2


draw(square, label="x squared")
```

Let’s follow `draw`: it chooses x values, calls the function for each one, and plots the resulting pairs. The displayed line joins these sampled points. How might wider spacing between samples hide a bend or a gap in the function?

That is worth saying because a graph can feel like a separate object that a function somehow has. It is not. It is the function's output, written down in a different medium.

### Your turn

What happens when you plot `f(x) = x**3 - 4*x`? Before you run it, how many times do you think it will cross the horizontal axis?

```python exec
id: your-turn-1
def cubic(x):
    return x ** 3 - 4 * x


# draw(cubic, label="x^3 - 4x")
```

## Straight Lines

The simplest interesting function is a straight line, and it has exactly two things you can change about it.

```python exec
id: straight-lines-1
def line(m, c):
    """Build a line function with slope m and intercept c."""
    def f(x):
        return m * x + c
    return f


ax = draw(line(1, 0), label="m=1, c=0")
draw(line(2, 0), label="m=2, c=0", ax=ax)
draw(line(0.5, 0), label="m=0.5, c=0", ax=ax)
draw(line(-1, 0), label="m=-1, c=0", ax=ax)
ax.set_title("Changing m, keeping c at 0")
```

```python exec
id: straight-lines-2
ax = draw(line(1, 0), label="m=1, c=0")
draw(line(1, 2), label="m=1, c=2", ax=ax)
draw(line(1, -3), label="m=1, c=-3", ax=ax)
ax.set_title("Changing c, keeping m at 1")
```

Two numbers, two completely separate effects. **`m` tilts the line and `c` slides it up and down**, and neither one interferes with the other.

`line` returns another function. `line(2, 0)` hands you back a new function that multiplies by 2. That pattern is useful whenever you want a family of similar functions, and you will use it repeatedly from here on.

The names are conventional rather than meaningful — `m` for the slope, `c` for where it crosses the vertical axis. Different countries use different letters for the same two things.

### Your turn

Which of these three lines are parallel? Make a prediction, then plot them to check.

```python exec
id: your-turn-2
# a: y = 3x + 1
# b: y = -3x + 1
# c: y = 3x - 4

# Your prediction as a comment, then plot all three on one pair of axes.
```

Slope, and what it means to say two lines are perpendicular, gets a tutorial of its own — [Lines and Distances](tutorial:lines-and-distances), which comes after this one. Here a line is just one more function to draw.

## Curves That Bend

A quadratic has an `x²` in it. That single change turns the straight line into a curve with a turning point.

```python exec
id: curves-that-bend-1
def quadratic(a, b, c):
    def f(x):
        return a * x ** 2 + b * x + c
    return f


ax = draw(quadratic(1, 0, 0), label="x^2")
draw(quadratic(2, 0, 0), label="2x^2", ax=ax)
draw(quadratic(0.3, 0, 0), label="0.3x^2", ax=ax)
draw(quadratic(-1, 0, 0), label="-x^2", ax=ax)
ax.set_ylim(-10, 10)
ax.set_title("What the a in ax^2 does")
```

A bigger `a` makes it narrower; a negative `a` turns it upside down. Same "one coefficient, one visible change" pattern as the line.

And a cubic bends twice.

```python exec
id: curves-that-bend-2
def cubic(a, b, c, d):
    def f(x):
        return a * x ** 3 + b * x ** 2 + c * x + d
    return f


ax = draw(cubic(1, 0, 0, 0), low=-3, high=3, label="x^3")
draw(cubic(1, 0, -4, 0), low=-3, high=3, label="x^3 - 4x", ax=ax)
ax.set_title("Cubics")
```

There is a pattern here that holds generally: **the highest power tells you how many times the curve can turn.** A line (`x¹`) does not turn. A quadratic (`x²`) turns once. A cubic (`x³`) turns at most twice. It is a good rule of thumb for sketching something before you plot it.

Use your polynomial evaluator from *Expressions Come Alive* if you still have it — it does exactly what the functions above do, and it was written before you had anywhere to draw its output.

## Reading an Answer Off the Picture

Here is the habit everything after this depends on.

**Where a curve crosses the horizontal axis, the function is zero.** So solving `f(x) = 0` and finding where the curve crosses are the same question.

```python exec
id: reading-an-answer-off-the-picture-1
f = quadratic(1, -5, 6)
ax = draw(f, low=-1, high=6, label="x^2 - 5x + 6")
ax.set_ylim(-2, 8)
ax.set_title("Where does it cross?")
```

It crosses at 2 and at 3. Check that against the solver from *Cracking Equations* and you will get the same two numbers.

Two different methods, one answer. That is worth doing at least once for something you already know, because it is what tells you the picture can be trusted for something you do not.

The picture also answers questions the formula does not obviously answer:

```python exec
id: reading-an-answer-off-the-picture-2
ax = draw(quadratic(1, -5, 6), low=-1, high=6, label="x^2 - 5x + 6")
draw(line(1, -1), low=-1, high=6, label="x - 1", ax=ax)
ax.set_ylim(-3, 8)
ax.set_title("Where are these two equal?")
```

Two curves cross where the two functions are equal. Reading those two points off the graph solves `x² − 5x + 6 = x − 1` without doing any algebra at all — and it works just as well for equations that have no tidy algebraic method.

### Your turn

How might you find, from a picture, roughly where `x³ − 4x = 1`?

```python exec
id: your-turn-3
# Plot x^3 - 4x and the horizontal line y = 1 on one pair of axes,
# then read off the crossings.
```

## Undoing a Function

The last idea, and the one that needs the most care with the least mathematics.

An **inverse function** undoes what a function did. If `f` turns 3 into 6, its inverse turns 6 back into 3.

```python exec
id: undoing-a-function-1
def double(x):
    return x * 2


def halve(x):
    return x / 2


for value in [1, 5, -3, 0]:
    print(f"{value} -> double -> {double(value)} -> halve -> {halve(double(value))}")
```

Every one comes back to where it started. That round trip is what "inverse" means, and it is a test you can run rather than a definition to accept.

The picture of an inverse is a reflection. Swapping the inputs and outputs swaps the axes, so the graph flips across the diagonal line `y = x`.

```python exec
id: undoing-a-function-2
import math

ax = draw(lambda x: x ** 2, low=0, high=4, label="x squared")
draw(math.sqrt, low=0, high=4, label="square root", ax=ax)
draw(lambda x: x, low=0, high=4, label="y = x", ax=ax)
ax.set_ylim(0, 4)
ax.set_aspect("equal")
ax.set_title("A function and its inverse, mirrored in y = x")
```

### When you cannot undo it

Not every function has an inverse, and the reason is the "exactly one output" rule biting from the other end.

```python exec
id: undoing-a-function-3
def square(x):
    return x ** 2


print("square(3) =", square(3))
print("square(-3) =", square(-3))
```

Both 3 and −3 give 9 when squared. Which input should an inverse return? To define an inverse function, we need to restrict the original domain so each output has just one possible input.

The square-root function uses the nonnegative root, so `math.sqrt(9)` returns 3. On the domain $x \geq 0$, squaring and taking the square root undo one another. What would change if we restricted squaring to $x \leq 0$ instead?

**A function can only be undone if it never sends two different inputs to the same output.** Doubling can. Squaring cannot, unless you restrict what you will feed it.

### Your turn

Does `f(x) = x³` have an inverse over all the numbers? Answer by thinking about whether two different inputs can give the same output — then check with a plot.

```python exec
id: your-turn-4
# Your reasoning as a comment, then the plot.
```

## Reflection

A function is a rule with exactly one output per input, and that rule has a shape.

What to take from this.

**A graph is output, not decoration.** It is a long list of (x, y) pairs seen from a distance, and everything you can compute you can also draw.

**One coefficient, one visible change.** Lines have two numbers, quadratics have three, and each of them does a separate thing to the picture. That pattern comes back in every family of curves in the rest of the course.

**A point on the x-axis has output zero.** Finding where a graph meets that axis therefore helps us solve an equation. The graph can suggest a solution; substitution or a numerical method helps us check it more precisely.

**An inverse is a round trip, and not everything has one.** Whether a function can be undone is a question about whether two inputs ever collide.

In a few sentences, which did you find easier for `x² − 5x + 6 = 0` — the formula or the picture? What would change your answer?

## Choosing what comes next

The [practice page](tutorial:drawing-functions-practice) offers more examples, with answers you can open when they help. If you want to continue this route, [Parabolas](tutorial:parabolas) explores the next set of questions. You can also choose another lesson from the series panel.

## Where to Read More

Khan Academy. *Domain and Range of a Function.*
<https://www.youtube.com/watch?v=O0uUVH8dRiU>. The same two ideas this
page introduces through `reciprocal` and `square_root`, from a graph
instead of an error message.
