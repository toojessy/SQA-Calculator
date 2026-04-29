import pytest
from calculator import Calculator
@pytest.fixture
def calc():
        return Calculator()
class TestDivide:
    def test_even_division(self, calc):
        assert calc.divide(10, 2) == pytest.approx(5.0)

    # TC 1
    def test_add_function_floats(self, calc): 
        assert calc.add(1, 1) == pytest.approx(2.0)

    # TC 2
    def test_subtract_function(self, calc): 
        assert calc.subtract(2, 1) == pytest.approx(1.0)

    # TC 3
    def test_multiply_function(self, calc): 
        assert calc.multiply(2, 2) == pytest.approx(4.0)
    
    # TC 4
    def test_division_function(self, calc): 
        assert calc.divide(11, 1) == pytest.approx(11.0)

    # TC 5
    def test_power_function(self, calc): 
        assert calc.power(2, 3) == pytest.approx(8.0)

    # TC 6
    def test_square_root_function(self, calc): 
        assert calc.square_root(25) == pytest.approx(5.0)

    # TC 7
    def test_modulus_function(self, calc): 
        assert calc.modulus(0, 4) == pytest.approx(0.0)

    # TC 8
    def test_floor_divisor_function(self, calc): 
        assert calc.floor_divide(10, 3) == pytest.approx(3.0)

    # TC 8
    def test_zero_divisor_raises_modulus(self, calc): 
        with pytest.raises(ZeroDivisionError):
            calc.modulus(4, 0)

    # TC 9
    def test_zero_divisor_raises_division(self, calc): 
        with pytest.raises(ZeroDivisionError):
            calc.divide(5, 0)

    # TC 10
    def test_zero_divisor_raises_floor_division(self, calc): 
        with pytest.raises(ZeroDivisionError):
            calc.floor_divide(5, 0)

    # TC 11
    def test_value_error_square_root(self, calc): 
        with pytest.raises(ValueError):
            calc.square_root(-1)

    # TC 12
    def test_overflow_error_integration(self, calc):
        with pytest.raises(OverflowError):
            calc.add(1, 1e250**2)

    # TC 13
    def test_chain_operations(self, calc):
        result = calc.add(2, 3) 
        result = calc.multiply(result, 4)  
        result = calc.subtract(result, 10)  
        result = calc.divide(result, 2)  
        assert result == pytest.approx(5.0)