import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    # Write code here
    X1=np.asarray(X)
    y1=np.asarray(y)
    temp=X1.T
    p1=temp@X1
    p2=temp@y1
    pm=np.linalg.inv(p1)
    w=pm@p2
    return w
    pass