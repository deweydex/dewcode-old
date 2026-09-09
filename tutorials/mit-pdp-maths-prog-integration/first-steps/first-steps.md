---
title: "Your First Python Calculations"
slug: first-steps
module: mit-pdp-maths-prog-integration
module_title: "Programming and Maths, Integrated"
year: "2026-2027"
series: programming-foundations
version: 2026.08.23.2
covers:
  what-is-an-algorithm:
    covers: [MIT-6.1, PDP-LO2]
  pseudocode-planning-before-coding:
    covers: [PDP-LO5, PDP-LO6]
  a-few-more-things-python-can-do:
    covers: [PDP-LO4]
---

# Your First Python Calculations

What happens when we ask a computer to follow a few instructions? Let's begin with a message and a calculation, then see how we might turn an everyday task into a small program.

We will use Python to try our ideas and plain-language steps to plan them. By the end, we will have a temperature converter and a way to describe how it works. You can change the examples as we go; comparing your result with a prediction is part of the investigation.

## How this page works

You are looking at a page you can run. Most of it is ordinary reading — like
this paragraph. Interleaved with the reading are *cells*: small boxes of Python
that you can edit and run, with the result appearing directly underneath.

The Python runs inside this browser tab, on the machine in front of you.
Nothing is installed, and nobody else can see what you type. If you make a
mess of a cell, the **reset** button on it puts back the version you started
with.

To run a cell, press its **Run** button, or hold Ctrl and press Enter. Try it
with the cell below.

```python exec
id: how-this-page-works-1
print("Hello, world!")
```

If you saw `Hello, world!` appear below the cell, everything is working. If the result does not appear, Python may still be loading — the page's status message can help explain what is happening. You can also ask your teacher to look with you.

That single line is a complete Python program -- it tells the computer to display a message. The `print()` part is a *function* (we will learn much more about functions later), and the text in quotes is what we want it to display.

Let's try a few more things.

```python exec
id: how-this-page-works-2
# This is a comment. Python ignores everything after the # symbol.
# We can use a comment to explain a choice to someone reading our code.

print("Python can do arithmetic too:")
print(2 + 3)
print(10 * 7)
print(100 / 4)
```

Notice that Python can work with numbers directly -- no quotes needed. The four basic operations are `+` (addition), `-` (subtraction), `*` (multiplication), and `/` (division). There are a few more we will meet shortly.

### Your turn

What calculation could we try next? In the cell below, you could work out how many hours there are in a week, or how many seconds in a day — or choose numbers of your own. Use `print()` to display the results, and a comment to explain what each calculation does.

```python exec
id: your-turn-1
# What calculation would help us answer a question of your own?
```

## What is an Algorithm?

An *algorithm* is a sequence of clear, unambiguous steps that accomplish a task. You follow algorithms all the time without thinking about them. Making a cup of tea is an algorithm:

1. Fill the kettle with water
2. Turn the kettle on
3. While the water has not boiled, wait
4. Pour water into a cup containing a tea bag
5. Wait a few minutes
6. Remove the tea bag

This example has all the hallmarks of a good algorithm: it starts from a known state (you have a kettle, water, a cup, and a tea bag), the steps are in a specific order, and it terminates (you end up with tea). It even has a *loop* in step 3 -- "while the water has not boiled, wait" repeats the waiting until a condition is met.

A program expresses instructions in a language the computer can execute. If a result surprises us, we can compare those instructions with the task we intended. Which step needs to become more precise?

### Your turn

What is a simple everyday task you could write out as a numbered sequence of steps? Making breakfast, getting to college, logging into a computer -- anything you like. How specific would it have to be for someone who had never done it before to follow along?

You could write the steps on paper, in a notebook, or in **Your notes** under Settings — wherever is easiest.

## Pseudocode: Planning Before Coding

Before we write actual Python, it helps to plan what we want to do in plain English (or a mix of English and code-like structure). This is called *pseudocode*, and it is one of the most valuable habits you can develop.

Here is an example. Suppose we want to convert a temperature from Celsius to Fahrenheit. The formula is: multiply by 9, divide by 5, then add 32.

**Pseudocode:**
```
GET the temperature in Celsius
MULTIPLY it by 9
DIVIDE the result by 5
ADD 32 to get Fahrenheit
DISPLAY the result
```

