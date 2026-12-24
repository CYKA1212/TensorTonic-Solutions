import torch


def precision_recall_f1(predicted: torch.Tensor, truth: torch.Tensor) -> dict:
    """
    Returns {"precision", "recall", "f1"} for frame-by-frame speech decisions, as Python floats.
    """
    C=[[0,0],[0,0]]
    for i in range(len(predicted)):
        C[int(truth[i])][int(predicted[i])]+=1
    if C[1][1]+C[0][1]==0:
        p=0
    else:
        p=C[1][1]/(C[1][1]+C[0][1])
    if (C[1][1]+C[1][0])==0:
        r=0
    else:
        r=C[1][1]/(C[1][1]+C[1][0])
    if p+r==0:
        f=0
    else:
        f=2*p*r/(p+r)
    dict= {"precision": p, "recall": r, "f1": f}
    return dict


    
    pass
