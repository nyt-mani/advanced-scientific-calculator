import pytest
from statistics_module import statistical_operations as s
from number_system.conversions import convert, binary_arithmetic
from complex_numbers import complex_operations as c
def test_statistics():
    assert s.mean([1,2,3])==2
    assert s.median([1,3,2])==2
    assert s.probability(1,4)==.25
def test_bases():
    assert convert("1010",2,16)=="A"
    assert binary_arithmetic("101","11","+")=="1000"
def test_complex():
    assert c.modulus(3+4j)==5
    assert c.conjugate(1+2j)==1-2j
    with pytest.raises(ZeroDivisionError): c.divide(1,0)