Now let's turn that into Python:

```python exec
id: pseudocode-planning-before-coding-1
# Temperature conversion: Celsius to Fahrenheit
celsius = 20
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)
```

We have described the calculation in words and then expressed it in Python. How does each line of the plan connect with the formula? Pseudocode is one way to make those steps visible before we work on the syntax; we can use it whenever it helps clarify a problem.

### Your turn

Here is a different formula: to convert kilometres to miles, multiply by 0.621371. How might that look as pseudocode?

Let's try the pseudocode first, as comments in the cell below — a line of plain
English per step. Then each line can become Python underneath it. Working this
way keeps the thinking and the code side by side, which is exactly what you
want when a step turns out to be harder than it looked.

```python exec
id: your-turn-2
# Which Python instruction could carry out each step we described?
```

## A Few More Things Python Can Do

Let's explore a bit more before we wrap up. Python follows the standard mathematical order of operations (sometimes called PEMDAS or BODMAS): parentheses first, then exponents, then multiplication and division, then addition and subtraction.

```python exec
id: a-few-more-things-python-can-do-1
# Order of operations
print(2 + 3 * 4)       # multiplication happens first: 2 + 12 = 14
print((2 + 3) * 4)     # parentheses override: 5 * 4 = 20

# Python has a power operator: **
print(2 ** 3)           # 2 to the power of 3 = 8
print(10 ** 2)          # 10 squared = 100

# And two types of division
print(17 / 5)           # regular division: 3.4
print(17 // 5)          # integer (floor) division: 3
print(17 % 5)           # remainder (modulo): 2
```

That last operator, `%` (called modulo), gives us the remainder after division. It turns out to be surprisingly useful. For instance, a number is even if its remainder when divided by 2 is zero. We will use this idea a lot.

### Your turn

Let's try predicting what each line will print before we run the cell. Write a prediction next to each comment, then run the cell and compare. Getting a prediction wrong is the useful case — that is the moment you find out what Python is actually doing rather than what you assumed. If you would rather run it first and then work out why, that works too.

```python exec
id: your-turn-3
# Your prediction next to each line, then run the cell
print(3 ** 4)           # prediction: 
print(100 // 7)         # prediction: 
print(100 % 7)          # prediction: 
print(2 ** 10)          # prediction: 
print(15 % 4)           # prediction: 
```

## Wrapping Up

In this first tutorial we have covered:

- Running code in cells, and reading what comes back
- Using `print()` to display output
- Writing comments with `#`
- Basic arithmetic: `+`, `-`, `*`, `/`, `//`, `%`, `**`
- Order of operations
- The idea of an algorithm as a sequence of clear steps
- Pseudocode as a planning tool before writing code

That is a solid foundation. In the next tutorial we will learn about *variables* -- how to store information and work with different types of data -- and we will start exploring the different number systems that computers use.

### Reflection

A few sentences about this tutorial, whenever you are ready. What made sense? What was confusing? What are you curious about? You could write in **Your notes** under Settings, or just think it over.

## Choosing what comes next

Let’s return to our opening question: What happens when we ask a computer to follow a few instructions? Which example would you use to explain your answer to someone else?

The [practice page](tutorial:first-steps-practice) offers more examples, with answers you can open when they help. If you want to continue this route, [Variables: Storing Values and Calculating](tutorial:storing-and-computing) explores the next set of questions. You can also choose another lesson from the series panel.

## Where to Read More

Everything here is covered elsewhere too, often in a form that will suit you
better than this one. These are worth your time.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapters 1 and 2 cover this tutorial's ground at greater length, and the book is
written for exactly this audience.

Python Software Foundation. *The Python Tutorial*, sections 3.1 and 3.1.1.
<https://docs.python.org/3/tutorial/introduction.html>. The official reference
for the arithmetic operators, including the exact behaviour of `//` and `%`.

Computerphile (2017). *What on Earth is an Algorithm?*
<https://www.youtube.com/watch?v=X0HHUlAiA4E>. Nine minutes on what does and
does not count as an algorithm, which is a harder question than it first looks.

Khan Academy. *Intro to algorithms*.
<https://www.khanacademy.org/computing/computer-science/algorithms>. Worked
through slowly, with exercises, if the pace here was too quick.
