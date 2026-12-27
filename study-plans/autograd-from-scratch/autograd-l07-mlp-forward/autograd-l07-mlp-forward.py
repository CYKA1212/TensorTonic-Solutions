import torch

def mlp_forward(inputs: torch.Tensor, weights: list[torch.Tensor], biases: list[torch.Tensor]) -> tuple:
    """
    Returns the final output tensor and a list of layer-output tensors.
    """
    final=[]
    aller=[]
    for i in range(len(weights)):
        inputs=torch.tanh(weights[i]@inputs+biases[i])
        aller.append(inputs)
        final=inputs
    return (final, aller)
    pass
