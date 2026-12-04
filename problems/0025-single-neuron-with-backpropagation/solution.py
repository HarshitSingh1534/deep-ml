import numpy as np


def sigmoid(value):
    return 1 / (1 + np.exp(-value))


def train_neuron(
    features: np.ndarray,
    labels: np.ndarray,
    initial_weights: np.ndarray,
    initial_bias: float,
    learning_rate: float,
    epochs: int,
) -> tuple[np.ndarray, float, list[float]]:
    weights = np.array(initial_weights, dtype=float)
    bias = float(initial_bias)
    mse_values = []
    n = features.shape[0]

    for _ in range(epochs):
        z = np.dot(features, weights) + bias
        y_pred = sigmoid(z)

        loss = (1 / n) * np.sum((labels - y_pred) ** 2)
        mse_values.append(round(float(loss), 4))

        # Chain rule: dL/dy_pred * dy_pred/dz
        error = y_pred - labels
        d_z = (2 / n) * error * y_pred * (1 - y_pred)

        grad_w = np.dot(features.T, d_z)
        grad_b = np.sum(d_z)

        weights = weights - learning_rate * grad_w
        bias = bias - learning_rate * grad_b

    return np.round(weights, 4), round(float(bias), 4), mse_values