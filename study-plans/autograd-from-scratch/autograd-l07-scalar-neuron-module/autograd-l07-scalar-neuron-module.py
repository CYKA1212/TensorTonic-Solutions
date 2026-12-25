import torch

def scalar_neuron_module(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, nonlinear: bool) -> torch.Tensor:
    """
    Returns a scalar tensor preserving the input dtype and device.
    """
    a=0
    for i in range(len(inputs)):
        a+=inputs[i]*weights[i]
    a+=bias
    if nonlinear==False:
        return a
    else:
        return torch.tanh(a)
    pass
