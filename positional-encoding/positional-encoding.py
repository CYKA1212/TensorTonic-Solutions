import numpy as np
import math

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    # Write code here
    line=np.arange(seq_len).reshape(seq_len, 1)
    hori=np.arange(math.ceil(d_model/2)).reshape(1, math.ceil(d_model/2))
    dr=base**(2*hori/d_model)
    line=line/dr
    arr=np.zeros(seq_len* d_model).reshape(seq_len, d_model)
    arr[:, 0::2]=np.sin(line)
    arr[:, 1::2]=np.cos(line[:, :math.floor(d_model/2):])
    
    return arr
    pass