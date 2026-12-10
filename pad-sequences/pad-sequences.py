import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    N=len(seqs)
    if N==0:
        return np.empty((0,0), dtype=int)
    if max_len==None:
        
        maxlen=0
        for i in range(len(seqs)):
            maxlen=max(maxlen, len(seqs[i]))
        max_len=maxlen
    answer=[]
    for i in range(len(seqs)):
        j=len(seqs[i])
        appender=[]
        if j>max_len:
            for k in range(max_len):
                appender.append(seqs[i][k])
        else:
            for k in range(j):
                appender.append(seqs[i][k])
            for k in range(max_len-j):
                appender.append(pad_value)
        answer.append(appender)
    return answer
    pass