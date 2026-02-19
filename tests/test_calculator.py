from app.calculator import add, subtract, is_even

def test_add():
    assert add(2,3) == 5
    assert add(-1,1) == 0

def test_subtract():
    assert subtract(5,2) == 3
    assert subtract(1, 5) == -4

def test_is_even():
    assert is_even(4) == True
    assert is_even(5) == False
