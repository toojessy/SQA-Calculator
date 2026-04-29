import math
class Calculator:
    """Performs arithmetic operations. Raises typed exceptions for invalid inputs."""

    min_value = -1e308
    max_value = 1e308

    def overflow_check(self, value: float) -> None:
        if value < self.min_value or value > self.max_value:
            raise OverflowError("Value exceeds limits of calculator.")
    
    def add(self, a: float, b: float) -> float:
        result = a + b
        self.overflow_check(result)
        return result
    def subtract(self, a: float, b: float) -> float:
        result = a - b
        self.overflow_check(result)
        return result
    def multiply(self, a: float, b: float) -> float:
        result = a * b
        self.overflow_check(result)
        return result
    def divide(self, a: float, b: float) -> float: 
        if b == 0:
            raise ZeroDivisionError("Can't divide by zero.")
        result = a / b
        self.overflow_check(result)
        return result
    def power(self, base: float, exp: float) -> float: 
        result = math.pow(base, exp)
        self.overflow_check(result)
        return result
    def square_root(self, a: float) -> float: 
        if a < 0:
            raise ValueError("Can't square root a negative number.")
        result = math.sqrt(a)
        self.overflow_check(result)
        return result
    def modulus(self, a: float, b: float) -> float: 
        if b == 0:
            raise ZeroDivisionError("Can't calculate modulus with zero.")
        result = a % b
        self.overflow_check(result)
        return result
    def floor_divide(self, a: float, b: float) -> float: 
        if b == 0:
            raise ZeroDivisionError("Can't floor divide by zero.")
        result = a // b
        self.overflow_check(result)
        return result
