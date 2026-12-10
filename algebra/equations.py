"""Symbolic algebra and equation solving using SymPy."""
import sympy as sp
class Algebra:
    def __init__(self): self.x, self.y, self.z = sp.symbols("x y z")
    def parse(self, expression): return sp.sympify(expression, locals={"x": self.x, "y": self.y, "z": self.z})
    def simplify(self, expression): return sp.simplify(self.parse(expression))
    def factor(self, expression): return sp.factor(self.parse(expression))
    def expand(self, expression): return sp.expand(self.parse(expression))
    def solve(self, expression, variable="x"): return sp.solve(self.parse(expression), sp.Symbol(variable))
    def solve_system(self, equations, variables=("x", "y")):
        symbols = sp.symbols(" ".join(variables))
        return sp.solve([self.parse(e) for e in equations], symbols, dict=True)
    def polynomial_roots(self, expression, variable="x"):
        return sp.solve(self.parse(expression), sp.Symbol(variable))
    def quadratic(self, a, b, c):
        d = b*b - 4*a*c
        return ((-b + sp.sqrt(d))/(2*a), (-b - sp.sqrt(d))/(2*a))
