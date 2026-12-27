import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    # Write code here
    Y_true=np.asarray(y_true)
    Y_pred=np.asarray(y_pred)
    ans=[]
    for i in range(len(Y_pred)):
        p=0
        p+=(y_pred[i][y_true[i]])/sum(y_pred[i])
        ans.append(-1*np.log(p))
    loss=np.mean(ans)
    return loss
        
        
    pass