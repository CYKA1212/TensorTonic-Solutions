import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    x=np.asarray(X)
    N=len(x)
    mu=np.mean(x, axis=0)
    Xc=x-mu
    return (Xc.T)@(Xc)/(N-1) 
    pass