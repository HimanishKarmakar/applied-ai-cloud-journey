# CS50P: Loops

## 1. Concepts Covered

- Repeating actions with `while` loops
- Iterating with `for` loops
- Using `range()` to generate sequences
- Using `_` when a loop variable is not needed
- Continuing until a valid input is provided
- Breaking out of a loop with `break`
- Printing repeated text without an explicit loop
- Iterating over lists and dictionaries
- Using `len()` with list indexes
- Iterating over lists of dictionaries
- Accessing dictionary keys and values
- Using nested loops
- Combining loops with `match/case`

## 2. Key Takeaways

- `while` loops repeat while a condition remains true and need careful updates to avoid infinite loops.
- `for` loops are useful for iterating over known sequences such as lists or `range()` results.
- `_` is a conventional name for a loop variable that is intentionally unused.
- Input validation can use a `while True` loop with `break` once valid input is received.
- Iterating over a list gives its elements directly.
- Iterating over a dictionary gives its keys; use `dictionary[key]` to access each value.
- Lists of dictionaries are useful for representing records with related fields.
- Nested loops can represent rows and columns or repeated combinations of values.

## 3. Practice Programs

- `cat.py` - Practicing `while`, `for`, `range()`, input validation, and string repetition.
- `hogwarts.py` - Iterating over a list by index and by element.
- `housedict.py` - Iterating over dictionary keys and looking up associated values.
- `patronus.py` - Iterating over records stored as dictionaries inside a list.
- `pattern.py` - Using nested loops to print a grid and using helper functions to print a square.

## 4. Resource

- **CS50P - Lecture 2: Loops**
- https://cs50.harvard.edu/python/weeks/2/
