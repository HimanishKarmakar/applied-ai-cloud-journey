def main():
    # print_square(3)
    for i in range(5):
        for j in range(5):
            print("*", end=" ")
        print()

def print_square(size):
    for i in range(size):
        print_row(size)

def print_row(width):
    print("#" * width)

main()