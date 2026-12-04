import pytest
from calc import add,subtract,multiply,divide

def test_add_positive_numbers():
    assert add(2, 3) == 5
    
def test_subtract_positive_numbers():
    assert subtract(5, 3) == 2
    
def test_multiply_positive_numbers():
    assert multiply(2, 3) == 6
    
def test_divide_positive_numbers():
    assert divide(6, 3) == 2
    print(f"Division result: {divide(6, 3)}")


@pytest.mark.parametrize("a, b, expected", [
    pytest.param(2, 3, 5, id="positive_numbers"),
    pytest.param(-5, 3, -2, id="negative_numbers"),
    pytest.param(10, 5, 15, id="positive_numbers"),
])
def test_add_positive_numbers_parametrized(a, b, expected):
    assert add(a, b) == expected
    print(f"Addition result: {add(a, b)}")