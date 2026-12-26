import numpy as np
def linear_layer_forward(X: list, W: list, b: list) -> list:
    """
    Returns the affine transformation for every input row.
    """
    # Write code here
    ans=[]
    x=np.asarray(X)
    w=np.asarray(W)
    y=x@w+b
    return y
    
    pass