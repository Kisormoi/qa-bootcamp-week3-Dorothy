from main import get_weather, is_prime
from main import add, divide
import pytest

@pytest.mark.parametrize("num, expected", [
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (17, True),
    (18, False),
    (19, True),
    (25, False),
    
])

def test_is_prime(num, expected):
    assert is_prime(num) == expected

def test_get_weather():
    assert get_weather(21) == "Its a hot day"
    
def test_add():
    assert add(2, 3) == 5
    assert add(-3, 3) == 0
    assert add(0, 0) == 0

def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
  


