import torch

def vgg_conv_block(x: torch.Tensor, kernels: list,
                   biases: list) -> torch.Tensor:
    """
    Returns the block activations with shape (B, H, W, C_out) and the dtype of x.
    """

    inp=x.permute(0,3,1,2)
    
    ans=[]
    for k, b in zip(kernels, biases):
        w=k.permute(3,2,0,1)
        pad=k.shape[0]//2
        inp=torch.nn.functional.conv2d(inp, w, bias=b,stride=1, padding=pad)
        inp=torch.relu(inp)
    return inp.permute(0,2,3,1)                
    pass
