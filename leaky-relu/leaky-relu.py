import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    X=np.asarray(x)
    
    ans=np.where(X>0, X, alpha*X)
    return ans


    pass