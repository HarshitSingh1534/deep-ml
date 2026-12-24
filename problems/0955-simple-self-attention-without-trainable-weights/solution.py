import numpy as np

def softmax(W):
    return (np.e**W)/np.sum(np.e**W,axis=-1,keepdims=True)

def simple_self_attention(X: list[list[float]]) -> list[list[float]]:
    """
    Compute context vectors using simple self-attention (no trainable weights).

    Args:
        X: Input embeddings of shape (T, d) as a list of lists.

    Returns:
        Context vectors of shape (T, d) as a list of lists.
    """
    X=np.asarray(X)
    attn_score = X @ X.T
    attn_wts = softmax(attn_score)
    return (attn_wts @ X).tolist()
