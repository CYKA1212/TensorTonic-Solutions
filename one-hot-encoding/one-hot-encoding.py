import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    K=0
    if(num_classes==None): 
        K=max(y)+1
    else:
        K=num_classes
    answer=[]
    for i in range(len(y)):
        appender=[0.0]*K
        appender[y[i]]=1.0
        answer.append(appender)
    return answer
    pass