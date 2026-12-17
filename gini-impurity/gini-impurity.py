import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here
    NL=len(y_left)
    NR=len(y_right)
    N=NL+NR
    GL=1
    GR=1
    if NL==0:
        a=0
        GL=0
    else:
        a=max(y_left)+1
    if NR==0:
        b=0
        GR=0
    else:
        b=max(y_right)+1
    if N==0:
        return 0.0
    for i in range(a):
        ctr=0
        for j in range(NL):
            if(y_left[j]==i):
                ctr+=1
        p=ctr/NL
        GL-=p**2
    for i in range(b):
        ctr=0
        for j in range(NR):
            if(y_right[j]==i):
                ctr+=1
        p=ctr/NR
        GR-=p**2
    G=NL*GL/N+NR*GR/N
    return G
        
    pass