def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    order={word:i for i, word in enumerate(ordering)}
    answer=[]
    for i in range(len(values)):
        answer.append(order[values[i]])
    return answer
    pass