import numpy as np

def softmax(x):
    num=x-np.max(x,axis=-1,keepdims=True)
    e=np.e ** num
    e=e/np.sum(e,axis=-1,keepdims=True)
    return e

def scaled_attention_weights(Q: np.ndarray, K: np.ndarray) -> list:
    """
    Compute scaled dot-product attention weights.

    Args:
        Q: (n_q, d_k) query matrix
        K: (n_k, d_k) key matrix

    Returns:
        Attention weights of shape (n_q, n_k) as a nested list,
        each entry rounded to 4 decimal places.
    """
    attn_score = Q @ K.T
    attn_score = attn_score/(K.shape[-1] ** 0.5)
    return softmax(attn_score)

