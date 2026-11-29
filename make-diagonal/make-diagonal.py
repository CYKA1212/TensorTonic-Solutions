import numpy as np

def make_diagonal(v):
    inp=np.asarray(v, dtype=float)
    size=len(inp)
    matrix=np.zeros((size, size), dtype=float)
    matrix[np.arange(size), np.arange(size)]=inp
    return matrix
