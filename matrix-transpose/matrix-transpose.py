import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    a=np.asarray(A)
    (b,c)=np.shape(a)
    trans=np.zeros(c*b).reshape(c,b)
    for i in range(b):
        for j in range (c):
            trans[j][i]=a[i][j]

    return trans
    pass
