# CS50P: Conditionals

## 1. Concepts Covered

- Making decisions with `if`, `elif`, and `else`
- Using comparison operators such as `<`, `>`, `<=`, `>=`, `==`, and `!=`
- Checking compound score ranges
- Calling and testing functions inside conditions
- Determining whether a number is even or odd with the modulo operator
- Using `match` and `case` for pattern-based branching
- Using a default `_` case
- Handling multiple valid patterns in a single `case`

## 2. Key Takeaways

- Conditional statements run only when their test expression evaluates to `True`.
- `elif` checks additional conditions after an earlier condition is false.
- An `else` branch runs when none of the previous branches match.
- Range checks can use chained comparisons, such as `90 <= score <= 100`.
- `%` divides and returns the remainder; a remainder of `0` means the number is even.
- `match/case` is useful when a value can belong to several named categories.
- Putting repeated decision logic inside a function keeps it reusable and easier to test.

## 3. Practice Programs

- `compare.py` - Comparing two integers and reporting whether one is smaller, larger, or equal.
- `grade.py` - Converting a numeric score into a letter grade.
- `parity.py` - Reading an integer and checking whether it is even or odd through a function.
- `house.py` - Matching character names to Hogwarts houses with `match/case`.

## 4. Resource

- **CS50P - Lecture 1: Conditionals**
- https://cs50.harvard.edu/python/weeks/1/
