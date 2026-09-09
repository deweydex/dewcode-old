---
title: "Solving Linear Equations with Matrices"
slug: solving-systems
module: computational-methods
module_title: "Computational Methods"
year: "2026-2027"
series: matrices
version: 2026.08.24.1
covers:
  a-system-you-can-already-solve:
    touches: [CMPS-LO4]
  three-unknowns-row-by-row:
    covers: [CMPS-LO4]
    touches: [MIT-1.12]
  reading-off-the-answer:
    covers: [CMPS-LO4]
  checking-your-work:
    covers: [CMPS-LO4]
---

# Solving Linear Equations with Matrices

How might a matrix help us find values that satisfy several equations at once? Let's begin with two unknowns and compare an inverse-based solution with direct substitution.

Then we will explore elimination for larger systems, where writing out an inverse becomes cumbersome. Substituting the results into every original equation will help us check whether we have found a solution.


If you would like to revisit the ideas leading into this lesson, [Determinants and Inverse Matrices](tutorial:undoing-it) offers a starting point. You can return here whenever you are ready.

## A System You Can Already Solve

$$\begin{cases} 2x + 3y = 7 \\ x - y = 1 \end{cases}$$

As a matrix equation, this is $A\mathbf{x} = \mathbf{b}$:

```python exec
id: a-system-you-can-already-solve-1
def det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]

def inverse(M):
    d = det2(M)
    a, b = M[0]
    c, e = M[1]  # e stands in for the formula's own d, already taken by the determinant above
    return [[e / d, -b / d], [-c / d, a / d]]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

def multiply(a, b):
    bt = transpose(b)
    return [[dot(row, col) for col in bt] for row in a]

A = [[2, 3], [1, -1]]
b = [[7], [1]]
x = multiply(inverse(A), b)
print(x)
```

The cell gives `x = 2, y = 1`. Do those values satisfy both equations?
Let's substitute them into each left-hand side and compare with the
right-hand side. This gives us a check without relying on the matrix code.

### Your turn

Can you confirm it? Solve $2x + 3y = 7$ and $x - y = 1$ by substitution, on
paper, and check that it agrees with the cell above.

```python exec
id: a-system-you-can-already-solve-2
```

## Three Unknowns, Row by Row

$$\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \end{cases}$$

A third unknown means a third column, and the 2×2 inverse formula from the
last tutorial has nothing to say about a 3×3 matrix — there is a version of
it, but it gets complicated fast. *Gaussian elimination* sidesteps the
question entirely: rather than inverting anything, it simplifies the system
itself, one row operation at a time, until the answer can be read straight
off.

Written as an *augmented matrix* — the coefficients, with the right-hand side
tacked on as one more column — the system above is:

```python exec
id: three-unknowns-row-by-row-1
M = [[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]]
for row in M:
    print(row)
```

What could we change about these rows while keeping the same solutions?
Think of each row as an equation. Three operations preserve its solutions:
swapping two rows, scaling a row by a non-zero number, and replacing a row
with itself plus a multiple of another row. The goal is to use them to get
zeros into the bottom-left corner, one column at a time.

```python exec
id: three-unknowns-row-by-row-2
M[1] = [M[1][k] - 2 * M[0][k] for k in range(4)]
print("R2 = R2 - 2*R1:", M[1])

M[2] = [M[2][k] - 1 * M[0][k] for k in range(4)]
print("R3 = R3 - R1:", M[2])
```

Both rows now start with 0 — $x$ has been eliminated from them. One column
of zeros to go: use row 2 to clear the $y$ out of row 3 as well.

```python exec
id: three-unknowns-row-by-row-3
M[2] = [3 * v for v in M[2]]
print("R3 = 3*R3:", M[2])

M[2] = [M[2][k] + M[1][k] for k in range(4)]
print("R3 = R3 + R2:", M[2])
```

Print `M` now. Every row starts with more zeros than the one above it — a
staircase, called *row echelon form*.

```python exec
id: three-unknowns-row-by-row-4
for row in M:
    print(row)
```

## Reading Off the Answer

The last row now says one thing about one unknown: $-7z = -21$.

### Your turn

How would you work back up the staircase? Solve the last row for $z$,
substitute that into row 2 — which now only has $y$ and $z$ in it — to get
$y$, then substitute both into row 1 to get $x$.
Store your results in Python variables named `z`, `y`, and `x` before
running the following check cell.

```python exec
id: reading-off-the-answer-1
hint: Row 2 is -3y - z = -9. Once you know z, that's one equation in one unknown.
# Start with the last row: what value of z makes -7*z equal -21?
# Store z, then use it to calculate y, and finally x.
```

```python exec
id: reading-off-the-answer-2
check([x, y, z], [1, 2, 3])
```

## Checking Your Work

The real test is not whether the elimination steps look right — it is
whether $x$, $y$, $z$ actually satisfy the *original* three equations, before
any row operation touched them.

### Your turn

What happens when you substitute your answer into all three of the original
equations — $x+y+z$, $2x-y+z$, and $x+2y-z$? Confirm each gives the
right-hand side it is supposed to: 6, 3, and 2.

```python exec
id: checking-your-work-1
```

How might we repeat these steps with four unknowns? The same row operations
apply, although choosing a suitable pivot needs care. Numerical solvers use
methods based on elimination, often swapping rows to reduce rounding problems.
Solving directly avoids calculating a whole inverse when we only need one
solution. It does not remove rounding error or guarantee a solution for every system.

## Reflection

We used an inverse for two unknowns and elimination for three. An inverse
can also exist for a larger matrix; our small 2×2 formula simply does not
calculate it. What made elimination useful here?

Which steps would you want Python to repeat for us, and which results would
you still check yourself? Try changing one right-hand side and predicting
which parts of the working will need to change. Substitution gives us a way
to check the new result independently.

## Choosing what comes next

The [practice page](tutorial:solving-systems-practice) offers more examples, with answers you can open when they help. If you want to continue this route, [Markov Chains: Following Changes Between States](tutorial:where-chains-lead) explores the next set of questions. You can also choose another lesson from the series panel.

## Where to Read More

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter 13:
Change of Basis.* <https://www.youtube.com/watch?v=P2LTAUO1TdA>. Not about
elimination directly, but the clearest available picture of what a system of
equations is actually asking, geometrically.

Kalid Azad (BetterExplained). *Linear Algebra Guide.*
<https://betterexplained.com/articles/linear-algebra-guide/>. An intuition-first
companion to the mechanical row operations in this tutorial.

Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.).
Wellesley-Cambridge Press. Chapter 2 covers Gaussian elimination as the
central algorithm of the whole subject, which by the end of this series is a
fair description of why it is here.
