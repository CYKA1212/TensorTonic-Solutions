import numpy as np

def gradient_descent_step(values: list, gradients: list, learning_rate: float) -> tuple[list, float]:
    """
    Returns a fresh list of updated values and the predicted objective change.
    """
    sum=0
    for i in range(len(values)):
        sum+=gradients[i]*gradients[i]
    L=-1*learning_rate*sum
    va=[]
    for i in range(len(values)):
        va.append(values[i]-learning_rate*gradients[i])
    return (va, L)
    pass
