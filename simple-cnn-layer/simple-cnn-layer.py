import numpy as np

def conv2d(x: list, W: list, b: list) -> np.ndarray:
    """
    Returns the convolved batch as a floating-point NumPy array.
    """
    # Write code here
    
    X=np.asarray(x)
    w=np.asarray(W)
    (n, cin, h, wx)=X.shape
    (cout, cin, kh, kw)=w.shape
    ans=np.zeros((n, cout, h-kh+1, wx-kw+1))
    for a in range(n):
        for ba in range(cout):
            for i in range(h-kh+1):
                for j in range(wx-kw+1):
                    patch=X[a, :, i:i+kh, j:j+kw]
                    ans[a][ba][i][j]=np.sum(patch*w[ba])+b[ba]
    return ans           
    pass