import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    a=np.asarray(x)
    ans=a*(1+np.vectorize(math.erf)(a/math.sqrt(2)))/2
    return ans
    
    
    pass