# CS50P: Unit Tests

## 1. Concepts Covered

- Testing functions with `assert` statements
- Catching `AssertionError` in manually written tests
- Installing and using `pytest`
- Writing test functions and using pytest's test discovery conventions
- Testing positive, negative, zero, default, and custom-argument cases
- Checking that code raises an expected exception with `pytest.raises()`
- Importing functions from another module so they can be tested independently
- Creating a directory with `mkdir` and adding `__init__.py` to make it a regular Python package

## 2. Key Takeaways

- Tests should check a function's behavior with representative inputs, including edge cases.
- `pytest` discovers test files named `test_*.py` or `*_test.py` by default, and test functions whose names start with `test_`.
- Passing a directory to pytest limits discovery to that directory and its subdirectories; it does not include test files in the parent directory.
- `pytest.raises(TypeError)` passes when the code inside its block raises `TypeError`; it fails if no such exception is raised.
- Importing a module does not run its `main()` function when that function is protected by `if __name__ == "__main__"`. Tests that call the tested function directly do not exercise interactive input in `main()`.
- `input()` returns a string. Tests that pass integers directly to a function do not verify how the program handles raw user input.
- `mkdir test` creates the directory. Adding `test/__init__.py` marks it as a regular Python package; the file itself does not create the directory.
- Pytest was installed with `pip install pytest`.

## 3. Practice Programs

- `faulty_calculator.py` - A calculator function used to explore incorrect behavior and testing.
- `faulty_hello.py` - A greeting function that can be tested independently of interactive input.
- `test_calculator.py` - Manually checking calculator results with `assert` and handling `AssertionError`.
- `pytest_calculator.py` - Testing calculator results and expected exceptions with pytest.
- `pytest_hello.py` - Testing default and custom greeting arguments with pytest.
- `test/test_hello.py` - Testing greeting behavior from a test package.

## 4. Resources

- **CS50P - Lecture 5: Unit Tests**  
  https://cs50.harvard.edu/python/weeks/5/
- **Testing documentation**
  - [`pytest` documentation](https://docs.pytest.org/en/stable/)
  - [`unittest` standard-library documentation](https://docs.python.org/3/library/unittest.html)
- **Python modules and packages**
  - [Python tutorial: modules and packages](https://docs.python.org/3/tutorial/modules.html#packages)
- **Python packaging**
  - [`pip` documentation](https://pip.pypa.io/en/stable/)
  - [`mkdir` command documentation](https://www.gnu.org/software/coreutils/manual/html_node/mkdir-invocation.html)