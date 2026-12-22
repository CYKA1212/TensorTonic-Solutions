import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    norma=np.linalg.norm(a)
    normb=np.linalg.norm(b)
    if norma==0 or normb==0:
        return 0
    else:
        dot=0
        for i in range(len(a)):
            dot+=a[i]*b[i]
        return dot/(norma*normb)
    pass