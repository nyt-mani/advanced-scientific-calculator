"""Sequence and series helpers."""
import sympy as sp
def arithmetic_sequence(first, difference, count):
    return [first + i*difference for i in range(count)]
def geometric_sequence(first, ratio, count):
    return [first * ratio**i for i in range(count)]
def arithmetic_sum(first, difference, count):
    return count * (2*first + (count-1)*difference) / 2
def geometric_sum(first, ratio, count):
    return first*count if ratio == 1 else first*(1-ratio**count)/(1-ratio)
def series(expression, variable="n", start=1, end=10):
    n = sp.Symbol(variable)
    return sp.summation(sp.sympify(expression), (n, start, end))
