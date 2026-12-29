def whilecat_loop():
    i = 0
    while i < 3:
        print("meow")
        i += 1

def forcat_loop():
    for i in [0, 1, 2]:
        print("meow")

    for _ in range(3):
        print("_meow")

def pythonic_catloop():
    print("meow\n" * 3, end="")

def combined_catloop():

    # Input Validation using While loop
    while True:
        n = int(input("Enter limit: "))
        if n >= 0:
            break

    for _ in range(n):
        print("meow")

def main():
    ch = int(input('Enter Choice: (1/2/3/4): '))
    match(ch):
        case 1:
            whilecat_loop()
        case 2:
            forcat_loop()
        case 3:
            pythonic_catloop()
        case 4:
            combined_catloop()
        case _:
            print("Unrecognized")

main()