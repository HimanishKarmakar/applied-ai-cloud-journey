import re

def regex_namev1():
    name = input("Enter name: ").strip()
    if matches := re.search(r"^(.+), *(.+)$", name): # ", ?" optional space or not after comma, ", *" optional number of spaces after comma.
        name = matches.group(2) + " " + matches.group(1) # := walrus operator
    print(f"Hello, {name}")

def naive_check():
    name = input("Enter name: ").strip()
    if "," in name:
        last, first = name.split(", ")
        name = f"{first} {last}"
    print(f"Hello, {name}")

# naive_check()
regex_namev1()