"""Differentiation, integration, limits and series."""
import sympy as sp
def derivative(expression, variable="x", order=1):
    x = sp.Symbol(variable); return sp.diff(sp.sympify(expression), x, order)
def integrate(expression, variable="x", lower=None, upper=None):
    x = sp.Symbol(variable); expr = sp.sympify(expression)
    return sp.integrate(expr, (x, lower, upper)) if lower is not None and upper is not None else sp.integrate(expr, x)
def limit(expression, variable="x", point=0, direction="+-"):
    return sp.limit(sp.sympify(expression), sp.Symbol(variable), point, dir=direction)
def taylor(expression, variable="x", point=0, order=6):
    x = sp.Symbol(variable); return sp.series(sp.sympify(expression), x, point, order)
