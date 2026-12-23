import numpy as np

def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
    """
    Returns a dictionary with X_train, X_test, y_train, and y_test.
    """
    # Write code here
    rng=np.random.default_rng(seed)
    nc=[]
    n=[]
    for i in range(max(y)+1):
        appender=[]
        ctr=0
        for j in range(len(y)):
            if y[j]==i:
                ctr+=1
                appender.append(j)
        n.append(appender)
        nc.append(ctr)
    nct=[]
    for i in range(len(nc)):
        nct.append(min(nc[i]-1, round(nc[i]*test_size)))
    Xtrain=[]
    ytrain=[]
    Xtest=[]
    ytest=[]
    for i in range(len(n)):
        arr=rng.permutation(n[i])
        test=arr[0:nct[i]]
        train=arr[nct[i]:nc[i]]
        Test=np.sort(np.asarray(test))
        Train=np.sort(np.asarray(train))
        for j in range(len(Train)):
            Xtrain.append(X[Train[j]])
            ytrain.append(i)
        for j in range(len(Test)):
            Xtest.append(X[Test[j]])
            ytest.append(i)
    dict={}
    dict["X_train"]=np.asarray(Xtrain)
    dict["X_test"]=np.asarray(Xtest)
    dict["y_train"]=np.asarray(ytrain)
    dict["y_test"]=np.asarray(ytest)
    return dict
    pass