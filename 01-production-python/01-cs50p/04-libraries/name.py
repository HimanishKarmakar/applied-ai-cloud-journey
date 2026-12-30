import sys

def print_multipleargs():
    if len(sys.argv) < 2:
        sys.exit("Too few arguments.")
    for arg in sys.argv[1:]: # slicing sys.argv so that it doesn't print program name
        print("Hello, my name is", arg) # [1:] means from element 1 to the end of the list.

def print_name():
    if len(sys.argv) < 2:
        sys.exit("Too few arguments.")
    elif len(sys.argv) > 2:
        sys.exit("Too many arguments.")
    
    print("Hello, my name is", sys.argv[1]) 

def print_pname():
    print(sys.argv[0]) # sys.argv[0] stores the name of the file

# print_pname()
# print_name()
print_multipleargs()