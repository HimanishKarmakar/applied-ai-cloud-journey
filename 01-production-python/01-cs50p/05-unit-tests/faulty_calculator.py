def main():
    n = input(("Enter a number: ")) # Does not raise a TypeError because main() is never tested.
    print(f"{n} square is {square(n)}.")

def square(x):
    return x + x # An logical error should be raised here.
    # return x * x

if __name__ == "__main__":
    main()