import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    x=np.asarray(X)
    if x.ndim==1:
        for i in range(len(x)):
            if strategy=="mean":
                mean=np.nanmean(x)
                if np.isnan(x[i]):
                    if np.isnan(mean):
                        x[i]=0.0
                    else:
                        x[i]=mean
            else:
                median=np.nanmedian(x)
                
                if np.isnan(x[i]):
                    if np.isnan(median):
                        x[i]=0.0
                    else:
                        x[i]=median
        return x
    else:
        p=x.T
        for i in range(len(p)):
            mean=0.0
            median=0.0
            if strategy=="mean":
                mean=np.nanmean(p[i])
                for j in range(len(p[i])):
                    if np.isnan(p[i][j]):
                        if np.isnan(mean):
                            p[i][j]=0.0
                        else:
                            p[i][j]=mean
            else:
                median=np.nanmedian(p[i])
                for j in range(len(p[i])):
                    if np.isnan(p[i][j]):
                        if np.isnan(median):
                            p[i][j]=0.0
                        else:
                            p[i][j]=median
        return p.T
                            

    return p.T
    pass