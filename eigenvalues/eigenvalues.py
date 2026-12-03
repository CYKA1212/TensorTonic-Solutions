import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    inp=np.asarray(matrix)
    eigen=np.linalg.eigvals(inp)
    eigen.sort()
    return eigen
    pass