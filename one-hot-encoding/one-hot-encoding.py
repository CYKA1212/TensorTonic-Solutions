import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    K=0
    if num_classes!=None:
        K=num_classes
    else:
        K=max(y)+1
    ans=[]
    for i in range(len(y)):
        appender=[0]*K
        appender[y[i]]=1
        ans.append(appender)
    return ans
    pass