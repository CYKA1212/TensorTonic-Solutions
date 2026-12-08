import math
def winsorize(values: list, lower_pct: float, upper_pct: float) -> list:
    """
    Returns values clipped to the interpolated percentile bounds.
    """
    # Write code here
    lower=(len(values)-1)*lower_pct/100
    upper=(len(values)-1)*upper_pct/100
    lowcap=values[math.floor(lower)]+(lower-math.floor(lower))*(values[math.ceil(lower)]-values[math.floor(lower)])
    upcap=values[math.floor(upper)]+(upper-math.floor(upper))*(values[math.ceil(upper)]-values[math.floor(upper)])

    for i in range(len(values)):
        if(values[i]<lowcap):
            values[i]=lowcap
        if(values[i]>upcap):
            values[i]=upcap
    return values
    pass