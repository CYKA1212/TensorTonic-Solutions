import torch

def gradient_accumulation_step(
    param: torch.Tensor, microbatch_inputs: list[torch.Tensor],
    microbatch_targets: list[torch.Tensor], lr: float,
) -> dict:
    """
    Returns new_param and full_grad tensors in a dictionary.
    """
    a=param.detach().clone().requires_grad_(True)
    N=sum(x.shape[0] for x in microbatch_inputs)
    for i in range(len(microbatch_inputs)):
        L=0
        pred=microbatch_inputs[i]@a
        for j in range(len(microbatch_targets[i])):
            L+=(pred[j]-microbatch_targets[i][j])**2
        L=L/N
        if len(microbatch_inputs[i])!=0:
            L.backward()

    newp=param-lr*a.grad
    
    return {"new_param":newp,"full_grad":a.grad}
    pass
