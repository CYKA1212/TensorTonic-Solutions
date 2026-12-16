import numpy as np

def r2_score(y_true: list, y_pred: list) -> float:
    """
    Returns the coefficient of determination as a Python float.
    """
    # Write code here
    y_bar=np.mean(y_true)
    if y_true==[y_true[0]]*len(y_true):
        for i in range(len(y_true)):
            if y_true[i]!=y_pred[i]:
                return 0.0
        else:
            return 1.0
    Nr=0
    Dr=0
    for i in range(len(y_pred)):
        Nr+=(y_true[i]-y_pred[i])**2
        Dr+=(y_true[i]-y_bar)**2
    return 1-Nr/Dr
    pass