import numpy as np

def classification_metrics(y_true: list[int], y_pred: list[int], average: str = "micro", pos_label: int = 1) -> dict:
    """
    Returns a dictionary containing accuracy, precision, recall, and f1. Rounding to six decimals is optional.
    """
    # Write code here
    nc=(max(max(y_pred), max(y_true))+1)
    C=np.zeros(nc**2).reshape(nc, nc)
    for i in range(len(y_pred)):
        C[y_true[i]][y_pred[i]]+=1
    precicison=[]
    recall=[]
    accuracy=0
    f1=[]
    p=np.sum(C, axis=0)
    r=np.sum(C, axis=1)
    dict={}
    for i in range(nc):
        if p[i]==0:
            precicison.append(0.0)
        else:
            precicison.append(C[i][i]/p[i])
        if r[i]==0:
            recall.append(0.0)
        else:
            recall.append(C[i][i]/r[i])
        if np.sum(C)==0:
            accuracy+=0
        else:
            accuracy+=C[i][i]/np.sum(C)
        if precicison[i]+recall[i]==0:
            f1.append(0.0)
        else:
            f1.append(2*precicison[i]*recall[i]/(precicison[i]+recall[i]))
    if average=="macro":
        
        dict["accuracy"]=accuracy
        dict["precision"]=np.mean(precicison)
        dict["recall"]=np.mean(recall)
        dict["f1"]=np.mean(f1)
        return dict
    elif average=="binary":
        dict["accuracy"]=accuracy
        dict["precision"]=precicison[pos_label]
        dict["recall"]=recall[pos_label]
        dict["f1"]=f1[pos_label]
        return dict
    elif average=="weighted":
        support=np.zeros(nc)
        for i in range(len(y_true)):
            support[y_true[i]]+=1
        dict["accuracy"]=accuracy
        dict["precision"]=np.average(precicison, weights=support)
        dict["recall"]=np.average(recall, weights=support)
        dict["f1"]=np.average(f1, weights=support)
        return dict
    else:
        sum=0
        for i in range(nc):
            sum+=C[i][i]
        dict["accuracy"]=accuracy
        dict["precision"]=sum/np.sum(p)
        dict["recall"]=sum/np.sum(r)
        dict["f1"]=2*dict["precision"]*dict["recall"]/(dict["precision"]+dict["recall"])
        return dict
        
        
        
    
    pass