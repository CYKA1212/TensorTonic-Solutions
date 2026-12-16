import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    if len(y)==0:
        return 0.0
    
    Y=np.asarray(y)
    no=np.max(Y)+1
    H=0
    for i in range(no):
        ctr=0
        for j in range(len(Y)):
            if Y[j]==i:
                ctr+=1
        p=ctr/len(Y)
        if p==0:
            H+=0
        else:
            H+=-1*p*np.log2(p)
    
    return H       

    
    pass