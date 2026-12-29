import torch

def dropout(x: torch.Tensor, p: float, training: bool,
            mask: torch.Tensor) -> torch.Tensor:
    """
    Returns the inverted-dropout output with the shape and dtype of x.
    """
    scale=1/(1-p)
    if training==True:
        return x*mask*scale
    else:
        return x
    pass
