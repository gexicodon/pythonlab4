import pytest

from algorithms.greatest_common_divisor import gcd_iterative, gcd_recursive


def test_gcd_recursive():
    assert gcd_recursive(48, 18) == 6
    assert gcd_recursive(18, 48) == 6
    assert gcd_recursive(17,13) == 1
    assert gcd_recursive(15, 28) == 1
    assert gcd_recursive(7, 7) == 7
    assert gcd_recursive(100, 10) == 10

def test_gcd_iterative():
    assert gcd_iterative(48, 18) == 6
    assert gcd_iterative(18, 48) == 6
    assert gcd_iterative(17,13) == 1
    assert gcd_iterative(15, 28) == 1
    assert gcd_iterative(7, 7) == 7
    assert gcd_iterative(100, 10) == 10

def test_gcd_recursive_invalid_input():
    with pytest.raises(TypeError):
        gcd_recursive(True, 5)
        gcd_recursive("burmalda", [5, 4,3,2,1])
        
