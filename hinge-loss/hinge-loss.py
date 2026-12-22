import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    l=[]
    for i in range(len(y_score)):
        l.append(max(0, margin-y_true[i]*y_score[i]))
    L=np.asarray(l)
    if reduction=="sum":
        return L.sum()
    else:
        return L.mean()
    pass