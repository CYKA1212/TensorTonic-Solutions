import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    n=np.arange(N)  
    if shuffle==True:
        rng=np.random.default_rng(seed)
        new=rng.permutation(n)
    else:
        new=n
    each=N//k
    lastend=0
    ans=[]
    for i in range(k):
        dict={}
        val=[]
        train=[]
        if N%k!=0:
            if i<N%k:
                
                val=new[lastend:lastend+each+1]
                train=[x for x in new if x not in val]
                lastend=lastend+each+1
            else:
                val=new[lastend:lastend+each]
                train=[x for x in new if x not in val]
                lastend=lastend+each
        else:
            val=new[lastend:lastend+each]
            train=[x for x in new if x not in val]
            lastend=lastend+each
            
        dict["train_idx"]=train
        dict["val_idx"]=val
        ans.append(dict)
    return ans
    pass