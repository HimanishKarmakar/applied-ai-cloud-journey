def main():
    name = input("Enter your name: ")
    print(hello(name)) # more testable output.

def hello(to="World"):
    return f"Hello, {to}" # returning a value is much more testable than just printing.

if __name__ == "__main__":
    main() 