"""Advanced integer and numeric functions."""
import math
def percentage(value, percent): return value * percent / 100
def reciprocal(value): return 1 / value
def cube_root(value): return math.copysign(abs(value) ** (1/3), value)
def permutation(n, r): return math.perm(n, r)
def combination(n, r): return math.comb(n, r)
def gcd(a, b): return math.gcd(a, b)
def lcm(a, b): return math.lcm(a, b)
