import torch

def recursive_parameter_collection(weights: list[torch.Tensor], biases: list[torch.Tensor]) -> tuple:
    """
    Returns a list of scalar parameter views and its integer count.
    """
    ans=[]
    n=len(weights)
    for i in range(n):
        for j in range(len(weights[i])):
            for k in range(len(weights[i][j])):
                
                ans.append(weights[i][j][k])
            ans.append(biases[i][j])
    
    return (ans, len(ans)) 
    pass
