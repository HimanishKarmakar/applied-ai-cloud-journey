# CS50P: File I/O

## 1. Concepts Covered

- Opening, reading, writing, and appending to text files
- Closing files explicitly and using `with` to close files automatically
- Reading files line by line and removing trailing newline characters with `rstrip()`
- Sorting file contents and collections with `sorted()`
- Reading and writing CSV files with Python's `csv` module
- Using `csv.reader`, `csv.DictReader`, and `csv.DictWriter`
- Reading command-line arguments with `sys.argv`
- Opening image files and creating an animated GIF with Pillow's `Image` module
- Installing Pillow with `pip install pillow` and importing it with `from PIL import Image`

## 2. Key Takeaways

- A file opened with `open()` should be closed when finished. A `with` statement handles this automatically, including when an error occurs.
- Use `"r"` to read, `"w"` to write or overwrite, and `"a"` to append. Reading is the default mode.
- Iterating over a file reads it line by line; `rstrip()` can remove the newline at the end of each line.
- CSV files should generally be processed with the `csv` module rather than manually splitting lines, since CSV fields can contain commas and other formatting details.
- `csv.DictReader` and `csv.DictWriter` work with rows as dictionaries, using column names as keys.
- `sys.argv` provides command-line arguments as strings; the script name is at index `0`.
- Pillow is the package name installed with pip, while its image module is imported from `PIL`.
- `Image.open()` loads images and `Image.save()` can save multiple frames as an animated GIF.

## 3. Practice Programs

- `names.py` - Appending names to a text file and reading them back.
- `sorted_names.py` - Sorting names read from a text file.
- `studentEntry.py` - Appending a student record with `csv.DictWriter`.
- `students.py` - Reading student records manually and with `csv.reader` or `csv.DictReader`, then sorting them.
- `ballMovement.py` - Reading image paths from command-line arguments and combining images into an animated GIF.

## 4. Resources

- **CS50P - Lecture 6: File I/O**  
  https://cs50.harvard.edu/python/weeks/6/
- **Python standard-library documentation**
  - [`csv`](https://docs.python.org/3/library/csv.html)
  - [`sys`](https://docs.python.org/3/library/sys.html)
  - [Built-in functions, including `open()` and `sorted()`](https://docs.python.org/3/library/functions.html)
- **Pillow**
  - [Pillow documentation](https://pillow.readthedocs.io/en/stable/)
  - [`PIL.Image` reference](https://pillow.readthedocs.io/en/stable/reference/Image.html)
  - [Pillow on PyPI](https://pypi.org/project/pillow/)
- **Python packaging**
  - [`pip` documentation](https://pip.pypa.io/en/stable/)