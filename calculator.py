import math
class Calculator:
"""Performs arithmetic operations. Raises typed exceptions for invalid
inputs."""
SQA Final Project — Part 4 — Code Implementation | Page 3 of 3
def add(self, a: float, b: float) -> float: ...
def subtract(self, a: float, b: float) -> float: ...
def multiply(self, a: float, b: float) -> float: ...
def divide(self, a: float, b: float) -> float: ... #
ZeroDivisionError if b == 0
def power(self, base: float, exp: float) -> float: ...
def square_root(self, a: float) -> float: ... # ValueError
if a < 0
def modulus(self, a: float, b: float) -> float: ... #
ZeroDivisionError if b == 0
def floor_divide(self, a: float, b: float) -> float: ... #
ZeroDivisionError if b == 0
