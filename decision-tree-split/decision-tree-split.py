def Gini(y: list) -> int:
    if y==[]:
        return 0 
    a=max(y)+1
    G=1
    for i in range(a):
        ctr=0
        for j in range(len(y)):
            if y[j]==i:
                ctr+=1
        p=ctr/len(y)
        G-=p**2
    return G
    
def decision_tree_split(X: list, y: list) -> list:
    """
    Returns the best feature index and threshold.
    """
    # Write code here
    G=Gini(y)
    N=len(y)
    ans=[0,0]
    Gg=0
    for i in range(len(X[0])):
        
        for j in range(len(X)-1):
            
            ctpt=(X[j][i]+X[j+1][i])/2
            right=[]
            left=[]
            for r in range(len(X)):
                if X[r][i]<ctpt :
                    left.append(y[r])
                else:
                    right.append(y[r])
            L=Gini(left)
            R=Gini(right)
            Gain=G-len(left)*L/N-len(right)*R/N
            if Gain>Gg:
                Gg=Gain
                ans[0]=i
                ans[1]=ctpt
    return ans
    
    pass