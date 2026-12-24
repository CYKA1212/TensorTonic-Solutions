import numpy as np

def roc_curve(y_true: list, y_score: list) -> dict:
    """
    Returns a dictionary with fpr, tpr, and thresholds.
    """
    # Write code here
    fpr=[0.0]
    tpr=[0.0]
    th=["inf"]
    p=0
    for i in range(len(y_true)):
        if y_true[i]==1:
            p+=1
    n=len(y_true)-p
    idx=np.argsort(y_score)
    s=idx[::-1]
    
    for i in range(len(y_score)):
        
        tp=0
        fp=0
        
        for j in range(len(y_score)):
            if y_score[s[i]]<=y_score[j]:
                y=1
                if y_true[j]==y:
                    tp+=1
                else:
                    fp+=1
        if i<len(y_score)-1:
            if y_score[s[i]]==y_score[s[i+1]]:
                continue
        th.append(y_score[s[i]])
        tpr.append(tp/p)
        fpr.append(fp/n)
    th[0]=np.inf
    
    dict={"fpr": fpr, "tpr": tpr, "thresholds": th}
    return dict    
    pass