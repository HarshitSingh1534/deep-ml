import numpy as np

def softmax(x):
    num=x-np.max(x,axis=-1,keepdims=True)
    exp=np.e ** num
    soft=exp/np.sum(exp,axis=-1,keepdims=True)
    return soft

def causal_mask_attention(attn_weights: np.ndarray, method: str = 'tril') -> list:
    """Apply causal masking two ways and return the resulting attention matrix as a nested list."""

    dime=attn_weights.shape[0]

    if method=="tril":
        mask=np.tril(np.ones(dime),k=0)
        masked_att=mask*attn_weights
        att_norm=masked_att/(np.sum(masked_att,axis=-1,keepdims=True))
        return att_norm

    elif method=="triu":
        attn_weights=np.log(attn_weights)
        mask=np.triu(float('-inf')*np.ones(dime),k=1)
        masked_att=mask+attn_weights
        return softmax(masked_att)