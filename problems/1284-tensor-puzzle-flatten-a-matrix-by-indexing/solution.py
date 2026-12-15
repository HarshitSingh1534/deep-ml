import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    # Your code here
    nrows, ncols = A.shape
    linear_idx = np.arange(nrows * ncols)

    rows = linear_idx // ncols
    cols = linear_idx % ncols

    return A[rows, cols]
