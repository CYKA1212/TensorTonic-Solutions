import numpy as np

def make_diagonal(v):
    inp=np.asarray(v)
    size=len(inp)
    matrix=np.zeros(size*size).reshape(size, size)
    matrix[np.arange(size), np.arange(size)]=inp
    
    return matrix
