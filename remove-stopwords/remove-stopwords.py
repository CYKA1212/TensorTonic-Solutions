def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    answer=[]
    for i in range(len(tokens)):
        if(tokens[i] not in stopwords):
            answer.append(tokens[i])
    return answer
    pass