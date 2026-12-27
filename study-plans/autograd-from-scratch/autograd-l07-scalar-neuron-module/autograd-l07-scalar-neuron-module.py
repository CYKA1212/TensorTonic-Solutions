import torch

def scalar_neuron_module(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, nonlinear: bool) -> torch.Tensor:
    """
    Returns a scalar tensor preserving the input dtype and device.
    """
    a=0
    for i in range(len(inputs)):
        a+=weights[i]*inputs[i]
    a+=bias
    if nonlinear==True:
        return torch.tanh(a)
    else:
        return a
    
    pass
