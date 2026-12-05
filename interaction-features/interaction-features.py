def interaction_features(X: list) -> list:
    """
    Returns original features followed by unique pairwise products.
    """
    # Write code here]\
    y=[]
    for i in range(len(X)):
        y.append(X[i].copy())
        for j in range(len(X[i])):
            k=j+1
            while(k<len(X[i])):
                y[i].append(X[i][j]*X[i][k])
                k+=1
    return y
    pass