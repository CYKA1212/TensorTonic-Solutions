import torch

def neuron_forward(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor) -> tuple:
    """
    Returns a tuple of scalar tensors: preactivation and tanh output.
    """
    a=0
    y=0
    for i in range(len(inputs)):
        a+=weights[i]*inputs[i]
    a+=bias
    y=torch.tanh(a)
    return (a, y)   
    pass
