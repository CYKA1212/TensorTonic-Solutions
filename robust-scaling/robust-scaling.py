import statistics
import math
def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    # Write code here
    l=len(values)
    answer=[]
    original=values.copy()
    values.sort()
    p=math.ceil(l/2)
    Q2=statistics.median(values)
    if l==1:
        return [0]
    if l%2!=0:
        Q1=statistics.median(values[0:p-1])
        Q3=statistics.median(values[p:l])
    else:
        Q1=statistics.median(values[0:p])
        Q3=statistics.median(values[p:l])
    for i in range(l):
        
        if Q1==Q3:
            answer.append(original[i]-Q2)
        else:
            answer.append((original[i]-Q2)/(Q3-Q1))
    return answer
    pass