import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """
    # Write code here
    A=0
    for i in range(len(tpr)-1):
        A+=(fpr[i+1]-fpr[i])*(tpr[i]+tpr[i+1])/2
    return A
    pass