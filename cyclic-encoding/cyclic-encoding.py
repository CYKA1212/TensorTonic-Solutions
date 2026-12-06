import math

def cyclic_encoding(values: list, period: float) -> list:
    """
    Returns the sine and cosine encoding of every cyclic value.
    """
    # Write code here
    answer=[]
    for i in range(len(values)):
        theta=(2*values[i]*math.pi)/period
       
        answer.append([math.sin(theta), math.cos(theta)])
        
    return answer
    pass