# This file was used to test pytest (pip install pytest)

import pytest
from faulty_calculator import square

# Multiple functions for multiple tests so that all edge cases are tested instead of stopping after failing one.
def test_positive(): 
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0

def test_str(): # Even with a faulty main() all test cases pass if square() logic is correct.
    with pytest.raises(TypeError):
        square("cat")