import numpy as np
def mean_rating_imputation(ratings_matrix: list, mode: str) -> list:
    """
    Returns a copy with missing ratings replaced by user or item means.
    """
    # Write code here
    List=np.asarray(ratings_matrix)
    bool=List!=0
    answer=[]
    if mode=="user":
        for i in range(len(List)):
            ctru=np.sum(bool[i])
            sum=np.sum(List[i])
            appender=[]   
            for j in range(len(List[i])):
                if List[i][j]!=0:
                    appender.append(List[i][j])
                else:
                    if ctru!=0:
                        appender.append(sum/ctru)
                    else:
                        appender.append(0)
            answer.append(appender)   
    else:
        temp=List.T
        bool=temp!=0
        for i in range(len(temp)):
            ctru=np.sum(bool[i])
            sum=np.sum(temp[i])
            appender=[]   
            for j in range(len(temp[i])):
                if temp[i][j]!=0:
                    appender.append(temp[i][j])
                else:
                    if ctru!=0:
                        appender.append(sum/ctru)
                    else:
                        appender.append(0)
            answer.append(appender)
        fuck=np.asarray(answer)
        return fuck.T
    return answer  
    pass