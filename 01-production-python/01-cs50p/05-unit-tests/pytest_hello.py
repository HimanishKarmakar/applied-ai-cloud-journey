# this file was used to test a string input using pytest.

from faulty_hello import hello

def test_default():
    assert hello() == "Hello, World"

def test_argument():
    for name in ["Hermoine", "Harry", "Ron"]:
        assert hello(name) == f"Hello, {name}"