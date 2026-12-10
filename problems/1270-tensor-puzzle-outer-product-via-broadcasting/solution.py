import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    a=a.reshape(a.shape[0],1)
    b=b.reshape(1,b.shape[0])
    return np.dot(a,b)