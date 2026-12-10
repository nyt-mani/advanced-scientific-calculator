"""High-level calculation engine."""
import math
import cmath
from .parser import SafeExpressionParser

class CalculationEngine:
    def __init__(self, angle_mode="DEG", precision=12):
        self.angle_mode, self.precision = angle_mode, precision
        self.ans = 0
        self.memory = 0

    def calculate(self, expression):
        parser = SafeExpressionParser(self.angle_mode)
        result = parser.evaluate(expression, {"Ans": self.ans})
        if isinstance(result, float) and not math.isfinite(result):
            raise ValueError("Result is not finite.")
        self.ans = result
        return result

    def format_result(self, result):
        if isinstance(result, complex):
            return f"{result.real:.{self.precision}g}{result.imag:+.{self.precision}g}j"
        if isinstance(result, float):
            return f"{result:.{self.precision}g}"
        return str(result)

    def memory_clear(self): self.memory = 0
    def memory_recall(self): return self.memory
    def memory_add(self, value): self.memory += value
    def memory_subtract(self, value): self.memory -= value
