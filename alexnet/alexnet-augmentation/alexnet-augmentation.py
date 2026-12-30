import torch

def random_crop(image: torch.Tensor, crop_size: int, crop_y: int, crop_x: int) -> torch.Tensor:
    """
    Returns the crop with shape (crop_size, crop_size, C) and the dtype of image.
    """
    ans=[]
    ans=image[crop_y:crop_y+crop_size, crop_x:crop_x+crop_size]
    anss=torch.tensor(ans)
    return anss    
    pass

def random_horizontal_flip(image: torch.Tensor, p: float, flip_rand: float) -> torch.Tensor:
    """
    Returns the image with its width dimension reversed when flip_rand is strictly less than p, and a tensor equal to image otherwise.
    """
    if flip_rand>=p:
        return image
    else:
        return image.flip(dims=[1])
    pass
