import numpy as np

def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
    """
    Returns a dictionary with X_train, X_test, y_train, and y_test.
    """
    # Write code here
    rng=np.random.default_rng(seed)
    n=max(y)+1
    nc=[0]*n
    
    for i in range(len(y)):
        nc[y[i]]+=1
    nct=[]
    for i in range(len(nc)):
        nct.append(min(round(nc[i]*test_size), nc[i]-1))
    
    Xtrain=[]
    Xtest=[]
    ytrain=[]
    ytest=[]
    c=[]
    for i in range(n):
        appender=[]
        for j in range(len(y)):
            if y[j]==i:
                appender.append(j)
        c.append(appender)
    for i in range(len(c)):
        shuf=rng.permutation(c[i])
        for j in range(len(shuf)):
            if j<nct[i]:
                Xtest.append(X[shuf[j]])
                ytest.append(i)
            else:
                Xtrain.append(X[shuf[j]])
                ytrain.append(i)
    Xtrain.sort()
    Xtest.sort()
    
    
    return {"X_train": np.asarray(Xtrain), "X_test": np.asarray(Xtest), "y_train": ytrain, "y_test": ytest}    
        
        
    pass