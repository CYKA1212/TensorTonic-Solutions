import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    a=np.asarray(A)
    (x,y)=np.shape(a)
    tr=0.0
    for i in range (x):
        tr+=a[i][i]

    return tr
    pass