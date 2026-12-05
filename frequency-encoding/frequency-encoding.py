def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    # Write code here
    count=0
    dict={}
    for word in values:
        if(word not in dict):
            dict[word]=1
        else:
            dict[word]+=1
    answer=[]
    for word in values:
        answer.append(dict[word]/len(values))
    return answer
        
    pass