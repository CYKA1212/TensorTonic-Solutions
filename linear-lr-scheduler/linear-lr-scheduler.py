def linear_lr(step: int, total_steps: int, initial_lr: float, final_lr: float = 0.0, warmup_steps: int = 0) -> float:
    """
    Returns the learning rate as a float.
    """
    # Write code here
    n0=initial_lr
    nf=final_lr
    lr=n0
    if step<warmup_steps:
        return n0*step/warmup_steps
    elif step>=warmup_steps and step<total_steps:
        return n0+(step-warmup_steps)*(nf-n0)/(total_steps-warmup_steps)
    else:
        return nf
    pass