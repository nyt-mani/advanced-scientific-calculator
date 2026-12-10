"""Complex number operations."""
import cmath
def add(a,b): return complex(a)+complex(b)
def subtract(a,b): return complex(a)-complex(b)
def multiply(a,b): return complex(a)*complex(b)
def divide(a,b): return complex(a)/complex(b)
def modulus(a): return abs(complex(a))
def conjugate(a): return complex(a).conjugate()
def polar(a): return cmath.polar(complex(a))
def rectangular(radius, angle): return cmath.rect(radius, angle)
def square_roots(a): return cmath.sqrt(complex(a)), -cmath.sqrt(complex(a))
