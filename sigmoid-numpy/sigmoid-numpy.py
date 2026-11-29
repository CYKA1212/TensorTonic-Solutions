import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    inp=np.asarray(x, dtype=float)
    ans=1/(1+np.exp(-1*inp))
    return ans
    pass