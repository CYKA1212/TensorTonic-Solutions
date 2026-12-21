def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    ans=[]
    for i in range(len(values)):
        for j in range(len(ordering)):
            if values[i]==ordering[j]:
                ans.append(j)
                break
    return ans
    pass