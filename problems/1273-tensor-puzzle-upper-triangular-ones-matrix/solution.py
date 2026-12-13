import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    rows=np.arange(n)[:,None]
    cols=np.arange(n)[None,:]
    mask=(rows<=cols).astype(float)
    return mask
