import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here
    NL=len(y_left)
    NR=len(y_right)
    if NL==0 and NR==0:
        return 0.0
    GL=1
    GR=1
    if NL==0:
        GL=0
    else:
        for j in range(max(y_left)+1):
            ctr=0
            for i in range(NL):
                if y_left[i]==j:
                    ctr+=1
            GL-=(ctr/NL)**2
    if NR==0:
        GR=0
    else:
        for j in range(max(y_right)+1):
            ctr=0
            for i in range(NR):
                if y_right[i]==j:
                    ctr+=1
            GR-=(ctr/NR)**2
    return NL*GL/(NL+NR)+NR*GR/(NL+NR)
   
    pass