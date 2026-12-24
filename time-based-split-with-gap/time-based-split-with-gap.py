import numpy as np

def time_based_split(timestamps: list, train_end: int, gap: int, val_end: int) -> dict:
    """
    Returns a dictionary with train_idx and val_idx as sorted integer NumPy arrays.
    """
    t=[]
    val=[]
    for i in range(len(timestamps)):
        if timestamps[i]<train_end:
            t.append(i)
        elif timestamps[i]>=train_end+gap and timestamps[i]<val_end:
            val.append(i)
    return {"train_idx": t, "val_idx": val}
    pass
