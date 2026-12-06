def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    dict={}
    ctr={}
    i=0
    for word in categories:
        if word in dict:
            dict[word]+=targets[i]

        else:
            dict[word]=targets[i]
        if word in ctr:
            ctr[word]+=1
        else:
            ctr[word]=1
        i+=1
    answer=[]

    for word in categories:
        answer.append(dict[word]/ctr[word])
  
    return answer
    pass