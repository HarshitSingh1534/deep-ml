import numpy as np

def sigmoid(x):
	return 1/(1+np.e**(-x))

def predict_logistic(X: np.ndarray, weights: np.ndarray, bias: float) -> np.ndarray:
	"""
	Implements binary classification prediction using Logistic Regression.

	Args:
		X: Input feature matrix (shape: N x D)
		weights: Model weights (shape: D)
		bias: Model bias

	Returns:
		Binary predictions (0 or 1)
	"""
	# Your code here
	logits=np.dot(X,weights)+bias
	probs=sigmoid(logits)
	outputs=np.where(probs>=0.5,1,0)
	return outputs