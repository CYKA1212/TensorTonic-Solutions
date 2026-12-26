import numpy as np

def swish(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    X=np.asarray(x)
    ans=X/(1+np.exp(-X))
    return ans
    pass