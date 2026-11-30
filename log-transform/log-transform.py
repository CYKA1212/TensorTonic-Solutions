import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    # Write code here
    r=len(values)
    ans=[0]*r
    for i in range (r):
        ans[i]=math.log(1+values[i])
    return ans
    pass