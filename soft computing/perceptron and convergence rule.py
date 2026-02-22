import numpy as np

# Define the perceptron function
def perceptron(X, y, epochs=100, learning_rate=0.1):
    # Initialize the weights and bias to zero
    weights = np.zeros(X.shape[1])
    bias = 0
    
    # Iterate over the specified number of epochs
    for epoch in range(epochs):
        # Iterate over each input and target output pair
        for i in range(X.shape[0]):
            # Calculate the linear output for this input
            linear_output = np.dot(X[i], weights) + bias
            
            # Apply the activation function (in this case, a simple threshold)
            y_predicted = 1 if linear_output >= 0 else 0
            
            # Update the weights and bias based on the difference between the predicted and target output
            error = y[i] - y_predicted
            weights += learning_rate * error * X[i]
            bias += learning_rate * error
    
    # Return the trained weights and bias
    return weights, bias

# Example usage:
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 0, 0, 1])

weights, bias = perceptron(X, y)

print("Weights:", weights)
print("Bias:", bias)

# Test the trained model on new data
test_X = np.array([[0, 1], [1, 1]])
for i in range(test_X.shape[0]):
    linear_output = np.dot(test_X[i], weights) + bias
    y_predicted = 1 if linear_output >= 0 else 0
    print("Input:", test_X[i], "Predicted output:", y_predicted)
