import numpy as np

class Neuron:
    def __init__(self, num_inputs):
        self.weights = np.random.randn(num_inputs)
        self.bias = np.random.randn()

    def forward(self, inputs):
        """Calculate output of the neuron for given inputs"""
        total = np.dot(self.weights, inputs) + self.bias
        return self.activation_function(total)

    def activation_function(self, x):
        """Sigmoid activation function"""
        return 1 / (1 + np.exp(-x))
