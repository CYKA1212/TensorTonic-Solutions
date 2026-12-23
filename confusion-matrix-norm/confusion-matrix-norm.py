import numpy as np

def confusion_matrix_norm(y_true: list, y_pred: list, num_classes: int | None = None, normalize: str = "none") -> np.ndarray:
    """
    Returns the confusion matrix as a NumPy array.
    """
    # Write code here
    if num_classes==None:
        num_classes=max(max(y_pred), max(y_true))+1
    C=np.zeros(num_classes**2).reshape(num_classes, num_classes)
    for i in range(len(y_pred)):
        C[y_true[i]][y_pred[i]]+=1
    if normalize=="none":
        
        return C.astype(int)
    elif normalize=="true":
        for i in range(len(C)):
            sum=np.sum(C[i])
            for j in range(len(C)):
                C[i][j]=C[i][j]/sum
        return C
    elif normalize=="pred":
        sum=np.sum(C, axis=0)
        for i in range(len(C)):
            for j in range(len(C)):
                C[i][j]=C[i][j]/sum[j]
    else:
        sum=np.sum(C)
        for i in range(len(C)):
            for j in range(len(C)):
                C[i][j]=C[i][j]/sum

    return C
    
        
            
                
    pass