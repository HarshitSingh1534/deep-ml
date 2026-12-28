import numpy as np

def get_batch(data: np.ndarray, block_size: int, batch_size: int, seed: int) -> np.ndarray:
    # Your code here
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(data) - block_size, size=batch_size)
    x = np.stack([data[i:i + block_size] for i in idx])
    y = np.stack([data[i + 1:i + 1 + block_size] for i in idx])
    return np.stack([x, y])  # shape: (2, batch_size, block_size)