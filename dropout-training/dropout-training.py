import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here
    X=np.asarray(x)
    if rng!=None:
        pu=rng.random(X.shape)
    else:
        rng=np.random.default_rng(seed)
        pu=rng.random(X.shape)
    scale=1/(1-p)
    pattern=(pu>=p)*scale
    ans=X*pattern
    return (ans, pattern)
    pass