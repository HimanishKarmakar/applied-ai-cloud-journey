def main():
    hello("world")
    goodbye("world")

def hello(name):
    print("Hello,", name)

def goodbye(name):
    print("Goodbye,", name)


if __name__ == "__main__": # without this main() would be called everytime this file is called in another program.
    main()