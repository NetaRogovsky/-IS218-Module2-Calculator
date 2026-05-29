from app.operations import addition, subtraction, multiplication, division
from app.calculator import calculator
import pytest

def test_addition():
    assert addition(2, 3) == 5

def test_subtraction():
    assert subtraction(5, 2) == 3

def test_multiplication():
    assert multiplication(4, 5) == 20

def test_division():
    assert division(10, 2) == 5

def test_division_by_zero():
    with pytest.raises(ValueError):
        division(5, 0)

def test_addition_negative():
    assert addition(-1, -1) == -2

def test_division_result():
    assert division(9, 3) == 3