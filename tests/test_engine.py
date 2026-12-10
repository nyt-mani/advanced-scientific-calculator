import pytest
from core.engine import CalculationEngine
def test_arithmetic():
    e=CalculationEngine(); assert e.calculate("2+3*4")==14
    assert e.calculate("(2+3)**2")==25
def test_scientific_and_angle():
    e=CalculationEngine("DEG")
    assert e.calculate("sin(30)")==pytest.approx(.5)
    assert e.calculate("log(100)")==2
    assert e.calculate("sqrt(81)")==9
def test_ans_and_complex():
    e=CalculationEngine(); assert e.calculate("2+3")==5
    assert e.calculate("Ans*2")==10
    assert e.calculate("sqrt(-1)")==1j
def test_reject_code():
    e=CalculationEngine()
    with pytest.raises(ValueError): e.calculate("__import__('os').system('whoami')")
    with pytest.raises(ValueError): e.calculate("")
def test_division_by_zero():
    with pytest.raises(ZeroDivisionError): CalculationEngine().calculate("1/0")
