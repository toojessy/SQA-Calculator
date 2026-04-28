import pytest
from calculator import Calculator
@pytest.fixture
def calc():
        return Calculator()
class TestDivide:
    def test_even_division(self, calc):
        assert calc.divide(10, 2) == pytest.approx(5.0)
    def test_zero_divisor_raises(self, calc):
        with pytest.raises(ZeroDivisionError):
            calc.divide(5, 0)