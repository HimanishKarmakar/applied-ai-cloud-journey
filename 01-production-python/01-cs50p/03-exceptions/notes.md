# CS50P: Exceptions

## 1. Concepts Covered

- Using `try` to execute code that might raise an exception
- Using `except` to handle an expected exception
- Handling `ValueError` when converting user input with `int()`
- Using `else` to run code only when the `try` block succeeds
- Using `break` to exit a loop after valid input is received
- Validating input repeatedly with a `while` loop
- Creating reusable input functions
- Passing prompts into a function
- Catching an exception without displaying an error message

## 2. Key Takeaways

- Exceptions occur when Python encounters an error while running code.
- `try/except` prevents an expected exception from crashing the program.
- `ValueError` occurs when `int()` receives text that cannot be converted into an integer.
- `else` should contain code that depends on the `try` block completing successfully.
- A reusable `get_int()` function can keep prompting until the user enters a valid integer.
- `pass` silently ignores an exception, while an error message can provide clearer feedback.
- Combining input validation with a loop ensures the program receives a usable value before continuing.

## 3. Practice Programs

- `number.py` - Handling invalid integer input with `try`, `except`, and `else`.
- `number.py` - Repeatedly prompting for an integer until valid input is entered.
- `number.py` - Implementing a reusable `get_int(prompt)` function that silently retries invalid input.
- `number.py` - Demonstrating the difference between printing input errors and silently passing on exceptions.

## 4. Resource

- **CS50P - Lecture 3: Exceptions**
- https://cs50.harvard.edu/python/weeks/3/
