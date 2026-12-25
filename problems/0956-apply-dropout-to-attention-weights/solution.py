import numpy as np

def attention_dropout(attn_weights, values, dropout_rate, mask):
    """Apply dropout mask to attention weights and compute context vectors."""
    mask=np.asarray(mask,float)
    mask=(1/(1-dropout_rate))*mask
    masked_att=mask * attn_weights
    return (masked_att@values).tolist()
