def main():
    hello()  # Call the function without an argument, should print "Hello, world!"
    name = input("Enter your name: ")
    hello(name)

def hello(to="world"):
    print(f"Hello, {to}!")


main()