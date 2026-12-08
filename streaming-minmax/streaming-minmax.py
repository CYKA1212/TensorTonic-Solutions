import numpy as np

def streaming_minmax(D: int, batches: list, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with normalized_batches, min, and max.
    """
    # Write code here
    dict={}
    
    maxi=[-np.inf]*len(batches[0][0])
    mini=[np.inf]*len(batches[0][0])
    normalised=[]
    for i in range(len(batches)):
        batch=np.asarray(batches[i])
        row=[]
        for j in range(len(batch)):
            
            for k in range(D):
                a=mini[k]
                b=maxi[k]
                mini[k]=min(a, batch[j][k])
                maxi[k]=max(b, batch[j][k])
        for j in range(len(batch)):   
            ape=[]
            for k in range(D):
                ape.append((batch[j][k]-mini[k])/max(maxi[k]-mini[k], eps))
            row.append(ape)
        normalised.append(row)
        
    dict["normalized_batches"]=normalised
    dict["min"]=mini
    dict["max"]=maxi
    return dict
    pass