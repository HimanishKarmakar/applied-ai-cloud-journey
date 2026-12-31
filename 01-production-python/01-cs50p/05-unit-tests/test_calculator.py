# This file was used to test assert and catch AssertionError with try and except.

from faulty_calculator import square

def main():
    test_square()

def test_square(): # proper naming convention for test functions.
    try:
        assert square(2) == 4
    except AssertionError:
        print("2 squared was not 4.")
    try:
        assert square(3) == 9
    except AssertionError:
        print("3 squared was not 9.")
    try:
        assert square(-2) == 4
    except AssertionError:
        print("-2 squared was not 4.")
    try:
        assert square(-3) == 9
    except AssertionError:
        print("-3 squared was not 9.")
    try:
        assert square(0) == 0
    except AssertionError:
        print("0 squared was not 0.")


if __name__ == "__main__":
    main()