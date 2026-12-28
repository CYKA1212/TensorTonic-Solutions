import numpy as np

def adamw_step(w: list, m: list, v: list, grad: list, lr: float = 0.001, beta1: float = 0.9, beta2: float = 0.999, weight_decay: float = 0.01, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with new_w, new_m, and new_v.
    """
    # Write code here
    mf=[]
    vf=[]
    wf=[]
    for i in range(len(m)):
        mf.append(beta1*m[i]+(1-beta1)*grad[i])
        vf.append(beta2*v[i]+(1-beta2)*grad[i]**2)
        wf.append(w[i]-lr*mf[i]/(np.sqrt(vf[i])+eps)-lr*weight_decay*w[i])
    return {"new_w": wf, "new_m": mf, "new_v": vf}
    pass