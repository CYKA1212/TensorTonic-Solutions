import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    a=axis
    inp=np.array(X)
    mean=np.mean(inp, axis=a, keepdims=True)
    std=np.std(inp, axis=a, keepdims=True)
    std=np.where(std<=eps, 1, std)
    z=(inp-mean)/std
    return z
    pass