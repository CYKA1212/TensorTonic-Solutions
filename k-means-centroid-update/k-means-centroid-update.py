import numpy as np
def k_means_centroid_update(points: list, assignments: list, k: int) -> list:
    """
    Returns one updated centroid for each cluster.
    """
    # Write code here
    ans=[]
    c=0
    while c!=k:
        ap=[]
        
        for i in range(len(assignments)):
            if assignments[i]==c:
                ap.append(points[i])
        app=np.asarray(ap)
        if ap==[]:
            ans.append([0]*len(points[0]))
        else:
            ans.append(app.mean(axis=0))
        c+=1
    return ans
            
        
    pass