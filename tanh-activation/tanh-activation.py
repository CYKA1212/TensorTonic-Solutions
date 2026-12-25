import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    ans=[]
    if isinstance(x[0], list):
         for i in range(len(x)):
            appender=[]
            for j in range(len(x[i])):
                appender.append((np.exp(x[i][j])-np.exp(-1*x[i][j]))/(np.exp(x[i][j])+np.exp(-1*x[i][j])))
            ans.append(appender)
    else:
        for i in range(len(x)):
            ans.append((np.exp(x[i])-np.exp(-1*x[i]))/(np.exp(x[i])+np.exp(-1*x[i])))
    A=np.asarray(ans)        
    return A
    pass
    for i in range(len(x)):
            ans.append((np.exp(x[i])-np.exp(-1*x[i]))/(np.exp(x[i])+np.exp(-1*x[i])))