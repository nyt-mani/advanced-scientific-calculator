"""Validated NumPy matrix operations."""
import numpy as np
def matrix(data):
    result = np.asarray(data, dtype=float)
    if result.ndim != 2 or not result.size: raise ValueError("A matrix must be a non-empty 2D array.")
    return result
def add(a,b): return matrix(a)+matrix(b)
def subtract(a,b): return matrix(a)-matrix(b)
def multiply(a,b): return matrix(a)@matrix(b)
def transpose(a): return matrix(a).T
def determinant(a): return float(np.linalg.det(matrix(a)))
def inverse(a): return np.linalg.inv(matrix(a))
def rank(a): return int(np.linalg.matrix_rank(matrix(a)))
def eigen(a): return np.linalg.eig(matrix(a))
def power(a,n): return np.linalg.matrix_power(matrix(a), int(n))
