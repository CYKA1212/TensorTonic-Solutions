import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    x=np.asarray(X)
    mu=np.mean(x, axis=0)
    cX=[]
    n=len(X)
    for i in range(n):
        appender=[]
        for j in range(len(X[0])):
            appender.append(X[i][j]-mu[j])
        cX.append(appender)
    cx=np.asarray(cX)
    C=(cx.T@cx)/(n-1)
    val, vec = np.linalg.eigh(C)
    vec=vec.T
    eival=val[::-1]
    evec=[]
    for i in range(len(vec)):
        evec.append(vec[len(vec)-i-1])
    eivec=np.asarray(evec)
    W=[]
    proj=[]
    for i in range(k):
       W.append(eivec[i])
    w=np.asarray(W)
    w=w.T
    return cx@w
            
    pass