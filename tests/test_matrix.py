import numpy as np
from matrix import matrix_operations as m
def test_matrix_ops():
    a=[[1,2],[3,4]]
    assert np.isclose(m.determinant(a),-2)
    assert np.allclose(m.multiply(a,[[1,0],[0,1]]),a)
    assert m.rank(a)==2
    assert np.allclose(m.transpose(a),[[1,3],[2,4]])
