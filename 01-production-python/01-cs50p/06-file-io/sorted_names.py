def workableSort():
    names = []
    with open("names.txt") as file: # no need to specify "r" when we're reading a file.
        for line in file:
            names.append(line.rstrip())

    for name in sorted(names):
        print(f"Hello, {name}")

def simplerSort():
    with open("names.txt") as file:
        for line in sorted(file, reverse=True): # reverse parameter showcase in sorted function.
            print(f"Hello, {line.rstrip()}")

workableSort()
#simplerSort()