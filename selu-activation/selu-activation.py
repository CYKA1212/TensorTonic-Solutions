import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    # Write code here
    lambd=1.0507
    alpha=1.6733
    ans=[]
    for i in range(len(x)):
        if x[i]>0:
            ans.append(x[i]*lambd)
        else:
            ans.append(lambd*alpha*(math.exp(x[i])-1))
    return ans
    pass