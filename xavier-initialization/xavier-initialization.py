import math

def xavier_initialization(W: list, fan_in: int, fan_out: int) -> list:
    """
    Returns the weights mapped to the Xavier uniform range.
    """
    # Write code here
    L=math.sqrt(6/(fan_in+fan_out))
    ans=[]
    for i in range(len(W)):
        appender=[]
        for j in range(len(W[i])):
            appender.append(W[i][j]*2*L-L)
        ans.append(appender)
    return ans
    pass