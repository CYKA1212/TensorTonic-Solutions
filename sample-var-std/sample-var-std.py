import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    m=np.mean(x)
    var=0
    for i in range(len(x)):
        var+=((x[i]-m)**2)/(len(x)-1)
    return  {"variance": var, "standard_deviation": np.sqrt(var)}
    pass