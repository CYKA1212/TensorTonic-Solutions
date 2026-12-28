import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    # Write code here
    mf=[]
    vf=[]
    for i in range(len(m)):
        mf.append(beta1*m[i]+(1-beta1)*grad[i])
        vf.append(beta2*v[i]+(1-beta2)*grad[i]**2)
    mfc=[x/(1-beta1**t) for x in mf]
    vfc=[x/(1-beta2**t) for x in vf]
    ans=[]
    for i in range(len(m)):
        ans.append(param[i]-lr*mfc[i]/(np.sqrt(vfc[i])+eps))
    return (ans, mf, vf)
    pass