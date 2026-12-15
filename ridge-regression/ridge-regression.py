import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X1=np.asarray(X)
    y1=np.asarray(y)
    beta=X1.T@X1
    temp=beta+lam*np.eye(beta.shape[0])
    q=np.linalg.inv(temp)
    w=q@X1.T@y1
    return w
    pass