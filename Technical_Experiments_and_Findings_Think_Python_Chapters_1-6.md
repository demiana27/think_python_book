# Technical Experiments & Findings

## Think Python -- Chapters 1 to 6

## 1. Overview

During the first six chapters of _Think Python_, I worked on practical
exercises and small experiments to understand Python fundamentals,
program execution, functions, debugging, conditionals, and recursion.

Instead of focusing only on writing code that produces the correct
output, I practiced understanding how the code executes, testing
different cases, identifying errors, and improving the structure of my
solutions.

The following experiments summarize the main technical concepts explored
and the findings obtained.

---

## 2. Variables, Expressions, and Data Types

### Experiment 1: Variable Assignment and Reassignment

```python
x = 10
y = x
x = 20

print(x)
print(y)
```

**Output:**

```text
20
10
```

**Finding:** Assigning `x` to `y` copies the current integer value.
Reassigning `x` later does not change `y`. This helped me understand
variable assignment and how Python handles immutable objects such as
integers.

### Experiment 2: Arithmetic Operators

Tested different arithmetic operators:

```python
print(5 / 2)
print(5 // 2)
print(5 % 2)
print(5 ** 2)
```

**Output:**

```text
2.5
2
1
25
```

**Finding:** - `/` performs regular division. - `//` performs floor
division. - `%` returns the remainder. - `**` calculates the power.

These operators became particularly useful in exercises involving time
calculations, divisibility, and mathematical functions.

### Experiment 3: Data Types and Input Conversion

Tested how Python handles user input:

```python
a = input("Enter a number: ")
b = input("Enter another number: ")

print(a + b)
```

Entering `3` and `4` produces `34`, because `input()` returns strings.

After converting the values:

```python
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

print(a + b)
```

The result becomes `7`.

**Finding:** Understanding data types and explicit type conversion is
essential. A program may execute without errors but still produce an
incorrect result because of the type of its values.

---

## 3. Functions, Scope, and Program Execution

### Experiment 4: Function Arguments and Return Values

Practiced defining functions, passing arguments, and returning
calculated values.

```python
def add(a, b):
    result = a + b
    return result

answer = add(5, 3)
print(answer)
```

**Output:**

```text
8
```

**Finding:** A function can receive input through parameters, process
it, and return a result to the part of the program that called it.

### Experiment 5: Local and Global Scope

Explored the difference between variables defined inside and outside
functions.

```python
x = 10

def test():
    y = 5
    print(x)
    print(y)

test()
```

**Finding:** A function can access a global variable, but a local
variable belongs to its function and cannot normally be accessed from
outside it.

### Experiment 6: Function Calls and the Call Stack

Explored how functions call other functions:

```python
def first():
    second()

def second():
    third()

def third():
    print("Hello")

first()
```

**Output:**

```text
Hello
```

**Finding:** Python executes nested function calls using a call stack.
Each function call creates a new execution frame, and execution returns
to the previous function when the current one finishes.

---

## 4. Turtle Graphics and Problem Decomposition

Used the `jupyturtle` library to understand how simple drawing
instructions can be combined to create more complex shapes.

### Experiment 7: Drawing a Polygon

```python
def polygon(n, length):
    angle = 360 / n

    for i in range(n):
        forward(length)
        left(angle)
```

**Finding:** A polygon can be generalized by changing the number of
sides and the length of each side. This introduced the idea of
generalization: writing one function that works for multiple inputs.

### Experiment 8: Drawing a Circle Using a Polygon

Approximated a circle using multiple short straight lines.

```python
import math

def circle(radius):
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)
```

**Finding:** A circle can be approximated using a polygon with many
small sides. Increasing the number of sides makes the approximation
smoother.

### Experiment 9: Drawing a Spiral

Used a loop to increase the turtle's movement distance after every
iteration.

```python
def spiral():
    length = 1

    for i in range(100):
        forward(length)
        left(90)
        length = length + 2
```

**Finding:** Changing a variable during each loop iteration creates a
changing drawing pattern. This helped connect loops, variable updates,
and visual output.

---

## 5. Conditionals and Boolean Logic

### Experiment 10: Testing Divisibility

```python
def is_divisible(x, y):
    return x % y == 0
```

**Test cases:**

Input Expected Result

---

`is_divisible(10, 2)` `True`
`is_divisible(10, 3)` `False`
`is_divisible(15, 5)` `True`
`is_divisible(15, 4)` `False`

**Finding:** The modulus operator can be used to determine whether a
number is divisible by another number. Boolean expressions can directly
return `True` or `False`, without requiring unnecessary `if/else`
statements.

### Experiment 11: Triangle Validation

Implemented a function to check whether three given side lengths can
form a triangle.

```python
def is_triangle(a, b, c):
    if a + b >= c and a + c >= b and b + c >= a:
        return True
    else:
        return False
```

**Finding:** Boolean expressions can combine multiple conditions using
`and`. All three conditions must be satisfied for the function to return
`True`.

The exercise also demonstrated the importance of choosing the correct
comparison operators.

### Experiment 12: User Input and Conditional Testing

Combined `input()`, type conversion, and conditional logic to allow
users to enter values and test whether they satisfy a specific
condition.

**Finding:** A function can be reused with different inputs. Separating
input collection from the actual calculation makes the code easier to
test and maintain.

