import numpy as np

def gradient_descent_step(values: list, gradients: list, learning_rate: float) -> tuple[list, float]:
    """
    Returns a fresh list of updated values and the predicted objective change.
    """
    ans=[]
    va=0
    for i in range(len(values)):
        ans.append(values[i]-learning_rate*gradients[i])
        va+=-1*learning_rate*gradients[i]*gradients[i]
    return (ans, va)
    pass
