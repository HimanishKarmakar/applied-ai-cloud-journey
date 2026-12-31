def withFileClose():
    name = input("Enter Name: ")
    # file = open("names.txt", "w") # opens/creates a file, w for write/overwrite.
    file = open("names.txt", "a") # a for append.
    file.write(f"{name}\n") # writes into a file.
    file.close() # closes and saves a file.

def withFile():
    name = input("Enter Name: ")
    with open("names.txt", "a") as file: # automatically closes the file without needing to use close().
        file.write(f"{name}\n")

def readFile():
    with open("names.txt", "r") as file: # r for reading a file.
        lines = file.readlines() # read every line.
    for line in lines:
        print(f"Hello, {line.rstrip()}") # strip new lines (\n).

def elegantRead():
    with open("names.txt", "r") as file:
        for line in file:
            print(f"Hello, {line.rstrip()}")

# withFileClose()
# withFile()
# readFile()
elegantRead()