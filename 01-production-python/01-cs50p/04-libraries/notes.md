# CS50P: Libraries

## 1. Concepts Covered

- Importing Python standard-library modules such as `random`, `statistics`, `sys`, and `json`
- Importing a specific function from a module
- Installing and using third-party packages with `pip`
- Finding and sharing Python packages through PyPI
- Using `random.choice()`, `random.randint()`, and `random.shuffle()`
- Calculating a mean with `statistics.mean()`
- Reading command-line arguments with `sys.argv`
- Exiting a program with `sys.exit()`
- Making HTTP requests and reading JSON responses with `requests`
- Importing functions from another file in the project
- Using `if __name__ == "__main__"` to control when a module's main code runs
- Exploring `cowsay` output from a third-party package

## 2. Key Takeaways

- A library or module provides code that can be reused by importing it.
- Python's standard library is included with Python; third-party packages are installed separately.
- `pip` is the package installer commonly used to install packages from the Python Package Index (PyPI).
- PyPI is a repository for Python packages; check a package's documentation and compatibility before installing it.
- `sys.argv` contains command-line arguments, with the script name at index `0`.
- `requests.get()` can retrieve data from a web API, and `response.json()` parses a JSON response.
- Importing functions from your own Python files lets you reuse code across a project.
- The `if __name__ == "__main__"` guard prevents a module's main routine from running when it is imported.
- I used `pip` to install third-party packages including `cowsay` and `requests`.

## 3. Practice Programs

- `generate.py` - Choosing random values, generating a random integer, and shuffling cards.
- `average.py` - Calculating the mean of a list with the `statistics` module.
- `name.py` - Reading and validating command-line arguments with `sys.argv`.
- `sayings.py` - Defining reusable greeting functions and guarding the main routine.
- `say.py` - Importing local functions and using `cowsay` to display messages.
- `itunes.py` - Sending a request to the iTunes Search API and printing track names from its JSON response.

## 4. Resources

- **CS50P - Lecture 4: Libraries**  
  https://cs50.harvard.edu/python/weeks/4/
- **Python Standard Library documentation**
  - [`random`](https://docs.python.org/3/library/random.html)
  - [`statistics`](https://docs.python.org/3/library/statistics.html)
  - [`sys`](https://docs.python.org/3/library/sys.html)
  - [`json`](https://docs.python.org/3/library/json.html)
- **Third-party packages**
  - [`requests` documentation](https://requests.readthedocs.io/en/latest/)
  - [`requests` on PyPI](https://pypi.org/project/requests/)
  - [`cowsay` on PyPI](https://pypi.org/project/cowsay/)
- **Python packaging**
  - [`pip` documentation](https://pip.pypa.io/en/stable/)
  - [Python Package Index (PyPI)](https://pypi.org/)
