import torch
import numpy as np


def per_class_metrics(predicted: torch.Tensor, truth: torch.Tensor, num_classes: int) -> dict:
    """
    Returns {"confusion", "sensitivity", "precision"} as Python lists.
    
    """
    dict={}
    C=np.zeros(num_classes**2).reshape(num_classes, num_classes)
    for i in range(len(predicted)):
        C[truth[i]][predicted[i]]+=1
    sens=[]
    pres=[]
    for i in range(num_classes):
        Cc=C[i][i]
        Drs=0
        Drp=0
        for j in range(num_classes):
            Drs+=C[i][j]
            Drp+=C[j][i]
        if Drs==0:
            sens.append(0.0)
        else:
            
            sens.append(Cc/Drs)
        if Drp==0:
            pres.append(0.0)
        else:
            pres.append(Cc/Drp)
    c=C.astype(int).tolist()
    dict["confusion"]=c
    dict["sensitivity"]=sens
    dict["precision"]=pres
    return dict
        
    pass
