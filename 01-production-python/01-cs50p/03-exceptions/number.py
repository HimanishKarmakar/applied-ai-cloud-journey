def main():
    x = get_int("Enter x: ")
    print(f"x is {x}")

def get_int(prompt):
    while True:
            try:
                return int(input(prompt)) # user can ask to input any prompt, makes it more resuable.
            except ValueError:
                pass # instead of prompting everytime x is not an integer, we can pass on without saying anything about it.
                # print("x is not an integer")

def normal_try():
    try:
        x = int(input("Enter x: ")) # without an else, inside the int function would arise a NameError if we simply do line 7.
        # print(f"x is {x}")
    except ValueError:
        print("x is not an integer")
    else:
        print(f"x is {x}")

def inputValidation_try():
    while True:
        try:
            x = int(input("Enter x: "))
        except ValueError:
            print("x is not an integer")
        else:
            break
    print(f"x is {x}")

#normal_try()
#inputValidation_try()
main()