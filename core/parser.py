"""Safe AST-based mathematical expression parser; never uses eval()."""
import ast
import math
import cmath
from .validator import validate_expression

class SafeExpressionParser:
    def __init__(self, angle_mode="DEG"):
        self.angle_mode = angle_mode.upper()
        self.functions = {
            "sin": self._trig(math.sin), "cos": self._trig(math.cos),
            "tan": self._trig(math.tan),
            "asin": self._inverse_trig(math.asin), "acos": self._inverse_trig(math.acos),
            "atan": self._inverse_trig(math.atan),
            "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
            "sqrt": lambda x: cmath.sqrt(x) if isinstance(x, complex) or x < 0 else math.sqrt(x), "cbrt": lambda x: math.copysign(abs(x) ** (1/3), x),
            "log": math.log10, "ln": math.log, "log2": math.log2,
            "exp": math.exp, "abs": abs, "factorial": self._factorial,
            "floor": math.floor, "ceil": math.ceil, "degrees": math.degrees,
            "radians": math.radians, "gcd": math.gcd, "lcm": math.lcm,
        }
        self.constants = {"pi": math.pi, "e": math.e, "tau": math.tau}

    def _trig(self, fn):
        return lambda x: fn(math.radians(x) if self.angle_mode == "DEG" else x)

    def _inverse_trig(self, fn):
        return lambda x: math.degrees(fn(x)) if self.angle_mode == "DEG" else fn(x)

    @staticmethod
    def _factorial(value):
        if int(value) != value or value < 0:
            raise ValueError("Factorial requires a non-negative integer.")
        return math.factorial(int(value))

    def evaluate(self, expression: str, variables=None):
        tree = validate_expression(expression)
        names = {**self.constants, **(variables or {})}
        return self._visit(tree.body, names)

    def _visit(self, node, names):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in names:
                return names[node.id]
            if node.id == "i":
                return 1j
            raise ValueError(f"Unknown name: {node.id}")
        if isinstance(node, ast.UnaryOp):
            value = self._visit(node.operand, names)
            return -value if isinstance(node.op, ast.USub) else +value
        if isinstance(node, ast.BinOp):
            left, right = self._visit(node.left, names), self._visit(node.right, names)
            operations = {
                ast.Add: lambda: left + right, ast.Sub: lambda: left - right,
                ast.Mult: lambda: left * right, ast.Div: lambda: left / right,
                ast.FloorDiv: lambda: left // right, ast.Mod: lambda: left % right,
                ast.Pow: lambda: left ** right,
            }
            if isinstance(node.op, ast.Pow) and abs(right) > 10000:
                raise ValueError("Exponent is too large.")
            return operations[type(node.op)]()
        if isinstance(node, ast.Call):
            name = node.func.id
            if name not in self.functions:
                raise ValueError(f"Function not allowed: {name}")
            if node.keywords:
                raise ValueError("Keyword arguments are not supported.")
            args = [self._visit(arg, names) for arg in node.args]
            return self.functions[name](*args)
        raise ValueError("Unsupported expression.")
