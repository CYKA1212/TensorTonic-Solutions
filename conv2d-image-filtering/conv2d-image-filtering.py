import numpy as np
def conv2d(image: list, kernel: list, stride: int = 1, padding: int = 0) -> list:
    """
    Returns a two-dimensional list.
    """
    # Write code here
    Img=np.asarray(image)
    Ker=np.asarray(kernel)
    (h, w)=Img.shape
    (kh, kw)=Ker.shape
    pad=np.zeros((h+2*padding, w+2*padding))
    hout=np.floor((h+2*padding-kh)/stride).astype(int)+1
    wout=np.floor((w+2*padding-kw)/stride).astype(int)+1
    ans=np.zeros((hout, wout))
    for i in range(h):
        for j in range(w):
            pad[i+padding][j+padding]=Img[i][j]
    for i in range(hout):
        for j in range(wout):
            u=0
            for a in range(kh):
                for b in range(kw):
                    u+=np.sum(pad[i*stride+a][j*stride+b]*Ker[a][b])
            ans[i][j]=u
            
    return ans
    pass