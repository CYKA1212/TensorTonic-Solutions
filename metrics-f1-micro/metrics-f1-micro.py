import numpy as np
def f1_micro(y_true: list[int], y_pred: list[int]) -> float:
    """
    Returns the micro-averaged F1 score as a Python float. Rounding to four decimals is optional.
    """
    # Write code here
    nc=max(max(y_pred), max(y_true))+1
    C=np.zeros(nc*nc).reshape(nc, nc)
    TP=0
    for i in range(len(y_pred)):
        C[y_true[i]][y_pred[i]]+=1
    for i in range(nc):
        TP+=C[i][i]
    return TP/np.sum(C)
    pass