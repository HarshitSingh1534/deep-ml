import numpy as np

def sigmoid(z):
    return 1/(1+(np.e ** -z))

def digit_network_forward(image, weights, biases):
    """Run an image through a fully connected sigmoid network.

    Returns (output activations rounded to 4 decimals, predicted digit).
    """
    activation=np.asarray(image)
    # weights=np.array(weights)
    # biases=np.asarray(biases)
    activation=activation.reshape(-1)
    for i in range(len(weights)):
        forward=np.dot(np.array(weights[i]),activation)+np.array(biases[i])
        activation=sigmoid(forward)
    return (np.round(activation,4).tolist(),np.argmax(activation).item())
