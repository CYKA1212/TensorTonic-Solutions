import torch

def alexnet_conv1(image: torch.Tensor, kernel: torch.Tensor, bias: torch.Tensor,
                  stride: int, padding: int) -> torch.Tensor:
    """
    Returns the NHWC convolution output with shape (B, H_out, W_out, C_out) and the dtype of image.
    """
    img=image.permute(0, 3, 1, 2)
    kr=kernel.permute(3,2,0,1)
    con=torch.nn.functional.conv2d(img, kr, bias, stride=stride, padding=padding )

    ans=con.permute(0,2,3,1)
    return ans
    pass
