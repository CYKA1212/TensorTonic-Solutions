import math
def differencing(series: list, order: int) -> list:
    """
    Returns the series after the requested differencing order.
    """
    # Write code here
    answer=[]
    for i in range ((len(series)-order)):
        element=0
        r=order
        while r>=0:
            element+=(series[i+r])*((-1)**(order+1-r))*(math.comb(order, r))
            r-=1
        answer.append((-1)*element)
    return answer
    pass