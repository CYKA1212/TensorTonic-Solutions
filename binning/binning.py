import math
def binning(values: list, num_bins: int) -> list:
    """
    Returns the equal-width bin index of every value.
    """
    # Write code here
    if max(values)==min(values): 
        bin=[0]*len(values)
        return bin
    w=(max(values)-min(values))/num_bins
    bin=[]
    for i in range(len(values)):
        bin.append(min(math.floor((values[i]-min(values))/w), (num_bins-1)))
    return bin
    pass