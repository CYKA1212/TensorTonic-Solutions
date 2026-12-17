import numpy as np

def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    # Write code here
    N=len(y)
    a=max(y)+1
    H=0
    for i in range(a):
        ctr=0
        for j in range(N):
            if y[j]==i:
                ctr+=1
        p=ctr/N
        if p==0:
            H-=0
        else:
            H-=p*np.log2(p)
    YL=[]
    YR=[]
    for i in range(N):
        if(split_mask[i]==True):
            YL.append(y[i])
        else:
            YR.append(y[i])
    HL=0
    HR=0
    NL=len(YL)
    NR=len(YR)
    if NL==0:
        HL=0
    else:
        for i in range(a):
            ctr=0
            for j in range(len(YL)):
                if YL[j]==i:
                    ctr+=1
            p=ctr/NL
            if p==0:
                HL-=0
            else:
                HL-=p*np.log2(p)
    if NR==0:
        HR=0
    else:
        for i in range(a):
            ctr=0
            for j in range(len(YR)):
                if YR[j]==i:
                    ctr+=1
            p=ctr/NR
            if p==0:
                HR-=0
            else:
                HR-=p*np.log2(p)
    return H-len(YL)*HL/N-len(YR)*HR/N
    pass