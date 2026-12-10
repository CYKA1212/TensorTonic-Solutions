import math
def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    # Write code here
    answer=[]
    step=chunk_size-overlap
    for i in range(0, len(tokens),step ):
        appender=[]
        for j in range(chunk_size):
            if i+j<len(tokens):
                
                appender.append(tokens[i+j])
            
        answer.append(appender)
        if i+chunk_size>=len(tokens):
            return answer
        
    return answer
    pass