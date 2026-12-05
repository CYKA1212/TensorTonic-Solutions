def polynomial_features(values: list, degree: int) -> list:
    """
    Returns powers from zero through degree for every value.
    """
    # Write code here
    answer=[]
    for i in range(len(values)):
        list=[]
        for j in range(degree+1):
            list.append(values[i]**j)
        answer.append(list)
    return answer  
    pass