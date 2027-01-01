# CS50P: Regular Expressions

## 1. Concepts Covered

- Importing Python's `re` module to work with regular expressions
- Searching text with `re.search()` and replacing text with `re.sub()`
- Matching the start and end of a string with `^` and `$`
- Using character classes, repetition operators, and escaped characters
- Grouping matches and reading captured groups with `.group()`
- Using non-capturing groups with `(?:...)`
- Using flags such as `re.IGNORECASE`
- Formatting names and extracting information from URLs
- Validating input with increasingly specific patterns

## 2. Key Takeaways

- Regular expressions describe text patterns. In Python, raw strings such as `r"\."` make patterns with backslashes easier to read.
- `re.search()` looks for a match anywhere in the string unless the pattern uses anchors such as `^` and `$`.
- `^` matches the beginning of the string and `$` matches its end. Use both when the entire input must match the pattern.
- A dot (`.`) matches any character; escape it as `\.` to match a literal period.
- `+` means one or more repetitions, `*` means zero or more, and `?` makes the preceding item optional.
- Character classes such as `[a-zA-Z0-9_]` match one character from the listed ranges or characters. A negated class such as `[^@]` matches a character other than `@`.
- Parentheses capture matched text. Groups are numbered from left to right and can be read with `.group(1)`, `.group(2)`, or `.groups()`. Use `(?:...)` when grouping is needed without capturing.
- `re.sub(pattern, replacement, text)` replaces matching text; it does not by itself verify that the whole input has the expected format.
- A pattern that accepts an email-like string is not necessarily a complete email validator. Be clear about which formats the pattern is intended to accept.
- In `twitter.py`, the username in `regex_extractv2()` is capture group 2; the function currently prints group 1, which is the optional URL scheme when present.

## 3. Practice Programs

- `format.py` - Converting a name written as `Last, First` into `First Last` with a regular expression.
- `validate.py` - Trying progressively more specific patterns to check email-like input.
- `twitter.py` - Removing a Twitter URL prefix with `re.sub()` and matching a username with `re.search()`.

## 4. Resources

- **CS50P - Lecture 7: Regular Expressions**  
  https://cs50.harvard.edu/python/weeks/7/
- **Python regular-expression documentation**
  - [`re` — Regular expression operations](https://docs.python.org/3/library/re.html)
- **Python string and regular-expression HOWTO**
  - [Regular Expression HOWTO](https://docs.python.org/3/howto/regex.html)
