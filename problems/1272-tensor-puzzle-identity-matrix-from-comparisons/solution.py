import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    I = np.zeros((n, n), dtype=int)
    I[np.arange(n), np.arange(n)] = 1
    return I