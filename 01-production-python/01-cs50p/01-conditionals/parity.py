def main():
    n = int(input("Enter a number: "))
    if is_even(n):
        print(f"{n} is even.")
    else:
        print(f"{n} is odd.")

def is_even(x):
    return x % 2 == 0

main()