import numpy as np

class NeuralNetwork:
    def __init__(self, input_size, hidden_size, output_size, learning_rate=0.01):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        self.learning_rate = learning_rate
        
        # Initialize weights and biases
        self.W1 = np.random.randn(self.input_size, self.hidden_size)
        self.b1 = np.zeros((1, self.hidden_size))
        self.W2 = np.random.randn(self.hidden_size, self.output_size)
        self.b2 = np.zeros((1, self.output_size))
    
    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))
    
    def sigmoid_derivative(self, x):
        return x * (1 - x)
    
    def forward_propagation(self, X):
        # Compute the activations of the hidden layer
        self.z1 = np.dot(X, self.W1) + self.b1
        self.a1 = self.sigmoid(self.z1)
        
        # Compute the activations of the output layer
        self.z2 = np.dot(self.a1, self.W2) + self.b2
        self.a2 = self.sigmoid(self.z2)
        
        return self.a2
    
    def backward_propagation(self, X, y, y_predicted):
        # Compute the error of the output layer
        delta2 = (y_predicted - y) * self.sigmoid_derivative(y_predicted)
        
        # Compute the error of the hidden layer
        delta1 = np.dot(delta2, self.W2.T) * self.sigmoid_derivative(self.a1)
        
        # Update the weights and biases of the network
        self.W2 -= self.learning_rate * np.dot(self.a1.T, delta2)
        self.b2 -= self.learning_rate * np.sum(delta2, axis=0, keepdims=True)
        self.W1 -= self.learning_rate * np.dot(X.T, delta1)
        self.b1 -= self.learning_rate * np.sum(delta1, axis=0)
    
    def fit(self, X, y, epochs):
        for i in range(epochs):
            # Perform forward propagation
            y_predicted = self
        # Perform backward propagation and update weights and biases
        self.backward_propagation(X, y, y_predicted)

def predict(self, X):
    # Perform forward propagation and return the predicted outputs
    return self.forward_propagation(X)

