import pytest
from scientific import trigonometry as t
from scientific.advanced_functions import combination, permutation, cube_root
def test_trig():
    assert t.sin(90)==pytest.approx(1)
    assert t.asin(1)==pytest.approx(90)
def test_advanced():
    assert combination(5,2)==10
    assert permutation(5,2)==20
    assert cube_root(-8)==pytest.approx(-2)
