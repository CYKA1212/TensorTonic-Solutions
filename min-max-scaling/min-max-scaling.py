import numpy as np
def min_max_scaling(data: list) -> list:
    """
    Returns each data column scaled to the range from 0 through 1.
    """
    # Write code here
    temp=np.asarray(data)
    Data=temp.T
    answer=np.zeros(Data.shape)
    for i in range(len(Data)):
        mini=min(Data[i])
        maxi=max(Data[i])
        appender=np.zeros(len(data))
        for j in range(len(data)):
            if mini!=maxi:
                scaled=(Data[i][j]-mini)/(maxi-mini)
                appender[j]=scaled
            else:
                appender[j]=0.0
        answer[i]=appender
    Answer=answer.T
    return Answer.tolist()
    pass