---

## 6. Recursion and Mathematical Problems

### Experiment 13: Recursive Functions

Explored how a function can call itself to solve a smaller version of
the same problem.

Studied recursive examples such as factorial and Fibonacci.

**Finding:** A recursive function needs: - A base case to stop
recursion. - A recursive case that reduces the problem. - A clear
relationship between the current problem and the smaller problem.

The concept of the _leap of faith_ helped me understand recursion:
assuming that the recursive call correctly solves the smaller problem,
then focusing on how to use its result.

### Experiment 14: Koch Curve

Implemented a recursive drawing function:

```python
def koch(x):
    if x < 5:
        forward(x)
    else:
        koch(x / 3)
        left(60)
        koch(x / 3)
        right(120)
        koch(x / 3)
        left(60)
        koch(x / 3)
```

**Finding:** The Koch curve demonstrates how recursion can create
complex geometric patterns from simple repeated instructions.

Each recursive call reduces the length to one-third of the previous
length. The base case eventually draws a straight line instead of making
another recursive call.

### Experiment 15: Sierpinski Triangle

Implemented a recursive drawing function that divides a triangle into
three smaller triangles.

```python
def triangle(length):
    for _ in range(3):
        forward(length)
        left(120)

def sierpinski(length, depth):
    if depth == 0:
        triangle(length)
    else:
        sierpinski(length / 2, depth - 1)
        forward(length / 2)
        sierpinski(length / 2, depth - 1)
        back(length / 2)
        left(60)
        forward(length / 2)
        right(60)
        sierpinski(length / 2, depth - 1)
        left(60)
        back(length / 2)
        right(60)
```

**Finding:** The Sierpinski triangle demonstrates how recursive calls
can generate fractal patterns. Each level creates three smaller
triangles, and the depth controls how many times the process repeats.

This experiment also highlighted the importance of understanding the
turtle's current position and direction when combining recursive drawing
operations.

---

## 7. Time Calculations and Mathematical Functions

### Experiment 16: Unix Timestamp Conversion

Used Python's `time` module to obtain the current Unix timestamp.

```python
from time import time

now = time()

days = int(now // 86400)
remaining_seconds = now % 86400

hours = int(remaining_seconds // 3600)
remaining_seconds %= 3600

minutes = int(remaining_seconds // 60)
seconds = remaining_seconds % 60
```

**Finding:** Unix time represents elapsed seconds since January 1, 1970
(UTC).

Using floor division and modulus makes it possible to break a large
number of seconds into days, hours, minutes, and remaining seconds.

### Experiment 17: Hypotenuse Calculation

Practiced incremental development by building a function that calculates
the hypotenuse of a right triangle.

```python
import math

def hypot(a, b):
    a_squared = a ** 2
    b_squared = b ** 2
    sum_squared = a_squared + b_squared
    result = math.sqrt(sum_squared)
    return result
```

**Test:**

```python
print(hypot(3, 4))
```

**Output:**

```text
5.0
```

**Finding:** The exercise demonstrated how a mathematical formula can be
translated into smaller programming steps. It also reinforced the
difference between `return` and `print()`.

The implementation uses `math.sqrt()` rather than the ready-made
`math.hypot()` function, as required by the exercise.

---

## 8. Debugging and Testing Findings

Throughout the exercises, several common programming mistakes were
identified and corrected.

---

Issue Cause Finding / Solution

---

Incorrect arithmetic Using strings instead Convert input using
results of numbers `int()` or `float()`.

Function returns `None` Missing `return` Explicitly return the
statement calculated value.

Unexpected variable Confusing local and Understand where each
access global scope variable is defined.

Incorrect recursive Missing or incorrect Ensure recursion
execution base case eventually reaches a
stopping condition.

Unexpected turtle Drawing commands were Initialize the drawing
output executed without environment using
initializing the turtle `make_turtle()`.

Incorrect drawing Not tracking turtle Follow each movement
position movement and direction and rotation step by
step.

Incorrect Boolean Using unsuitable Test conditions with
result conditions or different inputs,
comparison operators including boundary
cases.

---

---

## 9. Overall Technical Findings

The practical exercises across Chapters 1--6 helped establish the
following technical understanding:

1.  **Program Execution:** Understanding how Python evaluates
    expressions, executes statements, and manages function calls.
2.  **Data Handling:** Working with variables, data types, conversions,
    and user input.
3.  **Function Design:** Creating reusable functions with parameters and
    meaningful return values.
4.  **Problem Decomposition:** Breaking larger problems into smaller,
    manageable functions.
5.  **Boolean Logic:** Using conditions and logical operators to make
    decisions.
6.  **Recursion:** Solving problems through smaller versions of the same
    problem and identifying appropriate base cases.
7.  **Debugging:** Identifying syntax, runtime, and logical errors
    through testing and observation.
8.  **Incremental Development:** Building solutions gradually, testing
    each change, and improving the implementation step by step.

## Conclusion

The main outcome of these experiments was learning to approach
programming problems systematically rather than immediately trying to
write the complete solution.

I practiced translating mathematical and logical problems into Python
code, testing different inputs, observing program behavior, and
improving code readability and correctness.

These exercises provided a foundation for moving toward more structured
software development, problem-solving, and independent technical
learning.
