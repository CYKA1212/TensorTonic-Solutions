import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    max=np.max(X, axis=axis, keepdims=True)
    min=np.min(X, axis=axis, keepdims=True)
    r=max-min
    r=np.where(r<=eps, 1, r)
    x=(X-min)/r
    return x
    pass