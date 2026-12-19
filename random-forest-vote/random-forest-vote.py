def random_forest_vote(predictions: list) -> list:
    """
    Returns the majority-vote label for every sample.
    """
    # Write code here
    ans=[]
    maxi=0
    for i in range(len(predictions)):
        for j in range(len(predictions[0])):
            maxi=max(maxi, predictions[i][j])
    for i in range(len(predictions[0])):
        ctr=[0]*(maxi+1)
        for j in range(len(predictions)):
            ctr[predictions[j][i]]+=1
        x=max(ctr)
        for j in range(len(ctr)):
            if x==ctr[j]:
                ans.append(j)
                break
        
    return ans        
    pass