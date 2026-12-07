import numpy as np
def binary_cross_entropy(y_true: list[float], y_pred: list[float], epsilon: float = 1e-15) -> float:
    """
    Compute binary cross-entropy loss.
    
    Args:
        y_true: True binary labels (0 or 1)
        y_pred: Predicted probabilities (between 0 and 1)
        epsilon: Small value for numerical stability
    
    Returns:
        Mean binary cross-entropy loss
    """
    # Your code here

    y_true=np.asarray(y_true)
    y_pred=np.asarray(y_pred)
    return -(1/y_true.shape[0])*(np.sum(y_true*np.log(y_pred+epsilon))+np.sum((1-y_true)*np.log(1-y_pred+epsilon)))