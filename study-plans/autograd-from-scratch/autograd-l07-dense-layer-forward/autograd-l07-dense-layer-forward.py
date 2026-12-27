import torch

def dense_layer_forward(inputs: torch.Tensor, weight_matrix: torch.Tensor, biases: torch.Tensor, nonlinear: bool) -> torch.Tensor:
    """
    Returns an output vector in neuron order, preserving input dtype and device.
    """
    ans=[]
    if len(weight_matrix)==0:
        return torch.tensor([])
    for i in range(len(weight_matrix)):
        a=0
        for j in range(len(weight_matrix[i])):
            a+=weight_matrix[i][j]*inputs[j]
        a+=biases[i]
        if nonlinear==True:
            ans.append(torch.tanh(a))
        else:
            ans.append(a)
    ANS=torch.tensor(ans)
    return ANS
    pass
