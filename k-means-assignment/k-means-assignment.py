import numpy as np
def k_means_assignment(points: list, centroids: list) -> list:
    """
    Returns the nearest-centroid index for every point.
    """
    # Write code here
    ans=[]
    c=np.asarray(centroids)
    if c.shape[1]==1:
        
        for i in range(len(points)):
            mind=float('inf')
            minj=0
            for j in range(len(centroids)):
                dist=(points[i][0]-centroids[j][0])**2
                if mind>dist:
                    minj=j
                mind=min(mind, dist)
                
            ans.append(minj)
    else:
        for i in range(len(points)):
            mind=float('inf')
            minj=0
            for j in range(len(centroids)):
                dist=(points[i][0]-centroids[j][0])**2+(points[i][1]-centroids[j][1])**2
                if mind>dist:
                    minj=j
                mind=min(mind, dist)
                
            ans.append(minj)
    return ans
    
    pass