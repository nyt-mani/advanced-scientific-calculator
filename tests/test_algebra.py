import sympy as sp
from algebra.equations import Algebra
from algebra.calculus import derivative, integrate, limit
def test_algebra():
    a=Algebra()
    assert a.solve("x**2-5*x+6")==[2,3]
    assert a.factor("x**2-1")== (sp.Symbol("x")-1)*(sp.Symbol("x")+1)
def test_calculus():
    assert derivative("x**3","x")==3*sp.Symbol("x")**2
    assert integrate("2*x","x")==sp.Symbol("x")**2
    assert limit("sin(x)/x","x",0)==1
