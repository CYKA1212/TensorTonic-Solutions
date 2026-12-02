import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    # Write code here
    x=np.asarray(X)
    Y=np.asarray(y)
    rng=np.random.default_rng(42)
    index=rng.permutation(len(x))
    x_shuffled=x[index]
    Y_shuffled=Y[index]
    output=[]
    for i in range(0, len(x_shuffled), batch_size):
        if i+batch_size>=len(x_shuffled):
            if(drop_last==False):
                j=len(x_shuffled)
            else: return output
        else : j= i+batch_size
        x1=x_shuffled[i:j]
        y1=Y_shuffled[i:j]
        output.append([x1, y1])
        yield (x1, y1)
    pass